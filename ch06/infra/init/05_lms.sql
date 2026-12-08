-- 강의
CREATE TABLE IF NOT EXISTS course (
    id          BIGSERIAL PRIMARY KEY,
    title       VARCHAR(200) NOT NULL,
    instructor  VARCHAR(60)  NOT NULL,
    description TEXT,
    created_at  TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 차시 (강의 하나에 여러 차시)
CREATE TABLE IF NOT EXISTS lesson (
    id           BIGSERIAL PRIMARY KEY,
    course_id    BIGINT       NOT NULL REFERENCES course(id)
                              ON DELETE CASCADE,
    seq          INTEGER      NOT NULL,
    title        VARCHAR(200) NOT NULL,
    duration_sec INTEGER      NOT NULL DEFAULT 0,
    transcript   TEXT,                       -- 자막 원본
    ai_summary   TEXT,                       -- AI 요약 결과 (캐시)
    summarized_at TIMESTAMP
);

-- 수강 진도 (사용자 × 차시)
CREATE TABLE IF NOT EXISTS progress (
    id           BIGSERIAL PRIMARY KEY,
    user_id      BIGINT    NOT NULL,
    lesson_id    BIGINT    NOT NULL REFERENCES lesson(id)
                           ON DELETE CASCADE,
    watched_sec  INTEGER   NOT NULL DEFAULT 0,
    completed    BOOLEAN   NOT NULL DEFAULT FALSE,
    updated_at   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (user_id, lesson_id)
);

CREATE INDEX IF NOT EXISTS idx_lesson_course ON lesson (course_id, seq);
CREATE INDEX IF NOT EXISTS idx_progress_user ON progress (user_id);

-- 예제 자료
INSERT INTO course (title, instructor, description)
SELECT '스프링 부트로 배우는 REST API', '김강사',
       'Spring Boot 4 기반 REST API 개발 과정'
WHERE NOT EXISTS (SELECT 1 FROM course);
