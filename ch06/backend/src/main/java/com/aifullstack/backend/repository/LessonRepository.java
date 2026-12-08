package com.aifullstack.backend.repository;

import java.util.List;
import java.util.Optional;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import com.aifullstack.backend.entity.Lesson;

public interface LessonRepository extends JpaRepository<Lesson, Long> {

    List<Lesson> findByCourseIdOrderBySeq(Long courseId);

    @Query("""
           SELECT l FROM Lesson l JOIN FETCH l.course
            WHERE l.id = :id
           """)
    Optional<Lesson> findWithCourse(@Param("id") Long id);

    /** 강의의 전체 차시 수 */
    long countByCourseId(Long courseId);
}
