-- Schema cho ứng dụng luyện thi Python (PyQuest)

CREATE TABLE IF NOT EXISTS users (
    id                INTEGER PRIMARY KEY AUTOINCREMENT,
    username          TEXT    NOT NULL UNIQUE,
    display_name      TEXT    NOT NULL,
    password_hash     TEXT    NOT NULL,
    xp                INTEGER NOT NULL DEFAULT 0,
    hearts            INTEGER NOT NULL DEFAULT 5,
    hearts_updated_at INTEGER NOT NULL DEFAULT 0,
    streak            INTEGER NOT NULL DEFAULT 0,
    longest_streak    INTEGER NOT NULL DEFAULT 0,
    last_active_date  TEXT,
    daily_goal        INTEGER NOT NULL DEFAULT 30,
    avatar_color      TEXT    NOT NULL DEFAULT '#1cb0f6',
    created_at        TEXT    NOT NULL DEFAULT (date('now', 'localtime'))
);

-- kind = 'path' (lộ trình học) hoặc 'exam' (bộ đề thi thử)
CREATE TABLE IF NOT EXISTS units (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    slug        TEXT    NOT NULL UNIQUE,
    kind        TEXT    NOT NULL DEFAULT 'path',
    position    INTEGER NOT NULL,
    title       TEXT    NOT NULL,
    description TEXT    NOT NULL DEFAULT '',
    color       TEXT    NOT NULL DEFAULT '#58cc02',
    guide       TEXT    NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS lessons (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    slug       TEXT    NOT NULL UNIQUE,
    unit_id    INTEGER NOT NULL REFERENCES units(id),
    position   INTEGER NOT NULL,
    title      TEXT    NOT NULL,
    subtitle   TEXT    NOT NULL DEFAULT '',
    time_limit INTEGER            -- giây, chỉ dùng cho đề thi
);

-- type: mcq | fill | arrange
-- data   (JSON): mcq -> {"options": [...]}, arrange -> {"tokens": [...], "lines": bool}
-- answer (JSON): mcq -> index, fill -> [đáp án chấp nhận], arrange -> [[token...], ...]
CREATE TABLE IF NOT EXISTS questions (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    slug        TEXT    NOT NULL UNIQUE,
    lesson_id   INTEGER NOT NULL REFERENCES lessons(id),
    position    INTEGER NOT NULL,
    type        TEXT    NOT NULL,
    prompt      TEXT    NOT NULL,
    code        TEXT,
    data        TEXT    NOT NULL DEFAULT '{}',
    answer      TEXT    NOT NULL,
    explanation TEXT    NOT NULL DEFAULT '',
    topic       TEXT    NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS progress (
    user_id           INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    lesson_id         INTEGER NOT NULL REFERENCES lessons(id),
    times_completed   INTEGER NOT NULL DEFAULT 0,
    best_score        INTEGER NOT NULL DEFAULT 0,
    last_completed_at TEXT,
    PRIMARY KEY (user_id, lesson_id)
);

-- Mỗi lượt làm bài (lesson / practice / exam)
CREATE TABLE IF NOT EXISTS runs (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id      INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    lesson_id    INTEGER REFERENCES lessons(id),
    mode         TEXT    NOT NULL,
    question_ids TEXT    NOT NULL,
    started_at   INTEGER NOT NULL,
    finished_at  INTEGER,
    score        INTEGER,
    total        INTEGER,
    xp           INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS run_answers (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    run_id      INTEGER NOT NULL REFERENCES runs(id) ON DELETE CASCADE,
    question_id INTEGER NOT NULL REFERENCES questions(id),
    answer      TEXT,
    correct     INTEGER NOT NULL,
    created_at  INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS mistakes (
    user_id       INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    question_id   INTEGER NOT NULL REFERENCES questions(id),
    wrong_count   INTEGER NOT NULL DEFAULT 1,
    last_wrong_at INTEGER NOT NULL,
    PRIMARY KEY (user_id, question_id)
);

CREATE TABLE IF NOT EXISTS xp_log (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id    INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    amount     INTEGER NOT NULL,
    reason     TEXT    NOT NULL,
    day        TEXT    NOT NULL,
    created_at INTEGER NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_lessons_unit      ON lessons(unit_id, position);
CREATE INDEX IF NOT EXISTS idx_questions_lesson  ON questions(lesson_id, position);
CREATE INDEX IF NOT EXISTS idx_run_answers_run   ON run_answers(run_id);
CREATE INDEX IF NOT EXISTS idx_runs_user         ON runs(user_id, mode);
CREATE INDEX IF NOT EXISTS idx_xp_log_user_day   ON xp_log(user_id, day);
