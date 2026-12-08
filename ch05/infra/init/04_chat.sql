-- 대화방
CREATE TABLE IF NOT EXISTS chat_room (
    id         BIGSERIAL PRIMARY KEY,
    user_id    BIGINT       NOT NULL,
    title      VARCHAR(200) NOT NULL DEFAULT '새 대화',
    created_at TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 대화 내용 (한 줄이 말풍선 하나)
CREATE TABLE IF NOT EXISTS chat_message (
    id         BIGSERIAL PRIMARY KEY,
    room_id    BIGINT      NOT NULL REFERENCES chat_room(id)
                           ON DELETE CASCADE,
    role       VARCHAR(10) NOT NULL,          -- user 또는 assistant
    content    TEXT        NOT NULL,
    tokens     INTEGER     NOT NULL DEFAULT 0,
    created_at TIMESTAMP   NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_message_room
    ON chat_message (room_id, id);
CREATE INDEX IF NOT EXISTS idx_room_user
    ON chat_room (user_id, created_at DESC);
