"""
Internship directory management and validation module.
Supports search, multi-faceted filtering, and adding new opportunities.
"""

from urllib.parse import urlparse

VALID_ORG_TYPES = ['Private Company', 'Startup', 'Government / PSU']
VALID_WORK_MODES = ['Remote', 'Hybrid', 'On-site']

def validate_internship_entry(data):
    """
    Validates user or admin input when adding a new internship.
    Returns: (is_valid, cleaned_data_or_errors)
    """
    errors = {}
    cleaned = {}

    title = data.get('title', '').strip()
    if not title:
        errors['title'] = "Internship title is required."
    else:
        cleaned['title'] = title

    org = data.get('organization', '').strip()
    if not org:
        errors['organization'] = "Organization name is required."
    else:
        cleaned['organization'] = org

    org_type = data.get('org_type', '').strip()
    if org_type not in VALID_ORG_TYPES:
        errors['org_type'] = f"Select a valid organization type: {', '.join(VALID_ORG_TYPES)}."
    else:
        cleaned['org_type'] = org_type

    domain = data.get('domain', '').strip()
    if not domain:
        errors['domain'] = "Domain field is required (e.g. Python, AI, Web Development)."
    else:
        cleaned['domain'] = domain

    location = data.get('location', '').strip()
    if not location:
        errors['location'] = "Location is required (e.g., Bangalore, Delhi, Remote)."
    else:
        cleaned['location'] = location

    work_mode = data.get('work_mode', '').strip()
    if work_mode not in VALID_WORK_MODES:
        errors['work_mode'] = f"Select a valid work mode: {', '.join(VALID_WORK_MODES)}."
    else:
        cleaned['work_mode'] = work_mode

    eligibility = data.get('eligibility', '').strip()
    cleaned['eligibility'] = eligibility or "Open to all Engineering & Tech Students"

    stipend = data.get('stipend', '').strip()
    cleaned['stipend'] = stipend or "Disclosed upon application"

    duration = data.get('duration', '').strip()
    cleaned['duration'] = duration or "3 Months"

    deadline = data.get('deadline', '').strip()
    if not deadline:
        errors['deadline'] = "Application deadline date is required (YYYY-MM-DD)."
    else:
        cleaned['deadline'] = deadline

    official_source = data.get('official_source', '').strip()
    cleaned['official_source'] = official_source or "Official Careers Board"

    app_url = data.get('application_url', '').strip()
    if not app_url:
        errors['application_url'] = "Direct application URL is required."
    else:
        parsed = urlparse(app_url)
        if not parsed.scheme or not parsed.netloc:
            errors['application_url'] = "Please provide a valid URL starting with http:// or https://"
        else:
            cleaned['application_url'] = app_url

    cleaned['is_verified'] = int(data.get('is_verified', 1))
    
    desc = data.get('description', '').strip()
    if not desc:
        errors['description'] = "Role summary or description is required."
    else:
        cleaned['description'] = desc

    if errors:
        return False, errors
    return True, cleaned
