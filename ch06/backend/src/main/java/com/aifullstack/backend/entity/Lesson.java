package com.aifullstack.backend.entity;

import java.time.LocalDateTime;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.Table;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@Entity
@Table(name = "lesson")
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class Lesson {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "course_id", nullable = false)
    private Course course;

    @Column(nullable = false)
    private Integer seq;

    @Column(nullable = false, length = 200)
    private String title;

    @Column(name = "duration_sec", nullable = false)
    private Integer durationSec;

    @Column(columnDefinition = "TEXT")
    private String transcript;

    /** AI 요약 결과를 저장해 두고 재사용한다 */
    @Column(name = "ai_summary", columnDefinition = "TEXT")
    private String aiSummary;

    @Column(name = "summarized_at")
    private LocalDateTime summarizedAt;

    /** 요약이 아직 없거나 자막이 바뀐 경우 */
    public boolean needsSummary() {
        return aiSummary == null || aiSummary.isBlank();
    }
}
