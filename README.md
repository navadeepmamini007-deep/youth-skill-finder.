# Youth Skill Development and Internship Finder

> **Tagline:** Learn the Right Skills. Discover the Right Opportunities. Build Your Future.

A centralized, responsive full-stack career platform designed to help students identify the skills and courses they should learn according to their academic profile and target compensation bracket, while providing a verified directory of private-company and government internship opportunities.

---

## 1. Project Overview & Two Core Modules

The platform is purpose-built to answer two fundamental student questions through **exactly two core modules**:

```
                         YOUTH SKILL DEVELOPMENT PLATFORM
                                        │
           ┌────────────────────────────┴────────────────────────────┐
           ▼                                                         ▼
     MODULE 1: SKILL FINDER                                    MODULE 2: INTERNSHIP FINDER
   "What should I learn to prepare                           "Where can I find and apply
       for my target package?"                                     for internships?"
           │                                                         │
   ┌───────┴───────────────────────┐                         ┌───────┴───────────────────────┐
   │ • Academic branch & CGPA      │                         │ • Private Companies & Startups│
   │ • Target package (4-15 LPA)   │                         │ • Govt Portals (AICTE, NITI)  │
   │ • Rule-driven deduplication   │                         │ • Multi-faceted filters       │
   │ • Verified YouTube & SWAYAM   │                         │ • Direct official application │
   └───────────────────────────────┘                         └───────────────────────────────┘
```

1. **MODULE 1 — PACKAGE-BASED SKILL AND COURSE FINDER**
   - Evaluates academic branch, current semester, CGPA, programming level, known languages, and acquired skills against target compensation tiers (**4 LPA, 6 LPA, 8 LPA, 10 LPA, 15 LPA**).
   - Generates an adaptive, non-redundant learning path with genuine educational links from **YouTube, NPTEL, and SWAYAM**.
   - Includes transparent reasoning for every topic and clear guidance notes.

2. **MODULE 2 — INTERNSHIP FINDER**
   - Centralized directory categorizing opportunities into **Private Company Internships** (Tech MNCs, Startups) and **Government Internships** (AICTE National Internship Portal, NITI Aayog, NIC, ISRO, DRDO).
   - Real-time search and multi-faceted filtering by keyword, domain, location, work mode, and verification status.
   - Prominent **"Apply Now"** buttons that route students directly to the original organization's application portal in a new browser tab.
   - Transparent distinction between official verified programs and demonstration sample records.

> **Important Platform Disclaimer:** Expected salary packages are learning-guidance inputs, not guaranteed salary outcomes. Recommendations serve as structured technical roadmaps for placement readiness.

---

## 2. Technology Stack

- **Frontend:** HTML5, CSS3, JavaScript (ES6+), Bootstrap 5.3, Bootstrap Icons
- **Backend:** Python 3.13, Flask 3.1
- **Database:** SQLite 3 (relational schema with indexes)
- **Recommendation Engine:** Rule-driven Python algorithm with domain and compensation calibration
- **Design:** Modern SaaS UI with navy blue (`#0B2545`), light blue (`#EEF4F8`), and white palette

---

## 3. Project Structure

```text
youth-skill-finder/
│
├── app.py                     # Flask application entry point and routing
├── config.py                  # Application settings and database path
├── models.py                  # Database repositories and queries
├── requirements.txt           # Python dependencies
├── README.md                  # Comprehensive platform documentation
│
├── modules/
│   ├── __init__.py
│   ├── profile.py             # Form processing & strict academic input validation
│   ├── recommendations.py     # Python rule-driven recommendation engine
│   └── internships.py         # Directory management, search, and validation
│
├── database/
│   ├── __init__.py
│   ├── schema.sql             # Relational SQLite database schema
│   ├── seed_data.py           # Curated verified resources & authentic internships
│   └── init_db.py             # Database creation & seeding script
│
├── static/
│   ├── css/
│   │   └── style.css          # Navy blue & light blue professional SaaS styles
│   └── js/
│       └── app.js             # Real-time search, filters, modals, and print handlers
│
├── templates/
│   ├── base.html              # Base layout with navbar, alerts, and footer
│   ├── index.html             # Page 1: Landing Page with 2 module spotlights
│   ├── dashboard.html         # Page 2: Student Dashboard & quick stats
│   ├── profile.html           # Page 3: Academic Profile & Target Form
│   ├── recommendations.html   # Page 4: Personalized Learning Path Results
│   └── internships.html       # Page 5: Internship Directory & Search Filters
│
├── test_recommendations.py    # Automated test suite for Section 9 scenarios
├── test_internships.py        # Automated test suite for Section 10 requirements
└── test_routes.py             # End-to-end integration & API test suite
```

