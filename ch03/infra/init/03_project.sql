-- 3장에서 사용할 프로젝트 표
CREATE TABLE IF NOT EXISTS project (
    id          BIGSERIAL PRIMARY KEY,
    owner_id    BIGINT       NOT NULL REFERENCES users(id),
    title       VARCHAR(200) NOT NULL,
    description TEXT,
    status      VARCHAR(20)  NOT NULL DEFAULT 'TODO',
    tech_stack  VARCHAR(300),
    repo_url    VARCHAR(300),
    demo_url    VARCHAR(300),
    created_at  TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at  TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_project_owner
    ON project (owner_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_project_status
    ON project (status);
