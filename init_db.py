"""
Database initialization script for Youth Skill Development and Internship Finder.
"""
import sqlite3
import os
import sys

# Ensure root directory is on Python path
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(CURRENT_DIR)
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from config import Config
from database.seed_data import LEARNING_RESOURCES, INTERNSHIPS_DATA

def init_database(db_path=None):
    if db_path is None:
        db_path = Config.DATABASE_PATH

    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
    schema_path = os.path.join(CURRENT_DIR, 'schema.sql')
    with open(schema_path, 'r', encoding='utf-8') as f:
        schema_sql = f.read()

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Execute schema
    cursor.executescript(schema_sql)
    print(f"[OK] Database schema initialized at: {db_path}")

    # Seed learning resources
    for r in LEARNING_RESOURCES:
        cursor.execute("""
            INSERT INTO learning_resources (
                resource_key, skill_name, course_name, provider,
                youtube_url, duration, alt_resource_name, alt_resource_url,
                summary, category, difficulty
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            r["resource_key"], r["skill_name"], r["course_name"], r["provider"],
            r["youtube_url"], r["duration"], r.get("alt_resource_name"), r.get("alt_resource_url"),
            r["summary"], r["category"], r["difficulty"]
        ))
    print(f"[OK] Seeded {len(LEARNING_RESOURCES)} verified learning resources.")

    # Seed internships
    for item in INTERNSHIPS_DATA:
        cursor.execute("""
            INSERT INTO internships (
                title, organization, org_type, domain, location,
                work_mode, eligibility, stipend, duration, deadline,
                official_source, application_url, is_verified, description
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            item["title"], item["organization"], item["org_type"], item["domain"],
            item["location"], item["work_mode"], item["eligibility"], item["stipend"],
            item["duration"], item["deadline"], item["official_source"],
            item["application_url"], item.get("is_verified", 1), item["description"]
        ))
    print(f"[OK] Seeded {len(INTERNSHIPS_DATA)} internship listings (verified & sample records).")

    # Seed an illustrative default student profile for quick dashboard experience
    cursor.execute("""
        INSERT INTO students (
            name, branch, semester, cgpa, programming_level,
            known_languages, known_skills, target_package
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        "Aditya Sharma",
        "Artificial Intelligence & Machine Learning (AIML)",
        5,
        8.2,
        "Intermediate",
        '["Python", "Java"]',
        '["Data Structures & Algorithms", "SQL / Relational Databases"]',
        "10 LPA"
    ))
    conn.commit()
    conn.close()
    print("[OK] Database initialization successfully completed.")

if __name__ == '__main__':
    init_database()
