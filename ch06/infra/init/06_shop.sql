-- 상품
CREATE TABLE IF NOT EXISTS product (
    id          BIGSERIAL PRIMARY KEY,
    name        VARCHAR(200)   NOT NULL,
    brand       VARCHAR(80),
    price       INTEGER        NOT NULL,
    discount    INTEGER        NOT NULL DEFAULT 0,   -- 할인율(%)
    stock       INTEGER        NOT NULL DEFAULT 0,
    description TEXT,
    created_at  TIMESTAMP      NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 리뷰
CREATE TABLE IF NOT EXISTS review (
    id         BIGSERIAL PRIMARY KEY,
    product_id BIGINT      NOT NULL REFERENCES product(id)
                           ON DELETE CASCADE,
    user_id    BIGINT      NOT NULL,
    rating     INTEGER     NOT NULL CHECK (rating BETWEEN 1 AND 5),
    content    TEXT        NOT NULL,
    sentiment  VARCHAR(10),            -- AI 분석 결과: 긍정/중립/부정
    created_at TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 상품별 AI 리뷰 요약 (캐시)
CREATE TABLE IF NOT EXISTS review_summary (
    product_id    BIGINT    PRIMARY KEY REFERENCES product(id)
                            ON DELETE CASCADE,
    summary       TEXT      NOT NULL,
    positive_rate INTEGER   NOT NULL DEFAULT 0,
    neutral_rate  INTEGER   NOT NULL DEFAULT 0,
    negative_rate INTEGER   NOT NULL DEFAULT 0,
    review_count  INTEGER   NOT NULL DEFAULT 0,
    updated_at    TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 주문
CREATE TABLE IF NOT EXISTS orders (
    id          BIGSERIAL PRIMARY KEY,
    user_id     BIGINT      NOT NULL,
    product_id  BIGINT      NOT NULL REFERENCES product(id),
    quantity    INTEGER     NOT NULL DEFAULT 1,
    total_price INTEGER     NOT NULL,
    status      VARCHAR(20) NOT NULL DEFAULT 'PAID',
    created_at  TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_review_product
    ON review (product_id, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_orders_user
    ON orders (user_id, created_at DESC);
