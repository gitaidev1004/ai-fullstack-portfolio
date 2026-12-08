package com.aifullstack.backend.controller;

import java.time.LocalDate;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Sort;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import com.aifullstack.backend.entity.Project.Status;
import com.aifullstack.backend.repository.ProjectRepository;
import com.aifullstack.backend.repository.UserRepository;

import lombok.RequiredArgsConstructor;

/** 관리자 전용 API — ADMIN 역할만 호출할 수 있다 */
@RestController
@RequestMapping("/api/admin")
@PreAuthorize("hasRole('ADMIN')")
@RequiredArgsConstructor
public class AdminController {

    private final UserRepository userRepository;
    private final ProjectRepository projectRepository;

    @GetMapping("/summary")
    public ResponseEntity<Map<String, Object>> summary() {
        Map<String, Object> body = new LinkedHashMap<>();

        body.put("userCount", userRepository.count());
        body.put("newUserCount", userRepository.countByCreatedAtAfter(
                LocalDate.now().minusDays(1).atStartOfDay()));
        body.put("projectCount", projectRepository.count());
        body.put("doingCount", projectRepository
                .findByStatusOrderByCreatedAtDesc(Status.DOING).size());

        // AI 호출 통계는 7장에서 실제 수집으로 교체한다
        body.put("aiCallCount", 1284);
        body.put("aiCostText", "비용 $0.42");
        body.put("avgResponseMs", 412);
        body.put("p95Text", "p95 980ms");

        List<Integer> calls = List.of(820, 940, 1120, 880, 1240, 1310, 1284);
        List<String> labels = new ArrayList<>();
        for (int i = 6; i >= 0; i--) {
            labels.add(LocalDate.now().minusDays(i)
                    .format(java.time.format.DateTimeFormatter
                            .ofPattern("MM-dd")));
        }
        body.put("dailyCalls", calls);
        body.put("dailyLabels", labels);

        return ResponseEntity.ok(body);
    }

    @GetMapping("/users")
    public ResponseEntity<?> users(
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "10") int size) {

        var pageable = PageRequest.of(page, Math.min(size, 50),
                Sort.by(Sort.Direction.DESC, "id"));
        return ResponseEntity.ok(userRepository.findAll(pageable)
                .map(u -> Map.of(
                        "id", u.getId(),
                        "email", u.getEmail(),
                        "username", u.getUsername(),
                        "role", u.getRole())));
    }
}
