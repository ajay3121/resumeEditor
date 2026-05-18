-- =========================================================
-- EXTENSIONS
-- =========================================================

CREATE EXTENSION IF NOT EXISTS vector;
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";



-- =========================================================
-- EXPERIENCES
-- =========================================================

CREATE TABLE experiences (

    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    company_name TEXT NOT NULL,

    role_title TEXT NOT NULL,

    employment_type TEXT,

    start_date DATE,

    end_date DATE,

    domain TEXT,

    location TEXT,

    created_at TIMESTAMP DEFAULT NOW(),

    updated_at TIMESTAMP DEFAULT NOW(),

    CONSTRAINT unique_company_role
    UNIQUE(company_name, role_title, start_date)
);



-- =========================================================
-- EVIDENCE_UNITS
-- =========================================================

CREATE TABLE evidence_units (

    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    experience_id UUID NOT NULL
        REFERENCES experiences(id)
        ON DELETE CASCADE,

    evidence_type TEXT NOT NULL,

    raw_description TEXT NOT NULL,

    embedding VECTOR(1536),

    embedding_model TEXT,

    metadata JSONB DEFAULT '{}'::jsonb,

    created_at TIMESTAMP DEFAULT NOW(),

    updated_at TIMESTAMP DEFAULT NOW(),

    CONSTRAINT evidence_type_check
    CHECK (
        evidence_type IN (
            'integration',
            'backend',
            'distributed_systems',
            'reliability',
            'observability',
            'performance',
            'infra',
            'api_design',
            'architecture',
            'automation',
            'testing',
            'data_pipeline'
        )
    )
);



-- =========================================================
-- VECTOR INDEX
-- =========================================================

CREATE INDEX evidence_embedding_hnsw_idx
ON evidence_units
USING hnsw (embedding vector_cosine_ops);



-- =========================================================
-- FULL TEXT SEARCH INDEX
-- =========================================================

CREATE INDEX evidence_description_fts_idx
ON evidence_units
USING GIN (
    to_tsvector('english', raw_description)
);



-- =========================================================
-- METADATA INDEX
-- =========================================================

CREATE INDEX evidence_metadata_gin_idx
ON evidence_units
USING gin(metadata);



-- =========================================================
-- PROJECTS
-- =========================================================

CREATE TABLE projects (

    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    title TEXT NOT NULL,

    description TEXT NOT NULL,

    embedding VECTOR(1536),

    embedding_model TEXT,

    github_url TEXT,

    metadata JSONB DEFAULT '{}'::jsonb,

    created_at TIMESTAMP DEFAULT NOW(),

    updated_at TIMESTAMP DEFAULT NOW()
);



-- =========================================================
-- PROJECT VECTOR INDEX
-- =========================================================

CREATE INDEX projects_embedding_hnsw_idx
ON projects
USING hnsw (embedding vector_cosine_ops);



-- =========================================================
-- PROJECT METADATA INDEX
-- =========================================================

CREATE INDEX projects_metadata_gin_idx
ON projects
USING gin(metadata);



-- =========================================================
-- SKILLS
-- =========================================================

CREATE TABLE skills (

    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    skill_name TEXT NOT NULL UNIQUE,

    category TEXT,

    metadata JSONB DEFAULT '{}'::jsonb,

    created_at TIMESTAMP DEFAULT NOW()
);



-- =========================================================
-- EVIDENCE SKILL LINKS
-- =========================================================

CREATE TABLE evidence_skill_links (

    evidence_id UUID NOT NULL
        REFERENCES evidence_units(id)
        ON DELETE CASCADE,

    skill_id UUID NOT NULL
        REFERENCES skills(id)
        ON DELETE CASCADE,

    confidence FLOAT DEFAULT 1.0,

    PRIMARY KEY (evidence_id, skill_id)
);



-- =========================================================
-- GENERATION HISTORY
-- =========================================================

CREATE TABLE generation_history (

    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    company_name TEXT,

    role_title TEXT,

    jd_input JSONB NOT NULL,

    generated_yaml TEXT NOT NULL,

    generated_summary TEXT,

    generation_model TEXT,

    source_files JSONB,

    generation_metadata JSONB DEFAULT '{}'::jsonb,

    created_at TIMESTAMP DEFAULT NOW()
);



-- =========================================================
-- RETRIEVAL LOGS
-- =========================================================

CREATE TABLE retrieval_logs (

    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),

    generation_id UUID
        REFERENCES generation_history(id)
        ON DELETE CASCADE,

    query_text TEXT NOT NULL,

    retrieval_results JSONB NOT NULL,

    created_at TIMESTAMP DEFAULT NOW()
);