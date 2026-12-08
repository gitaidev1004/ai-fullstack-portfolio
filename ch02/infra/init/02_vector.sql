-- RAG 문서 저장용 표
CREATE EXTENSION IF NOT EXISTS vector;

-- 업로드한 원본 문서
CREATE TABLE IF NOT EXISTS document (
    id          BIGSERIAL PRIMARY KEY,
    user_id     BIGINT      NOT NULL,
    title       VARCHAR(300) NOT NULL,
    file_name   VARCHAR(300) NOT NULL,
    page_count  INTEGER     NOT NULL DEFAULT 0,
    chunk_count INTEGER     NOT NULL DEFAULT 0,
    created_at  TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 문서를 잘게 나눈 조각과 임베딩
CREATE TABLE IF NOT EXISTS doc_chunk (
    id          BIGSERIAL PRIMARY KEY,
    document_id BIGINT      NOT NULL REFERENCES document(id)
                            ON DELETE CASCADE,
    chunk_index INTEGER     NOT NULL,
    page        INTEGER     NOT NULL DEFAULT 0,
    content     TEXT        NOT NULL,
    embedding   vector(1536),          -- text-embedding-3-small 차원
    created_at  TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 유사도 검색용 인덱스 (코사인 거리)
CREATE INDEX IF NOT EXISTS idx_chunk_embedding
    ON doc_chunk USING ivfflat (embedding vector_cosine_ops)
    WITH (lists = 100);

CREATE INDEX IF NOT EXISTS idx_chunk_document
    ON doc_chunk (document_id, chunk_index);
