package com.aifullstack.backend.dto;

import java.time.LocalDateTime;

import com.aifullstack.backend.entity.Project;

/**
 * 프로젝트 응답 DTO.
 * record 로 선언하면 생성자, getter, equals, hashCode, toString 이
 * 자동으로 만들어진다. 값만 담는 객체에 적합하다.
 */
public record ProjectDto(
        Long id,
        String title,
        String description,
        String status,
        String ownerName,
        LocalDateTime createdAt
) {
    /** 엔티티를 DTO 로 변환하는 정적 팩토리 메서드 */
    public static ProjectDto from(Project project) {
        return new ProjectDto(
                project.getId(),
                project.getTitle(),
                project.getDescription(),
                project.getStatus().name(),
                project.getOwner() != null
                        ? project.getOwner().getUsername() : "-",
                project.getCreatedAt()
        );
    }
}
