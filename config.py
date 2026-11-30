import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'youth-skill-dev-intern-finder-key-2026')
    DATABASE_PATH = os.path.join(BASE_DIR, 'database', 'platform.db')
    DEBUG = True
    
    # Packages supported in Module 1
    PACKAGE_TIERS = ['4 LPA', '6 LPA', '8 LPA', '10 LPA', '15 LPA']
    
    # Academic Branches supported
    BRANCHES = [
        'Artificial Intelligence & Machine Learning (AIML)',
        'Computer Science & Engineering (CSE)',
        'Information Technology (IT)',
        'Data Science & Engineering (DS)',
        'Electronics & Communication Engineering (ECE)',
        'Electrical & Electronics Engineering (EEE)',
        'Mechanical Engineering (ME)',
        'Civil Engineering (CE)'
    ]
    
    # Knowledge levels
    KNOWLEDGE_LEVELS = ['Beginner', 'Intermediate', 'Advanced']
