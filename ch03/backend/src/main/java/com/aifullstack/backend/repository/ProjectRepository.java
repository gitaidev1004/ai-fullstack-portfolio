package com.aifullstack.backend.repository;

import java.util.List;
import java.util.Optional;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import com.aifullstack.backend.entity.Project;
import com.aifullstack.backend.entity.Project.Status;

public interface ProjectRepository extends JpaRepository<Project, Long> {

    /** 메서드 이름만으로 질의가 만들어진다 */
    Page<Project> findByOwnerIdOrderByCreatedAtDesc(Long ownerId,
                                                    Pageable pageable);

    List<Project> findByStatusOrderByCreatedAtDesc(Status status);

    long countByOwnerIdAndStatus(Long ownerId, Status status);

    /** 연관 객체를 한 번에 가져와 N+1 문제를 막는다 */
    @Query("""
           SELECT p FROM Project p
            JOIN FETCH p.owner
            WHERE (:status IS NULL OR p.status = :status)
            ORDER BY p.createdAt DESC
           """)
    Page<Project> searchWithOwner(@Param("status") Status status,
                                  Pageable pageable);

    @Query("""
           SELECT p FROM Project p JOIN FETCH p.owner
            WHERE p.id = :id
           """)
    Optional<Project> findWithOwner(@Param("id") Long id);

    /** 통계 — 상태별 개수 */
    @Query("""
           SELECT p.status, COUNT(p) FROM Project p
            GROUP BY p.status
           """)
    List<Object[]> countGroupByStatus();
}
