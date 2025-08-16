-- filepath: d:\SSMS\docker\postgres\primary\init.sql

-- Set default encryption to MD5 for compatibility
ALTER SYSTEM SET password_encryption = 'md5';

-- Create user with MD5-hashed password
DO $$
BEGIN
    IF NOT EXISTS (
        SELECT
    FROM pg_catalog.pg_roles
    WHERE rolname = 'admin'
    ) THEN
    CREATE ROLE admin
    WITH LOGIN SUPERUSER PASSWORD 'admin';
ELSE
ALTER ROLE admin WITH PASSWORD 'admin';
END
IF;
END
$$;

-- Create the database if it doesn't exist
DO $$
BEGIN
    IF NOT EXISTS (
        SELECT
    FROM pg_database
    WHERE datname = 'login_db'
    ) THEN
    CREATE DATABASE login_db
    OWNER admin;
END
IF;
END
$$;

CREATE TABLE
IF NOT EXISTS users
(
    id SERIAL PRIMARY KEY,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

--INSERT sample user
INSERT INTO users
    (username, password)
VALUES
    ('alice', 'password123');
INSERT INTO users
    (username, password)
VALUES
    ('bob', 'securepass');

-- Create an index on the username column for faster lookups
CREATE INDEX idx_users_username ON users (username);
