"""
Youth Skill Development and Internship Finder
Flask Full-Stack Web Application

Two Core Modules:
- Module 1: Package-Based Skill and Course Finder
- Module 2: Internship Finder
"""

import os
import json
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from config import Config
from models import (
    get_latest_student, get_student_by_id, save_or_update_student,
    get_filtered_internships, get_internship_by_id, add_new_internship,
    delete_internship_by_id, get_internship_metrics,
    save_recommendation_history, get_latest_recommendation_for_student
)
from modules.profile import validate_student_profile
from modules.recommendations import generate_learning_path
from modules.internships import validate_internship_entry

app = Flask(__name__)
app.config.from_object(Config)

# -------------------------------------------------------------
# LANDING PAGE & DASHBOARD
# -------------------------------------------------------------

@app.route('/')
def index():
    """Landing Page (Page 1)"""
    student = get_latest_student()
    metrics = get_internship_metrics()
    return render_template('index.html', student=student, metrics=metrics)

@app.route('/dashboard')
def dashboard():
    """Student Dashboard (Page 2)"""
    student = get_latest_student()
    recommendation_data = None
    if student:
        latest_rec = get_latest_recommendation_for_student(student['id'])
        if latest_rec:
            recommendation_data = latest_rec['recommendations_json']
        else:
            # Generate path automatically for current student profile
            rec_result = generate_learning_path(student)
            save_recommendation_history(student['id'], student, student['target_package'], rec_result)
            recommendation_data = rec_result
            
    metrics = get_internship_metrics()
    return render_template('dashboard.html', 
                           student=student, 
                           recommendation_data=recommendation_data, 
                           metrics=metrics)

# -------------------------------------------------------------
# MODULE 1: PACKAGE-BASED SKILL AND COURSE FINDER
# -------------------------------------------------------------

@app.route('/profile', methods=['GET', 'POST'])
def profile():
    """Academic Profile Form (Page 3)"""
    errors = {}
    student = get_latest_student()

    if request.method == 'POST':
        is_valid, result = validate_student_profile(request.form)
        if is_valid:
            # Preserve existing ID if updating
            if student:
                result['id'] = student['id']
            student_id = save_or_update_student(result)
            result['id'] = student_id
            
            # Generate and cache recommendations
            learning_path = generate_learning_path(result)
            save_recommendation_history(student_id, result, result['target_package'], learning_path)
            
            flash("Profile updated and personalized learning path generated successfully!", "success")
            return redirect(url_for('recommendations'))
        else:
            errors = result
            flash("Please fix the highlighted errors in the form.", "danger")
            # Build student dict for form re-fill
            student = {
                'name': request.form.get('name', ''),
                'branch': request.form.get('branch', ''),
                'semester': request.form.get('semester', 1),
                'cgpa': request.form.get('cgpa', 7.0),
                'programming_level': request.form.get('programming_level', 'Beginner'),
                'known_languages': request.form.getlist('known_languages'),
                'known_skills': request.form.getlist('known_skills'),
                'target_package': request.form.get('target_package', '6 LPA')
            }

    return render_template('profile.html',
                           student=student,
                           errors=errors,
                           branches=Config.BRANCHES,
                           packages=Config.PACKAGE_TIERS,
                           levels=Config.KNOWLEDGE_LEVELS)

@app.route('/recommendations', methods=['GET', 'POST'])
def recommendations():
    """Skill Recommendations View (Page 4)"""
    student = get_latest_student()

    if request.method == 'POST':
        # Direct generation from form
        is_valid, result = validate_student_profile(request.form)
        if is_valid:
            student_id = save_or_update_student(result)
            result['id'] = student_id
            student = result
            learning_path = generate_learning_path(student)
            save_recommendation_history(student_id, student, student['target_package'], learning_path)
        else:
            flash("Please ensure all profile inputs are valid before generating recommendations.", "danger")
            return redirect(url_for('profile'))
    else:
        if not student:
            flash("Please fill in your academic profile to generate a customized learning path.", "info")
            return redirect(url_for('profile'))
        
        # Check if saved or generate fresh
        latest_rec = get_latest_recommendation_for_student(student['id'])
        if latest_rec and latest_rec.get('target_package') == student.get('target_package'):
            learning_path = latest_rec['recommendations_json']
        else:
            learning_path = generate_learning_path(student)
            save_recommendation_history(student['id'], student, student['target_package'], learning_path)

    return render_template('recommendations.html',
                           student=student,
                           path_data=learning_path)

