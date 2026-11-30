"""
Profile processing and validation logic for student academic input.
Provides strict validation and helpful user feedback error messages.
"""

from config import Config

def validate_student_profile(form_data):
    """
    Validates form data submitted by the student.
    Returns: (is_valid, cleaned_data_or_errors)
    """
    errors = {}
    cleaned = {}

    # 1. Student Name
    name = form_data.get('name', '').strip()
    if not name:
        errors['name'] = "Please enter your full name."
    elif len(name) < 2 or len(name) > 80:
        errors['name'] = "Name must be between 2 and 80 characters."
    else:
        cleaned['name'] = name

    # 2. Academic Branch
    branch = form_data.get('branch', '').strip()
    if not branch:
        errors['branch'] = "Please select your academic branch."
    else:
        cleaned['branch'] = branch

    # 3. Semester
    sem_raw = form_data.get('semester', '')
    try:
        semester = int(sem_raw)
        if semester < 1 or semester > 8:
            errors['semester'] = "Semester must be between 1 and 8."
        else:
            cleaned['semester'] = semester
    except (ValueError, TypeError):
        errors['semester'] = "Please provide a valid semester number (1 to 8)."

    # 4. CGPA
    cgpa_raw = form_data.get('cgpa', '')
    try:
        cgpa = float(cgpa_raw)
        if cgpa < 0.0 or cgpa > 10.0:
            errors['cgpa'] = "CGPA must be between 0.0 and 10.0."
        else:
            cleaned['cgpa'] = round(cgpa, 2)
    except (ValueError, TypeError):
        errors['cgpa'] = "Please provide a valid numeric CGPA (e.g., 7.5 or 8.2)."

    # 5. Programming Knowledge Level
    level = form_data.get('programming_level', '').strip()
    if level not in Config.KNOWLEDGE_LEVELS:
        errors['programming_level'] = f"Select a valid knowledge level: {', '.join(Config.KNOWLEDGE_LEVELS)}."
    else:
        cleaned['programming_level'] = level

    # 6. Programming Languages Known (Can be multi-select / checkboxes)
    langs = form_data.getlist('known_languages') if hasattr(form_data, 'getlist') else form_data.get('known_languages', [])
    if isinstance(langs, str):
        langs = [l.strip() for l in langs.split(',') if l.strip()]
    cleaned['known_languages'] = langs

    # 7. Existing Technical Skills
    skills = form_data.getlist('known_skills') if hasattr(form_data, 'getlist') else form_data.get('known_skills', [])
    if isinstance(skills, str):
        skills = [s.strip() for s in skills.split(',') if s.strip()]
    cleaned['known_skills'] = skills

    # 8. Expected Salary Package
    package = form_data.get('target_package', '').strip()
    if package not in Config.PACKAGE_TIERS:
        errors['target_package'] = f"Please select a target package from: {', '.join(Config.PACKAGE_TIERS)}."
    else:
        cleaned['target_package'] = package

    if errors:
        return False, errors
    return True, cleaned
