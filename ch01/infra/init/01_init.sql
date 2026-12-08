-- AI 풀스택 포트폴리오 공통 초기 스키마
-- 컨테이너 최초 생성 시 1회 자동 실행된다.

-- 벡터 검색 확장 (2.6절 RAG에서 사용)
CREATE EXTENSION IF NOT EXISTS vector;

-- 사용자 (2장 FastAPI, 3장 Spring Boot가 함께 사용)
CREATE TABLE IF NOT EXISTS users (
    id            BIGSERIAL PRIMARY KEY,
    email         VARCHAR(120) NOT NULL UNIQUE,
    username      VARCHAR(60)  NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role          VARCHAR(20)  NOT NULL DEFAULT 'USER',
    is_active     BOOLEAN      NOT NULL DEFAULT TRUE,
    created_at    TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_users_email ON users (email);

-- 요청 기록 (1.6절 점검 화면과 7장 모니터링에서 사용)
CREATE TABLE IF NOT EXISTS api_log (
    id          BIGSERIAL PRIMARY KEY,
    service     VARCHAR(30) NOT NULL,
    path        VARCHAR(200) NOT NULL,
    status_code INTEGER     NOT NULL,
    elapsed_ms  INTEGER     NOT NULL,
    created_at  TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_api_log_time
    ON api_log (created_at DESC);
