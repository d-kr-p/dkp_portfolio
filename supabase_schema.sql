-- ============================================================================
-- Portfolio schema for Supabase (PostgreSQL)
-- Run this in: Supabase Dashboard → SQL Editor → New query → Run
-- ============================================================================

-- Projects table
CREATE TABLE IF NOT EXISTS projects (
  id              TEXT PRIMARY KEY,          -- URL slug, e.g. "customer-behaviour-analysis"
  name            TEXT NOT NULL,
  short_description TEXT NOT NULL DEFAULT '',
  category        TEXT NOT NULL,
  technologies    JSONB NOT NULL DEFAULT '[]'::jsonb,
  thumbnail       TEXT DEFAULT '',
  github          TEXT DEFAULT '',
  live_demo       TEXT DEFAULT '',
  overview        TEXT DEFAULT '',
  problem_statement TEXT DEFAULT '',
  objectives      JSONB NOT NULL DEFAULT '[]'::jsonb,
  features        JSONB NOT NULL DEFAULT '[]'::jsonb,
  screenshots     JSONB NOT NULL DEFAULT '[]'::jsonb,
  workflow        JSONB NOT NULL DEFAULT '[]'::jsonb,
  sort_order      INTEGER NOT NULL DEFAULT 0,
  is_featured     BOOLEAN NOT NULL DEFAULT false,
  created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Contact form messages
CREATE TABLE IF NOT EXISTS contact_messages (
  id         BIGSERIAL PRIMARY KEY,
  name       TEXT NOT NULL,
  email      TEXT NOT NULL,
  subject    TEXT DEFAULT '',
  message    TEXT NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Helpful indexes
CREATE INDEX IF NOT EXISTS idx_projects_category ON projects (category);
CREATE INDEX IF NOT EXISTS idx_projects_sort ON projects (sort_order);

-- Allow public read of projects (portfolio is public)
ALTER TABLE projects ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS "Public read projects" ON projects;
CREATE POLICY "Public read projects"
  ON projects FOR SELECT
  TO anon, authenticated
  USING (true);

-- Allow inserts via service role / anon for demo contact form
-- (For production, prefer inserting only from your Flask server with the service role key.)
ALTER TABLE contact_messages ENABLE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS "Allow insert contact messages" ON contact_messages;
CREATE POLICY "Allow insert contact messages"
  ON contact_messages FOR INSERT
  TO anon, authenticated
  WITH CHECK (true);

-- Optional: allow service role full access is automatic (bypasses RLS).
-- If you use the anon key from Flask and want to seed/update projects from the app,
-- add a temporary insert/update policy, or use the service_role key only on the server.

DROP POLICY IF EXISTS "Allow upsert projects from server" ON projects;
CREATE POLICY "Allow upsert projects from server"
  ON projects FOR ALL
  TO anon, authenticated
  USING (true)
  WITH CHECK (true);