# -------------------------------------------------------------
# MODULE 2: INTERNSHIP FINDER
# -------------------------------------------------------------

@app.route('/internships')
def internships():
    """Internship Finder & Discovery Directory (Page 5)"""
    # Parse filter query params
    search_query = request.args.get('search', '').strip()
    org_type = request.args.get('org_type', 'all').strip()
    domain = request.args.get('domain', 'all').strip()
    location = request.args.get('location', 'all').strip()
    work_mode = request.args.get('work_mode', 'all').strip()
    is_verified = request.args.get('is_verified', '')

    filter_dict = {
        'search': search_query,
        'org_type': org_type,
        'domain': domain,
        'location': location,
        'work_mode': work_mode,
        'is_verified': int(is_verified) if is_verified in ['0', '1'] else None
    }

    results = get_filtered_internships(filter_dict)
    metrics = get_internship_metrics()
    student = get_latest_student()

    return render_template('internships.html',
                           internships=results,
                           metrics=metrics,
                           filters=filter_dict,
                           student=student)

@app.route('/internships/add', methods=['POST'])
def add_internship():
    """Data management route: Add new internship listing"""
    is_valid, result = validate_internship_entry(request.form)
    if is_valid:
        new_id = add_new_internship(result)
        flash(f"New internship opportunity '{result['title']}' added successfully!", "success")
    else:
        error_msg = "; ".join(result.values())
        flash(f"Failed to add listing: {error_msg}", "danger")
    return redirect(url_for('internships'))

@app.route('/internships/delete/<int:item_id>', methods=['POST'])
def delete_internship(item_id):
    """Data management route: Delete an internship listing"""
    deleted = delete_internship_by_id(item_id)
    if deleted:
        flash("Internship listing removed.", "info")
    else:
        flash("Item could not be found.", "warning")
    return redirect(url_for('internships'))

# -------------------------------------------------------------
# REST APIs FOR TESTING & DYNAMIC CLIENTS
# -------------------------------------------------------------

@app.route('/api/internships', methods=['GET'])
def api_get_internships():
    """REST API: Get filtered internships as JSON"""
    filters = {
        'search': request.args.get('search', ''),
        'org_type': request.args.get('org_type', 'all'),
        'domain': request.args.get('domain', 'all'),
        'location': request.args.get('location', 'all'),
        'work_mode': request.args.get('work_mode', 'all'),
        'is_verified': int(request.args.get('is_verified')) if request.args.get('is_verified') in ['0', '1'] else None
    }
    listings = get_filtered_internships(filters)
    return jsonify({
        'status': 'success',
        'count': len(listings),
        'internships': listings
    })

@app.route('/api/recommendations/generate', methods=['POST'])
def api_generate_recommendation():
    """REST API: Generate learning path for any arbitrary profile payload"""
    data = request.get_json(force=True) if request.is_json else request.form.to_dict()
    # Normalize known languages and skills if list or string
    if isinstance(data.get('known_languages'), str):
        try:
            data['known_languages'] = json.loads(data['known_languages'])
        except Exception:
            data['known_languages'] = [s.strip() for s in data['known_languages'].split(',') if s.strip()]
    if isinstance(data.get('known_skills'), str):
        try:
            data['known_skills'] = json.loads(data['known_skills'])
        except Exception:
            data['known_skills'] = [s.strip() for s in data['known_skills'].split(',') if s.strip()]

    learning_path = generate_learning_path(data)
    return jsonify({
        'status': 'success',
        'learning_path': learning_path
    })

if __name__ == '__main__':
    # Initialize DB if not present
    if not os.path.exists(Config.DATABASE_PATH):
        from database.init_db import init_database
        init_database()
    app.run(host='127.0.0.1', port=5000, debug=True)
