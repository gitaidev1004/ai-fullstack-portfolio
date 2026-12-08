package com.aifullstack.backend.service;

import java.time.Duration;
import java.util.Map;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpHeaders;
import org.springframework.stereotype.Service;
import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.client.RestClient;

import lombok.extern.slf4j.Slf4j;

/** 2장의 FastAPI 백엔드를 호출하는 클라이언트 */
@Slf4j
@Service
public class AiClient {

    private final RestClient client;

    public AiClient(@Value("${app.ai-backend.base-url}") String baseUrl,
                    @Value("${app.ai-backend.timeout-seconds}") int timeout) {
        var factory = new org.springframework.http.client
                .SimpleClientHttpRequestFactory();
        factory.setConnectTimeout(Duration.ofSeconds(5));
        factory.setReadTimeout(Duration.ofSeconds(timeout));

        this.client = RestClient.builder()
                .baseUrl(baseUrl)
                .requestFactory(factory)
                .build();
    }

    /** 긴 글을 요약한다 */
    public String summarize(String token, String content, int sentences) {
        try {
            Map<?, ?> response = client.post()
                    .uri("/api/ai/summary")
                    .header(HttpHeaders.AUTHORIZATION, "Bearer " + token)
                    .body(Map.of("content", content,
                                 "sentences", sentences))
                    .retrieve()
                    .body(Map.class);

            return response == null ? ""
                    : String.valueOf(response.get("summary"));

        } catch (ResourceAccessException e) {
            log.warn("AI 백엔드에 연결할 수 없습니다: {}", e.getMessage());
            return "";
        } catch (Exception e) {
            log.error("AI 요약 실패", e);
            return "";
        }
    }

    /** 감성과 키워드를 분석한다 */
    @SuppressWarnings("unchecked")
    public Map<String, Object> analyze(String token, String content) {
        try {
            return client.post()
                    .uri("/api/ai/analyze")
                    .header(HttpHeaders.AUTHORIZATION, "Bearer " + token)
                    .body(Map.of("content", content))
                    .retrieve()
                    .body(Map.class);
        } catch (Exception e) {
            log.error("AI 분석 실패", e);
            return Map.of("sentiment", "중립", "keywords", java.util.List.of());
        }
    }
}
