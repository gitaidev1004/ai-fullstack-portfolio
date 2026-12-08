package com.aifullstack.backend.service;

import java.time.LocalDateTime;
import java.util.List;
import java.util.Map;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.aifullstack.backend.entity.Lesson;
import com.aifullstack.backend.entity.Progress;
import com.aifullstack.backend.exception.NotFoundException;
import com.aifullstack.backend.repository.LessonRepository;
import com.aifullstack.backend.repository.ProgressRepository;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;

@Slf4j
@Service
@RequiredArgsConstructor
public class LessonService {

    private final LessonRepository lessonRepository;
    private final ProgressRepository progressRepository;
    private final AiClient aiClient;          // 3.5절에서 만든 FastAPI 호출기

    @Transactional(readOnly = true)
    public List<Lesson> listByCourse(Long courseId) {
        return lessonRepository.findByCourseIdOrderBySeq(courseId);
    }

    /**
     * 차시 요약을 돌려준다.
     * 저장된 요약이 있으면 그대로 쓰고, 없으면 AI 서버에 요청해 만든 뒤
     * 저장한다. force 가 true 면 항상 새로 만든다.
     */
    @Transactional
    public Map<String, Object> summary(Long lessonId, String token,
                                       boolean force) {
        Lesson lesson = lessonRepository.findById(lessonId)
                .orElseThrow(() -> new NotFoundException("차시를 찾을 수 없습니다"));

        if (!force && !lesson.needsSummary()) {
            return Map.of("lessonId", lessonId,
                          "summary", lesson.getAiSummary(),
                          "cached", true,
                          "summarizedAt", String.valueOf(
                                  lesson.getSummarizedAt()));
        }

        String transcript = lesson.getTranscript();
        if (transcript == null || transcript.isBlank()) {
            return Map.of("lessonId", lessonId,
                          "summary", "자막이 없어 요약할 수 없습니다.",
                          "cached", false);
        }

        long started = System.currentTimeMillis();
        String result = aiClient.summarize(token, transcript, 5);

        if (result.isBlank()) {
            // AI 서버가 응답하지 않아도 화면은 계속 동작해야 한다
            return Map.of("lessonId", lessonId,
                          "summary", "요약 서버에 연결할 수 없습니다. "
                                     + "잠시 후 다시 시도해 주세요.",
                          "cached", false);
        }

        lesson.setAiSummary(result);
        lesson.setSummarizedAt(LocalDateTime.now());
        log.info("차시 {} 요약 생성 ({}ms, 자막 {}자 → {}자)",
                lessonId, System.currentTimeMillis() - started,
                transcript.length(), result.length());

        return Map.of("lessonId", lessonId, "summary", result,
                      "cached", false,
                      "elapsedMs", System.currentTimeMillis() - started);
    }

    /** 시청 위치를 저장한다 */
    @Transactional
    public Progress saveProgress(Long userId, Long lessonId,
                                 int watchedSec) {
        Lesson lesson = lessonRepository.findById(lessonId)
                .orElseThrow(() -> new NotFoundException("차시를 찾을 수 없습니다"));

        Progress progress = progressRepository
                .findByUserIdAndLessonId(userId, lessonId)
                .orElseGet(() -> Progress.builder()
                        .userId(userId).lessonId(lessonId).build());

        progress.setWatchedSec(watchedSec);
        // 90% 이상 보면 완료로 처리한다
        progress.setCompleted(
                watchedSec >= lesson.getDurationSec() * 0.9);
        progress.setUpdatedAt(LocalDateTime.now());

        return progressRepository.save(progress);
    }

    @Transactional(readOnly = true)
    public Map<String, Object> courseProgress(Long userId, Long courseId) {
        long total = lessonRepository.countByCourseId(courseId);
        long done = progressRepository.countCompleted(userId, courseId);
        int percent = total == 0 ? 0 : (int) (done * 100 / total);

        return Map.of("courseId", courseId, "total", total,
                      "completed", done, "percent", percent);
    }
}