---

## 4. Installation & Setup Instructions

### Prerequisites
- Python 3.9+ (Python 3.13 supported)
- `pip` (Python package manager)

### Step 1: Clone or Navigate to Project
```bash
cd C:\Users\navad\Downloads\youth-skill-finder
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Initialize the SQLite Database
Run the database initialization script to create tables and seed verified educational and internship records:
```bash
python database/init_db.py
```
*Output:*
```text
[OK] Database schema initialized at: .../database/platform.db
[OK] Seeded 20 verified learning resources.
[OK] Seeded 17 internship listings (verified & sample records).
[OK] Database initialization successfully completed.
```

---

## 5. Running the Application

Start the local Flask development server:
```bash
python app.py
```
Open your web browser and navigate to:
**`http://127.0.0.1:5000`**

### Available Pages
| Page | URL Route | Description |
|---|---|---|
| **Landing Page** | `http://127.0.0.1:5000/` | Hero section, core module cards, "How It Works", benefits |
| **Student Dashboard** | `http://127.0.0.1:5000/dashboard` | Student profile summary, package tracker, module shortcuts |
| **Academic Profile Form** | `http://127.0.0.1:5000/profile` | Input branch, semester, CGPA, languages, skills, and target package |
| **Skill Recommendations** | `http://127.0.0.1:5000/recommendations` | Prioritized learning path, YouTube buttons, duration, reasoning |
| **Internship Finder** | `http://127.0.0.1:5000/internships` | Search, filters (Govt/Private), Apply Now links, Add Listing |

---

## 6. Verification & Automated Test Results

The project includes automated test suites covering all required scenarios from **Section 9** and **Section 10**:

### Test Suite 1: Recommendation Engine (`test_recommendations.py`)
```bash
python test_recommendations.py
```
- **Test 1 (AIML Student 8 LPA):** Correctly generates Java OOP, Intermediate/Advanced DSA, SQL, Scikit-Learn ML, and Capstone.
- **Test 2 (Skill Deduplication):** When a student already knows SQL and basic DSA, the engine avoids repeating them and elevates to Advanced Graph/DP algorithms.
- **Test 3 (Package Adaptation):** Changing target from 4 LPA to 15 LPA dynamically introduces High-Level System Design (HLD: Redis, Sharding, Message Queues) and Low-Level Design (LLD).
- **Test 4 (Branch Specialization):** ECE students receive Embedded Systems/Microcontrollers; AIML students receive Mathematics for ML and Deep Learning MLOps.

### Test Suite 2: Internship Finder (`test_internships.py`)
```bash
python test_internships.py
```
- **Test 1:** Python search query returns verified Python opportunities.
- **Test 2:** Organization type filter separates Government (AICTE, NITI Aayog, NIC, ISRO) from Private Tech MNCs.
- **Test 3 & 4:** Combined filters (Domain + Location + Work Mode) execute precisely.
- **Test 5 & 6:** Details modal retrieval and authentic external URL verification (e.g. `https://internship.aicte-india.org/`).
- **Test 7:** Data management mechanism allows adding and removing opportunities.

### Test Suite 3: Flask Route Integration (`test_routes.py`)
```bash
python test_routes.py
```
- Validates all 5 template views render with HTTP 200.
- Confirms form validation rejects invalid CGPA or semester values.
- Confirms REST APIs (`/api/internships` and `/api/recommendations/generate`) respond with valid JSON.

---

## 7. Learning Resources & Channels Included

All course cards provide **genuine, verified educational URLs** from recognized educators:
- **freeCodeCamp.org:** Python for Beginners, Full Stack Web, SQL Database Course, Docker Tutorial
- **take U forward (Striver):** A2Z DSA Sheet and Video Series
- **Abdul Bari:** Algorithms and Dynamic Programming
- **Krish Naik:** Complete Machine Learning and MLOps
- **Gate Smashers:** Operating Systems, Computer Networks, and DBMS
- **Gaurav Sen:** High-Level System Design (HLD)
- **3Blue1Brown:** Essence of Linear Algebra and Calculus
- **NPTEL & SWAYAM:** Government-certified IIT courses linked alongside video tutorials

---

## 8. License & Attribution

Designed and developed for the Youth Skill Development and Career Acceleration Initiative.
No external paid APIs required.
