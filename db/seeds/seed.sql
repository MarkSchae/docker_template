-- =========================
-- SEED DATA: Leaderboard App
-- =========================

-- Roles (system-required)
INSERT INTO roles (name)
VALUES ('admin'), ('user')
ON CONFLICT (name) DO NOTHING;

-- Categories (reference data, flexible)
INSERT INTO categories (name)
VALUES ('easy'), ('medium'), ('hard')
ON CONFLICT (name) DO NOTHING;

-- Default admin user
INSERT INTO users (username)
VALUES ('admin')
ON CONFLICT (username) DO NOTHING;

-- Assign admin role to admin user
INSERT INTO user_roles (user_id, role_id)
SELECT u.id, r.id
FROM users u
JOIN roles r ON r.name = 'admin'
WHERE u.username = 'admin'
ON CONFLICT DO NOTHING;