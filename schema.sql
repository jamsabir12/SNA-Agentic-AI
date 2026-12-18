CREATE TABLE IF NOT EXISTS execution_history (
    id SERIAL PRIMARY KEY,
    user_request TEXT NOT NULL,
    tool_used VARCHAR(100) NOT NULL,
    result JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

GRANT SELECT, INSERT ON execution_history TO agentuser;
GRANT USAGE, SELECT ON SEQUENCE execution_history_id_seq TO agentuser;
