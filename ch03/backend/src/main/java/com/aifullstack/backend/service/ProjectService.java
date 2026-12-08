package com.aifullstack.backend.service;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.aifullstack.backend.dto.ProjectDto;
import com.aifullstack.backend.dto.ProjectRequest;
import com.aifullstack.backend.entity.Project;
import com.aifullstack.backend.entity.Project.Status;
import com.aifullstack.backend.entity.User;
import com.aifullstack.backend.exception.ForbiddenException;
import com.aifullstack.backend.exception.NotFoundException;
import com.aifullstack.backend.repository.ProjectRepository;
import com.aifullstack.backend.repository.UserRepository;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;

@Slf4j
@Service
@RequiredArgsConstructor
public class ProjectService {

    private final ProjectRepository projectRepository;
    private final UserRepository userRepository;

    @Transactional(readOnly = true)
    public Page<ProjectDto> list(Status status, Pageable pageable) {
        return projectRepository.searchWithOwner(status, pageable)
                .map(ProjectDto::from);
    }

    @Transactional(readOnly = true)
    public ProjectDto get(Long id) {
        Project project = projectRepository.findWithOwner(id)
                .orElseThrow(() -> new NotFoundException(
                        "프로젝트를 찾을 수 없습니다: " + id));
        return ProjectDto.from(project);
    }

    @Transactional
    public ProjectDto create(Long userId, ProjectRequest request) {
        User owner = userRepository.findById(userId)
                .orElseThrow(() -> new NotFoundException("사용자가 없습니다"));

        Project project = Project.builder()
                .owner(owner)
                .title(request.title())
                .description(request.description())
                .status(request.statusOrDefault())
                .techStack(request.techStack())
                .repoUrl(request.repoUrl())
                .demoUrl(request.demoUrl())
                .build();

        Project saved = projectRepository.save(project);
        log.info("프로젝트 등록: id={} title={}", saved.getId(),
                saved.getTitle());
        return ProjectDto.from(saved);
    }

    @Transactional
    public ProjectDto update(Long userId, String role, Long id,
                             ProjectRequest request) {
        Project project = projectRepository.findWithOwner(id)
                .orElseThrow(() -> new NotFoundException(
                        "프로젝트를 찾을 수 없습니다: " + id));

        boolean isOwner = project.getOwner().getId().equals(userId);
        if (!isOwner && !"ADMIN".equals(role)) {
            throw new ForbiddenException("본인의 프로젝트만 수정할 수 있습니다");
        }

        project.setTitle(request.title());
        project.setDescription(request.description());
        project.setStatus(request.statusOrDefault());
        project.setTechStack(request.techStack());
        project.setRepoUrl(request.repoUrl());
        project.setDemoUrl(request.demoUrl());
        // 트랜잭션이 끝날 때 변경 내용이 자동으로 반영된다 (더티 체킹)
        return ProjectDto.from(project);
    }

    @Transactional
    public void delete(Long id) {
        if (!projectRepository.existsById(id)) {
            throw new NotFoundException("프로젝트를 찾을 수 없습니다: " + id);
        }
        projectRepository.deleteById(id);
        log.info("프로젝트 삭제: id={}", id);
    }
}
