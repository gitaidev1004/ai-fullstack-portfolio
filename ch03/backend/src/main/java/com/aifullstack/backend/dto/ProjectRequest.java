package com.aifullstack.backend.dto;

import com.aifullstack.backend.entity.Project.Status;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

/** 프로젝트 등록·수정 요청 */
public record ProjectRequest(

        @NotBlank(message = "제목은 필수입니다")
        @Size(max = 200, message = "제목은 200자 이하여야 합니다")
        String title,

        @Size(max = 5000)
        String description,

        String status,

        @Size(max = 300)
        String techStack,

        @Size(max = 300)
        String repoUrl,

        @Size(max = 300)
        String demoUrl
) {
    /** 문자열 상태를 열거형으로 바꾼다. 잘못된 값이면 TODO */
    public Status statusOrDefault() {
        if (status == null || status.isBlank()) {
            return Status.TODO;
        }
        try {
            return Status.valueOf(status.toUpperCase());
        } catch (IllegalArgumentException e) {
            return Status.TODO;
        }
    }
}
