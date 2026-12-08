package com.aifullstack.backend.service;

import java.util.Arrays;
import java.util.LinkedHashSet;
import java.util.Map;
import java.util.Set;
import java.util.stream.Collectors;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.aifullstack.backend.entity.Application;
import com.aifullstack.backend.entity.JobPosting;
import com.aifullstack.backend.exception.NotFoundException;
import com.aifullstack.backend.repository.ApplicationRepository;
import com.aifullstack.backend.repository.JobPostingRepository;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;

/**
 * 적합도 계산.
 * 규칙 기반 점수(70%)와 AI 분석(30%)을 합산한다.
 * 규칙 기반을 주로 쓰는 이유는 결과를 설명할 수 있어야 하기 때문이다.
 */
@Slf4j
@Service
@RequiredArgsConstructor
public class MatchService {

    private final JobPostingRepository jobRepository;
    private final ApplicationRepository applicationRepository;
    private final AiClient aiClient;

    private Set<String> toSkillSet(String text) {
        if (text == null || text.isBlank()) {
            return Set.of();
        }
        return Arrays.stream(text.split(","))
                .map(String::trim)
                .map(String::toLowerCase)
                .filter(s -> !s.isEmpty())
                .collect(Collectors.toCollection(LinkedHashSet::new));
    }

    @Transactional
    public Application evaluate(Long applicationId, String token) {
        Application app = applicationRepository.findById(applicationId)
                .orElseThrow(() -> new NotFoundException("지원서가 없습니다"));
        JobPosting job = jobRepository.findById(app.getJobId())
                .orElseThrow(() -> new NotFoundException("공고가 없습니다"));

        Set<String> required = toSkillSet(job.getRequiredSkill());
        Set<String> prefer = toSkillSet(job.getPreferSkill());
        Set<String> owned = toSkillSet(app.getSkills());

        // 1) 필수 기술 일치율 (50점)
        long requiredHit = required.stream().filter(owned::contains).count();
        int requiredScore = required.isEmpty() ? 50
                : (int) (requiredHit * 50 / required.size());

        // 2) 우대 기술 일치율 (20점)
        long preferHit = prefer.stream().filter(owned::contains).count();
        int preferScore = prefer.isEmpty() ? 20
                : (int) (preferHit * 20 / prefer.size());

        // 3) 경력 충족 (20점)
        int yearScore;
        if (app.getYears() >= job.getMinYears()) {
            yearScore = 20;
        } else if (job.getMinYears() == 0) {
            yearScore = 20;
        } else {
            yearScore = (int) (app.getYears() * 20.0 / job.getMinYears());
        }

        // 4) 자기소개서 AI 분석 (10점)
        int letterScore = 0;
        String aiComment = "";
        if (app.getCoverLetter() != null
                && app.getCoverLetter().length() > 50) {
            Map<String, Object> analyzed =
                    aiClient.analyze(token, app.getCoverLetter());
            String sentiment = String.valueOf(
                    analyzed.getOrDefault("sentiment", "중립"));
            letterScore = "긍정".equals(sentiment) ? 10 : 5;
            aiComment = String.valueOf(
                    analyzed.getOrDefault("summary", ""));
        }

        int total = requiredScore + preferScore + yearScore + letterScore;

        String reason = String.format(
                "필수 기술 %d/%d, 우대 기술 %d/%d, 경력 %d년(요구 %d년). %s",
                requiredHit, required.size(), preferHit, prefer.size(),
                app.getYears(), job.getMinYears(), aiComment);

        app.setMatchScore(total);
        app.setMatchReason(reason);

        log.info("지원서 {} 적합도 {}점 (필수 {} 우대 {} 경력 {} 소개서 {})",
                applicationId, total, requiredScore, preferScore,
                yearScore, letterScore);
        return app;
    }

    @Transactional
    public int evaluateAll(Long jobId, String token) {
        var list = applicationRepository.findByJobId(jobId);
        for (Application app : list) {
            evaluate(app.getId(), token);
        }
        return list.size();
    }
}
