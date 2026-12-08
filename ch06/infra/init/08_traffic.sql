-- 관측 지점
CREATE TABLE IF NOT EXISTS traffic_spot (
    id        BIGSERIAL PRIMARY KEY,
    name      VARCHAR(100) NOT NULL,
    road      VARCHAR(100) NOT NULL,
    latitude  DOUBLE PRECISION,
    longitude DOUBLE PRECISION,
    speed_limit INTEGER NOT NULL DEFAULT 80
);

-- 관측값 (가장 빠르게 쌓이는 표)
CREATE TABLE IF NOT EXISTS traffic_data (
    id          BIGSERIAL PRIMARY KEY,
    spot_id     BIGINT    NOT NULL REFERENCES traffic_spot(id),
    speed       INTEGER   NOT NULL,
    vehicles    INTEGER   NOT NULL DEFAULT 0,
    measured_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 조회는 대부분 '특정 지점의 최근 자료' 이므로 그에 맞춘 인덱스
CREATE INDEX IF NOT EXISTS idx_traffic_spot_time
    ON traffic_data (spot_id, measured_at DESC);
CREATE INDEX IF NOT EXISTS idx_traffic_time
    ON traffic_data (measured_at DESC);

-- 이상 감지 기록
CREATE TABLE IF NOT EXISTS traffic_alert (
    id          BIGSERIAL PRIMARY KEY,
    spot_id     BIGINT      NOT NULL REFERENCES traffic_spot(id),
    alert_type  VARCHAR(30) NOT NULL,      -- SLOWDOWN, CONGESTION, ACCIDENT
    message     VARCHAR(300) NOT NULL,
    before_speed INTEGER,
    after_speed  INTEGER,
    created_at  TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 예제 지점
INSERT INTO traffic_spot (name, road, speed_limit)
SELECT * FROM (VALUES
    ('한남대교 북단', '강변북로', 80),
    ('반포대교 남단', '올림픽대로', 80),
    ('남산1호터널 입구', '소월로', 60)
) AS v(name, road, speed_limit)
WHERE NOT EXISTS (SELECT 1 FROM traffic_spot);
