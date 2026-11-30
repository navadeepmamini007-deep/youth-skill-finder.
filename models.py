"""
Database access models and repository helper functions.
Provides clean SQLite operations for Students, Learning Resources, Internships, and Recommendations.
"""
import sqlite3
import json
from config import Config

def get_db():
    conn = sqlite3.connect(Config.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# -------------------------------------------------------------
# STUDENT PROFILE REPOSITORY
# -------------------------------------------------------------

def get_student_by_id(student_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE id = ?", (student_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None
    d = dict(row)
    d['known_languages'] = json.loads(d['known_languages']) if d['known_languages'] else []
    d['known_skills'] = json.loads(d['known_skills']) if d['known_skills'] else []
    return d

def get_latest_student():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students ORDER BY id DESC LIMIT 1")
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None
    d = dict(row)
    d['known_languages'] = json.loads(d['known_languages']) if d['known_languages'] else []
    d['known_skills'] = json.loads(d['known_skills']) if d['known_skills'] else []
    return d

def save_or_update_student(data):
    """
    Saves new student profile or updates existing if student_id provided.
    Returns the student_id.
    """
    conn = get_db()
    cursor = conn.cursor()
    
    known_langs = json.dumps(data.get('known_languages', []))
    known_sk = json.dumps(data.get('known_skills', []))
    
    student_id = data.get('id')
    if student_id:
        cursor.execute("""
            UPDATE students SET
                name = ?, branch = ?, semester = ?, cgpa = ?,
                programming_level = ?, known_languages = ?,
                known_skills = ?, target_package = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        """, (
            data['name'], data['branch'], int(data['semester']), float(data['cgpa']),
            data['programming_level'], known_langs, known_sk,
            data['target_package'], student_id
        ))
    else:
        cursor.execute("""
            INSERT INTO students (
                name, branch, semester, cgpa, programming_level,
                known_languages, known_skills, target_package
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data['name'], data['branch'], int(data['semester']), float(data['cgpa']),
            data['programming_level'], known_langs, known_sk,
            data['target_package']
        ))
        student_id = cursor.lastrowid
        
    conn.commit()
    conn.close()
    return student_id

# -------------------------------------------------------------
# LEARNING RESOURCES REPOSITORY
# -------------------------------------------------------------

def get_all_learning_resources():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM learning_resources ORDER BY id ASC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_resource_by_key(resource_key):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM learning_resources WHERE resource_key = ?", (resource_key,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

# -------------------------------------------------------------
# INTERNSHIP REPOSITORY & FILTER ENGINE
# -------------------------------------------------------------

def get_filtered_internships(filters=None):
    """
    Search and filter internships by keyword, domain, org_type, location, work_mode, verification status.
    """
    if filters is None:
        filters = {}

    conn = get_db()
    cursor = conn.cursor()
    
    query = "SELECT * FROM internships WHERE 1=1"
    params = []

    keyword = filters.get('search', '').strip()
    if keyword:
        query += """ AND (
            title LIKE ? OR 
            organization LIKE ? OR 
            domain LIKE ? OR 
            description LIKE ?
        )"""
        kw_param = f"%{keyword}%"
        params.extend([kw_param, kw_param, kw_param, kw_param])

    org_type = filters.get('org_type', '').strip()
    if org_type and org_type.lower() != 'all':
        if org_type.lower() == 'government':
            query += " AND org_type LIKE '%Government%'"
        elif org_type.lower() == 'private':
            query += " AND (org_type LIKE '%Private%' OR org_type LIKE '%Startup%')"
        else:
            query += " AND org_type = ?"
            params.append(org_type)

    domain = filters.get('domain', '').strip()
    if domain and domain.lower() != 'all':
        query += " AND domain LIKE ?"
        params.append(f"%{domain}%")

    location = filters.get('location', '').strip()
    if location and location.lower() != 'all':
        query += " AND location LIKE ?"
        params.append(f"%{location}%")

    work_mode = filters.get('work_mode', '').strip()
    if work_mode and work_mode.lower() != 'all':
        query += " AND work_mode = ?"
        params.append(work_mode)

    is_verified = filters.get('is_verified')
    if is_verified is not None and str(is_verified) != '':
        query += " AND is_verified = ?"
        params.append(int(is_verified))

    query += " ORDER BY deadline ASC, id DESC"
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def get_internship_by_id(internship_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM internships WHERE id = ?", (internship_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def add_new_internship(data):
    """
    Adds a new internship record to the database (Section 5.D management mechanism).
    """
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO internships (
            title, organization, org_type, domain, location,
            work_mode, eligibility, stipend, duration, deadline,
            official_source, application_url, is_verified, description
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data['title'], data['organization'], data['org_type'], data['domain'],
        data['location'], data['work_mode'], data['eligibility'], data['stipend'],
        data['duration'], data['deadline'], data['official_source'],
        data['application_url'], int(data.get('is_verified', 1)), data['description']
    ))
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return new_id

def delete_internship_by_id(internship_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM internships WHERE id = ?", (internship_id,))
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted

def get_internship_metrics():
    """
    Calculates summary metrics for dashboard and filter badges.
    """
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM internships")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM internships WHERE org_type LIKE '%Government%'")
    govt_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM internships WHERE org_type LIKE '%Private%' OR org_type LIKE '%Startup%'")
    private_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM internships WHERE work_mode = 'Remote'")
    remote_count = cursor.fetchone()[0]
    
    conn.close()
    return {
        "total": total,
        "government": govt_count,
        "private": private_count,
        "remote": remote_count
    }

# -------------------------------------------------------------
# RECOMMENDATION HISTORY REPOSITORY
# -------------------------------------------------------------

def save_recommendation_history(student_id, student_profile, target_package, recommendations):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO saved_recommendations (
            student_id, student_profile_snapshot, target_package, recommendations_json
        ) VALUES (?, ?, ?, ?)
    """, (
        student_id,
        json.dumps(student_profile),
        target_package,
        json.dumps(recommendations)
    ))
    saved_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return saved_id

def get_latest_recommendation_for_student(student_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM saved_recommendations 
        WHERE student_id = ? 
        ORDER BY id DESC LIMIT 1
    """, (student_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None
    d = dict(row)
    d['student_profile_snapshot'] = json.loads(d['student_profile_snapshot'])
    d['recommendations_json'] = json.loads(d['recommendations_json'])
    return d
