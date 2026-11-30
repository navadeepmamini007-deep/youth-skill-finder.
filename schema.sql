-- Schema for Youth Skill Development and Internship Finder Platform

DROP TABLE IF EXISTS students;
DROP TABLE IF EXISTS learning_resources;
DROP TABLE IF EXISTS internships;
DROP TABLE IF EXISTS saved_recommendations;

CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    branch TEXT NOT NULL,
    semester INTEGER NOT NULL CHECK (semester BETWEEN 1 AND 8),
    cgpa REAL NOT NULL CHECK (cgpa >= 0.0 AND cgpa <= 10.0),
    programming_level TEXT NOT NULL, -- Beginner, Intermediate, Advanced
    known_languages TEXT NOT NULL DEFAULT '[]', -- JSON string of languages
    known_skills TEXT NOT NULL DEFAULT '[]',    -- JSON string of technical skills
    target_package TEXT NOT NULL,              -- 4 LPA, 6 LPA, 8 LPA, 10 LPA, 15 LPA
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE learning_resources (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    resource_key TEXT UNIQUE NOT NULL,
    skill_name TEXT NOT NULL,
    course_name TEXT NOT NULL,
    provider TEXT NOT NULL,
    youtube_url TEXT NOT NULL,
    duration TEXT NOT NULL,
    alt_resource_name TEXT,
    alt_resource_url TEXT,
    summary TEXT NOT NULL,
    category TEXT NOT NULL, -- Core, DSA, Web, AI_ML, Database, Systems, Aptitude, DevOps
    difficulty TEXT NOT NULL -- Beginner, Intermediate, Advanced
);

CREATE TABLE internships (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    organization TEXT NOT NULL,
    org_type TEXT NOT NULL, -- Private Company, Startup, Government / PSU
    domain TEXT NOT NULL,   -- Artificial Intelligence, Machine Learning, Python, Java, Web Development, Data Science, Cloud & DevOps, Cybersecurity
    location TEXT NOT NULL, -- Bangalore, Hyderabad, Pune, Delhi NCR, Mumbai, Remote, etc.
    work_mode TEXT NOT NULL, -- Remote, Hybrid, On-site
    eligibility TEXT NOT NULL,
    stipend TEXT NOT NULL,
    duration TEXT NOT NULL,
    deadline DATE NOT NULL,
    official_source TEXT NOT NULL,
    application_url TEXT NOT NULL,
    is_verified INTEGER DEFAULT 1, -- 1 = Verified Official Portal, 0 = Sample Demonstration Record
    description TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE saved_recommendations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    student_profile_snapshot TEXT NOT NULL,
    target_package TEXT NOT NULL,
    recommendations_json TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);

CREATE INDEX idx_internships_domain ON internships(domain);
CREATE INDEX idx_internships_org_type ON internships(org_type);
CREATE INDEX idx_internships_work_mode ON internships(work_mode);
CREATE INDEX idx_internships_location ON internships(location);
