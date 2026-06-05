-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS pgvector;
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- Create candidates table
CREATE TABLE IF NOT EXISTS candidates (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    full_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    role TEXT,
    skills TEXT[] DEFAULT '{}',
    experience_years FLOAT,
    location TEXT,
    resume_text TEXT,
    embedding vector(384),
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Create vector index for fast similarity search (ivfflat)
-- Note: ivfflat requires a MIN number of vectors and an index build;
-- tune `lists` based on dataset size.
CREATE INDEX IF NOT EXISTS idx_candidates_embedding ON candidates USING ivfflat (embedding vector_cosine_ops) WITH (lists = 100);

-- Optional index on experience and location for filtering
CREATE INDEX IF NOT EXISTS idx_candidates_experience ON candidates (experience_years);
CREATE INDEX IF NOT EXISTS idx_candidates_location ON candidates (location);
