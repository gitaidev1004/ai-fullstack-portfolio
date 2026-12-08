package com.aifullstack.backend.service;

import java.util.List;
import java.util.Map;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.aifullstack.backend.entity.Review;
import com.aifullstack.backend.repository.ReviewRepository;
import com.aifullstack.backend.repository.ReviewSummaryRepository;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;

@Slf4j
@Service
@RequiredArgsConstructor
public class ReviewService {

    private static final int MIN_REVIEWS = 3;      // 최소 리뷰 수
    private static final int MAX_CHARS = 5000;     // AI 에 보낼 최대 길이

    private final ReviewRepository reviewRepository;
    private final ReviewSummaryRepository summaryRepository;
    private final AiClient aiClient;

    /** 리뷰를 등록하면서 감성을 함께 분석한다 */
    @Transactional
    public Review create(Long userId, Long productId, int rating,
                         String content, String token) {

        Map<String, Object> analyzed = aiClient.analyze(token, content);
        String sentiment = String.valueOf(
                analyzed.getOrDefault("sentiment", "중립"));

        Review review = Review.builder()
                .productId(productId)
                .userId(userId)
                .rating(rating)
                .content(content)
                .sentiment(sentiment)
                .build();

        Review saved = reviewRepository.save(review);

        // 리뷰가 새로 달리면 기존 요약은 더 이상 최신이 아니다
        summaryRepository.deleteById(productId);
        return saved;
    }

    /** 상품의 리뷰 요약을 돌려준다 (없으면 만들어 저장) */
    @Transactional
    public Map<String, Object> summary(Long productId, String token,
                                       boolean force) {

        if (!force) {
            var cached = summaryRepository.findById(productId);
            if (cached.isPresent()) {
                var s = cached.get();
                return Map.of("summary", s.getSummary(),
                              "positive", s.getPositiveRate(),
                              "neutral", s.getNeutralRate(),
                              "negative", s.getNegativeRate(),
                              "reviewCount", s.getReviewCount(),
                              "cached", true);
            }
        }

        List<Review> reviews = reviewRepository
                .findByProductIdOrderByCreatedAtDesc(productId);

        if (reviews.size() < MIN_REVIEWS) {
            return Map.of("summary",
                          "리뷰가 " + MIN_REVIEWS + "건 이상 모이면 "
                          + "요약을 제공합니다.",
                          "reviewCount", reviews.size(), "cached", false);
        }

        // 리뷰를 하나의 글로 합친다 (길이 제한)
        StringBuilder sb = new StringBuilder();
        for (Review r : reviews) {
            if (sb.length() > MAX_CHARS) {
                break;
            }
            sb.append("- (").append(r.getRating()).append("점) ")
              .append(r.getContent()).append('\n');
        }

        String text = aiClient.summarize(token, sb.toString(), 3);
        if (text.isBlank()) {
            return Map.of("summary", "요약 서버에 연결할 수 없습니다.",
                          "reviewCount", reviews.size(), "cached", false);
        }

        // 감성 비율 계산
        long positive = reviews.stream()
                .filter(r -> "긍정".equals(r.getSentiment())).count();
        long negative = reviews.stream()
                .filter(r -> "부정".equals(r.getSentiment())).count();
        int total = reviews.size();
        int pRate = (int) (positive * 100 / total);
        int nRate = (int) (negative * 100 / total);

        summaryRepository.save(com.aifullstack.backend.entity.ReviewSummary
                .builder()
                .productId(productId)
                .summary(text)
                .positiveRate(pRate)
                .negativeRate(nRate)
                .neutralRate(100 - pRate - nRate)
                .reviewCount(total)
                .build());

        log.info("상품 {} 리뷰 {}건 요약 생성", productId, total);

        return Map.of("summary", text, "positive", pRate,
                      "neutral", 100 - pRate - nRate, "negative", nRate,
                      "reviewCount", total, "cached", false);
    }
}
