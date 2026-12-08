-- 채용 공고
CREATE TABLE IF NOT EXISTS job_posting (
    id             BIGSERIAL PRIMARY KEY,
    title          VARCHAR(200) NOT NULL,
    required_skill VARCHAR(500) NOT NULL,   -- 쉼표로 구분
    prefer_skill   VARCHAR(500),
    min_years      INTEGER      NOT NULL DEFAULT 0,
    description    TEXT,
    status         VARCHAR(20)  NOT NULL DEFAULT 'OPEN',
    created_at     TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 지원서
CREATE TABLE IF NOT EXISTS application (
    id          BIGSERIAL PRIMARY KEY,
    job_id      BIGINT       NOT NULL REFERENCES job_posting(id)
                             ON DELETE CASCADE,
    user_id     BIGINT       NOT NULL,
    applicant   VARCHAR(60)  NOT NULL,
    years       INTEGER      NOT NULL DEFAULT 0,
    skills      VARCHAR(500) NOT NULL,      -- 쉼표로 구분
    cover_letter TEXT,
    match_score INTEGER,                    -- AI 적합도 0~100
    match_reason TEXT,                      -- 점수 근거
    status      VARCHAR(20)  NOT NULL DEFAULT 'SUBMITTED',
    created_at  TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_application_job
    ON application (job_id, match_score DESC);
