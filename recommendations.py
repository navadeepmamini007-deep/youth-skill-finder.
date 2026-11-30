"""
Rule-Driven Recommendation Engine for Module 1: Skill and Course Finder.

Considers:
1. Academic branch (AIML, CSE, IT, DS, ECE, etc.)
2. Semester (1 to 8)
3. CGPA (0.0 to 10.0)
4. Programming knowledge level (Beginner, Intermediate, Advanced)
5. Known programming languages (Python, Java, C++, JavaScript, etc.)
6. Existing technical skills (DSA, SQL, Web Dev, Machine Learning, etc.)
7. Target salary package (4 LPA, 6 LPA, 8 LPA, 10 LPA, 15 LPA)

Produces transparent, personalized priority-ordered recommendations with verified learning links.
"""

from models import get_resource_by_key, get_all_learning_resources

def normalize_text(text):
    return text.lower().strip() if text else ""

def generate_learning_path(student_profile):
    """
    Main recommendation engine function.
    Returns:
    {
        'student_profile': student_profile,
        'package_tier': package,
        'recommendations': [
            {
                'priority': 1,
                'phase': 'Phase 1: Foundations',
                'skill_name': '...',
                'course_name': '...',
                'resource_key': '...',
                'why_relevant': '...',
                'explanation': '...',
                'youtube_url': '...',
                'duration': '...',
                'provider': '...',
                'alt_resource_name': '...',
                'alt_resource_url': '...'
            }, ...
        ],
        'profile_insights': [
            'Insight 1', 'Insight 2', ...
        ],
        'package_guidance_disclaimer': 'Expected salary packages are learning-guidance inputs, not guaranteed salary outcomes.'
    }
    """
    name = student_profile.get('name', 'Student')
    branch = student_profile.get('branch', 'Computer Science & Engineering (CSE)')
    semester = int(student_profile.get('semester', 3))
    cgpa = float(student_profile.get('cgpa', 7.5))
    knowledge_level = student_profile.get('programming_level', 'Beginner')
    known_langs = [l.strip() for l in student_profile.get('known_languages', [])]
    known_skills = [s.strip() for s in student_profile.get('known_skills', [])]
    target_package = student_profile.get('target_package', '6 LPA')

    known_langs_lower = [l.lower() for l in known_langs]
    known_skills_lower = [s.lower() for s in known_skills]

    # Pre-fetch resources catalog from database (with fallback to default keys)
    all_res = {r['resource_key']: r for r in get_all_learning_resources()}

    recommendations = []
    insights = []

    # -------------------------------------------------------------
    # 1. EVALUATE PROFILE & GENERATE CONTEXTUAL INSIGHTS
    # -------------------------------------------------------------
    if cgpa < 7.0:
        insights.append(
            f"Your current CGPA is {cgpa:.1f}. Since several top-tier campus recruiters have a 7.0 CGPA cutoff, "
            f"your path prioritizes high-impact public GitHub capstone projects and competitive problem solving to excel in off-campus hiring."
        )
    elif cgpa >= 8.5:
        insights.append(
            f"With a strong academic CGPA of {cgpa:.1f}, you satisfy initial eligibility criteria for elite product-based companies. "
            f"Focusing on high-tier problem solving and system architecture will give you maximum advantage."
        )

    if semester >= 6:
        insights.append(
            f"As a {semester}th-semester student in your pre-final/final year, your learning path is optimized for immediate interview readiness, "
            f"placement coding assessments, and technical interview problem patterns."
        )
    elif semester <= 3:
        insights.append(
            f"Being in semester {semester}, you have time to build rock-solid foundational concepts in algorithms and core architecture before entering advanced system design."
        )

    # -------------------------------------------------------------
    # 2. RULE-DRIVEN SKILL SELECTION & DEDUPLICATION LOGIC
    # -------------------------------------------------------------
    candidate_skills = [] # list of dicts: {'key': ..., 'phase': ..., 'priority_weight': ..., 'why': ...}

    # PACKAGE NUMERIC LEVEL:
    # 4 LPA -> tier 1
    # 6 LPA -> tier 2
    # 8 LPA -> tier 3
    # 10 LPA -> tier 4
    # 15 LPA -> tier 5
    tier_map = {'4 LPA': 1, '6 LPA': 2, '8 LPA': 3, '10 LPA': 4, '15 LPA': 5}
    tier = tier_map.get(target_package, 2)

    has_python = any('python' in l for l in known_langs_lower)
    has_java = any('java' in l for l in known_langs_lower)
    has_cpp = any('c++' in l or 'cpp' in l for l in known_langs_lower)
    has_any_lang = has_python or has_java or has_cpp

    has_dsa_known = any('data structures' in s or 'dsa' in s for s in known_skills_lower)
    has_sql_known = any('sql' in s or 'database' in s or 'dbms' in s for s in known_skills_lower)
    has_web_known = any('web' in s or 'frontend' in s or 'backend' in s for s in known_skills_lower)
    has_ml_known = any('machine learning' in s or 'ai' in s or 'data science' in s for s in known_skills_lower)
    has_git_known = any('git' in s for s in known_skills_lower)
    has_system_design_known = any('system design' in s for s in known_skills_lower)

    # RULE 1: Core Programming Language & OOP Mastery
    if not has_any_lang:
        # Student knows no primary language yet
        if 'aiml' in branch.lower() or 'data' in branch.lower():
            candidate_skills.append({
                'key': 'python_core',
                'phase': 'Phase 1: Foundations',
                'weight': 10,
                'why': f"As an {branch} student aiming for {target_package}, mastering Python syntax and Object-Oriented Programming is your essential foundational requirement."
            })
        else:
            candidate_skills.append({
                'key': 'java_core',
                'phase': 'Phase 1: Foundations',
                'weight': 10,
                'why': f"Java is industry-standard for enterprise backends and technical campus recruitment tests across tech companies."
            })
    else:
        # If student already knows a language but is Beginner level, suggest OOP and deeper standard idioms
        if knowledge_level == 'Beginner':
            if has_java:
                candidate_skills.append({
                    'key': 'java_core',
                    'phase': 'Phase 1: Foundations',
                    'weight': 12,
                    'why': f"You marked basic Java knowledge. To target {target_package}, strengthen core Object-Oriented principles (Inheritance, Interfaces, Memory Management, and Collections)."
                })
            elif has_python and ('aiml' in branch.lower() or 'data' in branch.lower()):
                candidate_skills.append({
                    'key': 'python_core',
                    'phase': 'Phase 1: Foundations',
                    'weight': 12,
                    'why': f"Solidify your Python OOP, generator expressions, and packaging fundamentals before advancing to complex models."
                })

    # RULE 2: Data Structures and Algorithms (Calibrated by Package Tier and Knowledge)
    if not has_dsa_known:
        if tier <= 2: # 4 LPA or 6 LPA
            candidate_skills.append({
                'key': 'dsa_basic',
                'phase': 'Phase 1: Foundations',
                'weight': 20,
                'why': f"For a {target_package} profile, mastering arrays, strings, binary search, and basic sorting is the primary barrier to passing technical coding rounds."
            })
            if tier == 2: # 6 LPA
                candidate_skills.append({
                    'key': 'dsa_intermediate',
                    'phase': 'Phase 2: Core Mastery',
                    'weight': 25,
                    'why': "6 LPA technical assessments test Linked Lists, Stacks, Queues, and Binary Tree traversals."
                })
        elif tier == 3: # 8 LPA
            candidate_skills.append({
                'key': 'dsa_intermediate',
                'phase': 'Phase 1: Foundations',
                'weight': 22,
                'why': f"8 LPA engineering roles require swift problem solving with Trees, Heaps, and Sliding Window algorithms."
            })
            candidate_skills.append({
                'key': 'dsa_advanced',
                'phase': 'Phase 2: Core Mastery',
                'weight': 26,
                'why': "Competitive 8 LPA coding rounds test Graph Traversals (BFS/DFS) and basic Dynamic Programming patterns."
            })
        else: # 10 LPA or 15 LPA
            candidate_skills.append({
                'key': 'dsa_advanced',
                'phase': 'Phase 1: Foundations',
                'weight': 25,
                'why': f"Elite {target_package} hiring demands mastery over advanced Graphs, DP on Trees, Disjoint Set Union, and Trie data structures."
            })
    else:
        # Student already marked DSA as known! Avoid basic DSA, push them to Advanced DSA or Competitive problem-solving if high tier
        if tier >= 3:
            candidate_skills.append({
                'key': 'dsa_advanced',
                'phase': 'Phase 1: Advanced Algorithms',
                'weight': 24,
                'why': f"Since you already know core DSA, elevate to advanced Graph Algorithms and Dynamic Programming to crack {target_package} technical rounds."
            })

    # RULE 3: Databases & SQL Management
    if not has_sql_known:
        candidate_skills.append({
            'key': 'sql_dbms',
            'phase': 'Phase 2: Core Mastery',
            'weight': 30,
            'why': f"Relational database design, ACID transactions, and SQL queries are asked in almost every technical interview for {target_package} positions."
        })

    # RULE 4: Branch-Specific Domain Specialization
    branch_lower = branch.lower()
    if 'aiml' in branch_lower:
        # AIML Student Path
        if not has_ml_known:
            if tier >= 3:
                candidate_skills.append({
                    'key': 'aiml_math_foundations',
                    'phase': 'Phase 2: Core Mastery',
                    'weight': 35,
                    'why': f"As an AIML engineer targeting {target_package}, strong intuition in Linear Algebra and Calculus enables you to understand loss functions and optimization."
                })
            candidate_skills.append({
                'key': 'machine_learning_core',
                'phase': 'Phase 2: Core Mastery',
                'weight': 40,
                'why': f"Core Machine Learning algorithms (Regression, Random Forests, XGBoost) and Scikit-Learn form the cornerstone of {target_package} AI roles."
            })
            if tier >= 4: # 10 LPA or 15 LPA
                candidate_skills.append({
                    'key': 'deep_learning_mlops',
                    'phase': 'Phase 3: Applied Projects & Placement Prep',
                    'weight': 50,
                    'why': f"For a top-tier {target_package} AI role, companies evaluate PyTorch/TensorFlow deep learning and end-to-end MLOps container deployment."
                })
        else:
            # Already knows ML basics
            if tier >= 3:
                candidate_skills.append({
                    'key': 'deep_learning_mlops',
                    'phase': 'Phase 2: Advanced AI Systems',
                    'weight': 42,
                    'why': f"Since you already possess ML skills, advance to Neural Architectures, PyTorch, and Dockerized Model Serving to hit your {target_package} target."
                })

    elif 'data science' in branch_lower:
        # Data Science Student Path
        candidate_skills.append({
            'key': 'data_science_analytics',
            'phase': 'Phase 2: Core Mastery',
            'weight': 36,
            'why': f"Essential for Data Science engineering: Exploratory Data Analysis (EDA), feature engineering, and statistical data cleaning."
        })
        if not has_ml_known:
            candidate_skills.append({
                'key': 'machine_learning_core',
                'phase': 'Phase 2: Core Mastery',
                'weight': 40,
                'why': f"Apply predictive modeling and classification pipelines to prepare for {target_package} Data Science interview cases."
            })

    elif 'ece' in branch_lower or 'electronics' in branch_lower:
        # ECE Student Path: Offers software bridging + hardware integration
        candidate_skills.append({
            'key': 'ece_embedded_iot',
            'phase': 'Phase 2: Core Mastery',
            'weight': 38,
            'why': f"For an ECE student, Embedded C, ARM Cortex-M microcontrollers, and IoT sensor interfacing bridge electronics with high-paying software domains."
        })
        if not has_web_known and tier <= 3:
            candidate_skills.append({
                'key': 'web_fullstack',
                'phase': 'Phase 3: Applied Projects & Placement Prep',
                'weight': 45,
                'why': "Building full-stack web interfaces allows you to visualize IoT telemetry data and present complete multi-disciplinary projects to recruiters."
            })

    else:
        # CSE / IT Standard Path
        if not has_web_known and tier <= 3:
            candidate_skills.append({
                'key': 'web_fullstack',
                'phase': 'Phase 2: Core Mastery',
                'weight': 38,
                'why': f"Full-stack development with REST APIs demonstrates end-to-end product engineering capability for {target_package} software engineer roles."
            })
        if tier >= 2:
            candidate_skills.append({
                'key': 'core_cs_os_cn',
                'phase': 'Phase 2: Core Mastery',
                'weight': 42,
                'why': f"Operating Systems (concurrency, threads, memory) and Computer Networks (TCP, HTTP) are core elimination rounds in {target_package} interviews."
            })

    # RULE 5: High-Package Architecture & System Design (Tier 4 & 5: 10 LPA and 15 LPA)
    if tier >= 4:
        candidate_skills.append({
            'key': 'low_level_design',
            'phase': 'Phase 2: Core Mastery',
            'weight': 45,
            'why': f"Top companies offering {target_package} conduct dedicated Low-Level Design (LLD) rounds testing SOLID principles and Object-Oriented Design Patterns."
        })
        candidate_skills.append({
            'key': 'docker_cloud_devops',
            'phase': 'Phase 3: Applied Projects & Placement Prep',
            'weight': 48,
            'why': f"Understanding Docker containers, cloud hosting, and microservice packaging distinguishes high-bracket ({target_package}) engineering candidates."
        })

    if tier == 5: # 15 LPA Elite Package
        candidate_skills.append({
            'key': 'high_level_design',
            'phase': 'Phase 3: Applied Projects & Placement Prep',
            'weight': 52,
            'why': f"A 15 LPA SDE interview requires High-Level System Design (HLD) expertise: Load Balancing, Caching with Redis, Database Sharding, and Distributed Queues."
        })

    # RULE 6: Aptitude vs Capstone based on Package & Semester
    if tier <= 2 or semester >= 6:
        candidate_skills.append({
            'key': 'aptitude_reasoning',
            'phase': 'Phase 3: Applied Projects & Placement Prep',
            'weight': 55,
            'why': f"Preliminary screening tests for campus recruitment and mass drives filter out over 60% of candidates on quantitative aptitude and logical reasoning."
        })

    # Always ensure a Capstone Project & Mock Interview component for real placement conversion
    candidate_skills.append({
        'key': 'capstone_portfolio',
        'phase': 'Phase 3: Applied Projects & Placement Prep',
        'weight': 60,
        'why': f"A deployed, production-ready capstone project on your GitHub with live demo gives interviewers concrete proof of your competence for {target_package}."
    })

    # -------------------------------------------------------------
    # 3. DEDUPLICATION, REORDERING, AND RESOURCE ENRICHMENT
    # -------------------------------------------------------------
    seen_keys = set()
    unique_candidates = []
    for item in candidate_skills:
        k = item['key']
        if k not in seen_keys:
            seen_keys.add(k)
            unique_candidates.append(item)

    # Sort by priority weight
    unique_candidates.sort(key=lambda x: x['weight'])

    # Format the final recommendation list with priorities 1, 2, 3...
    for idx, item in enumerate(unique_candidates, start=1):
        res_info = all_res.get(item['key'])
        if not res_info:
            # Safe fallback if key not yet in database
            res_info = {
                'skill_name': item['key'].replace('_', ' ').title(),
                'course_name': f"Structured Mastery Course in {item['key'].replace('_', ' ').title()}",
                'provider': 'Verified Educational Source',
                'youtube_url': 'https://www.youtube.com',
                'duration': '4 weeks (8 hrs/week)',
                'summary': 'Comprehensive technical curriculum designed for college engineering placements.',
                'alt_resource_name': 'SWAYAM / NPTEL Portal',
                'alt_resource_url': 'https://swayam.gov.in/'
            }

        recommendations.append({
            'priority': idx,
            'phase': item['phase'],
            'resource_key': item['key'],
            'skill_name': res_info['skill_name'],
            'course_name': res_info['course_name'],
            'provider': res_info['provider'],
            'youtube_url': res_info['youtube_url'],
            'duration': res_info['duration'],
            'summary': res_info['summary'],
            'why_relevant': item['why'],
            'alt_resource_name': res_info.get('alt_resource_name'),
            'alt_resource_url': res_info.get('alt_resource_url')
        })

    return {
        'student_profile': student_profile,
        'package_tier': target_package,
        'recommendations': recommendations,
        'profile_insights': insights,
        'package_guidance_disclaimer': 'Important: Expected salary packages are learning-guidance inputs, not guaranteed salary outcomes.'
    }
