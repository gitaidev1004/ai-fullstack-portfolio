package com.aifullstack.backend.controller;

import java.util.List;
import java.util.Map;

import org.springframework.http.HttpHeaders;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import com.aifullstack.backend.entity.Lesson;
import com.aifullstack.backend.service.LessonService;

import lombok.RequiredArgsConstructor;

@RestController
@RequestMapping("/api/lms")
@RequiredArgsConstructor
public class LessonController {

    private final LessonService lessonService;

    @GetMapping("/courses/{courseId}/lessons")
    public ResponseEntity<List<Map<String, Object>>> lessons(
            @PathVariable Long courseId) {

        List<Map<String, Object>> body = lessonService.listByCourse(courseId)
                .stream()
                .map(l -> Map.<String, Object>of(
                        "id", l.getId(),
                        "seq", l.getSeq(),
                        "title", l.getTitle(),
                        "durationSec", l.getDurationSec(),
                        "hasSummary", !l.needsSummary()))
                .toList();
        return ResponseEntity.ok(body);
    }

    /** 자막 요약 — 토큰을 그대로 FastAPI 로 전달한다 */
    @GetMapping("/lessons/{lessonId}/summary")
    public ResponseEntity<Map<String, Object>> summary(
            @PathVariable Long lessonId,
            @RequestParam(defaultValue = "false") boolean force,
            @RequestHeader(HttpHeaders.AUTHORIZATION) String authorization) {

        String token = authorization.replace("Bearer ", "");
        return ResponseEntity.ok(
                lessonService.summary(lessonId, token, force));
    }

    @PostMapping("/lessons/{lessonId}/progress")
    public ResponseEntity<?> progress(
            @AuthenticationPrincipal Long userId,
            @PathVariable Long lessonId,
            @RequestBody Map<String, Integer> body) {

        int watched = body.getOrDefault("watchedSec", 0);
        var saved = lessonService.saveProgress(userId, lessonId, watched);
        return ResponseEntity.ok(Map.of(
                "lessonId", lessonId,
                "watchedSec", saved.getWatchedSec(),
                "completed", saved.getCompleted()));
    }

    @GetMapping("/courses/{courseId}/progress")
    public ResponseEntity<Map<String, Object>> courseProgress(
            @AuthenticationPrincipal Long userId,
            @PathVariable Long courseId) {
        return ResponseEntity.ok(
                lessonService.courseProgress(userId, courseId));
    }
}
