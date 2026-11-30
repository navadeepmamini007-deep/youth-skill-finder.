"""
Automated Test Suite for Recommendation Engine (Section 9 Requirements).

Tests:
- Test 1: AIML student, CGPA 7.5, basic Java knowledge, Python basics, expected package 8 LPA.
- Test 2: Adapts when existing skills change (avoids repeating known skills).
- Test 3: Adapts when expected package changes (4 LPA vs 8 LPA vs 15 LPA).
- Test 4: Adapts when academic branch changes (AIML vs ECE vs CSE).
"""

import unittest
import sys
import os

# Add root directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from modules.recommendations import generate_learning_path

class TestRecommendationEngine(unittest.TestCase):

    def test_1_aiml_student_8_lpa(self):
        """
        Test 1: AIML student, CGPA 7.5, basic Java knowledge, Python basics, 8 LPA target.
        Must generate an appropriate learning path:
        - Recommends Java OOP / Foundation
        - Recommends Intermediate/Advanced DSA (Trees/Graphs/DP)
        - Recommends SQL / Database Management
        - Recommends Machine Learning algorithms & Scikit-Learn (AIML branch specialization)
        - Recommends Capstone Project & Mock Interviews
        """
        student_profile = {
            'name': 'Aarav Patel',
            'branch': 'Artificial Intelligence & Machine Learning (AIML)',
            'semester': 3,
            'cgpa': 7.5,
            'programming_level': 'Beginner',
            'known_languages': ['Java', 'Python'],
            'known_skills': [],
            'target_package': '8 LPA'
        }

        result = generate_learning_path(student_profile)
        self.assertEqual(result['package_tier'], '8 LPA')
        recs = result['recommendations']
        self.assertTrue(len(recs) >= 4, "Should recommend at least 4-5 focused courses")

        skill_names = [r['skill_name'].lower() for r in recs]
        resource_keys = [r['resource_key'] for r in recs]

        # Verify Java OOP is reinforced due to beginner level
        self.assertIn('java_core', resource_keys)
        # Verify DSA is recommended
        self.assertTrue(any('dsa' in k for k in resource_keys))
        # Verify SQL/DBMS is recommended
        self.assertIn('sql_dbms', resource_keys)
        # Verify AIML branch specific ML recommendation is present
        self.assertIn('machine_learning_core', resource_keys)
        # Verify genuine YouTube links exist and are valid URLs
        for r in recs:
            self.assertTrue(r['youtube_url'].startswith('https://www.youtube.com/'))
            self.assertTrue(len(r['why_relevant']) > 10)
            self.assertTrue(r['priority'] > 0)

        print("\n[PASS] Test 1: AIML 8 LPA Learning Path successfully generated with 5 core steps.")

    def test_2_skill_deduplication(self):
        """
        Test 2: Change student's existing skills.
        Verify that recommendations adapt and avoid unnecessarily repeating known skills.
        """
        # Baseline student without SQL or DSA
        profile_without_skills = {
            'name': 'Priya Nair',
            'branch': 'Computer Science & Engineering (CSE)',
            'semester': 4,
            'cgpa': 7.8,
            'programming_level': 'Intermediate',
            'known_languages': ['Python'],
            'known_skills': [],
            'target_package': '8 LPA'
        }
        res_without = generate_learning_path(profile_without_skills)
        keys_without = [r['resource_key'] for r in res_without['recommendations']]
        self.assertIn('sql_dbms', keys_without)

        # Now mark SQL as known
        profile_with_sql = {
            'name': 'Priya Nair',
            'branch': 'Computer Science & Engineering (CSE)',
            'semester': 4,
            'cgpa': 7.8,
            'programming_level': 'Intermediate',
            'known_languages': ['Python'],
            'known_skills': ['SQL / Relational Databases', 'Basic Data Structures (Arrays/Strings)'],
            'target_package': '8 LPA'
        }
        res_with = generate_learning_path(profile_with_sql)
        keys_with = [r['resource_key'] for r in res_with['recommendations']]

        # sql_dbms should be avoided/skipped
        self.assertNotIn('sql_dbms', keys_with)
        # basic DSA should NOT be recommended since student already has basic DSA
        self.assertNotIn('dsa_basic', keys_with)
        # should recommend advanced DSA instead
        self.assertIn('dsa_advanced', keys_with)

        print("\n[PASS] Test 2: Deduplication correctly avoided repeating SQL and basic DSA.")

    def test_3_package_adaptation(self):
        """
        Test 3: Change expected package.
        Verify learning priorities respond appropriately to the new target:
        - 4 LPA: focuses on basic DSA, foundational aptitude, core language.
        - 15 LPA: focuses on High-Level System Design (HLD), LLD, Cloud/DevOps, advanced DSA.
        """
        base_profile = {
            'name': 'Rohan Gupta',
            'branch': 'Information Technology (IT)',
            'semester': 5,
            'cgpa': 8.0,
            'programming_level': 'Intermediate',
            'known_languages': ['Java'],
            'known_skills': [],
            'target_package': '4 LPA'
        }
        res_4lpa = generate_learning_path(base_profile)
        keys_4lpa = [r['resource_key'] for r in res_4lpa['recommendations']]
        self.assertIn('dsa_basic', keys_4lpa)
        self.assertIn('aptitude_reasoning', keys_4lpa)
        self.assertNotIn('high_level_design', keys_4lpa)

        # Switch to 15 LPA
        base_profile['target_package'] = '15 LPA'
        res_15lpa = generate_learning_path(base_profile)
        keys_15lpa = [r['resource_key'] for r in res_15lpa['recommendations']]
        self.assertIn('high_level_design', keys_15lpa)
        self.assertIn('low_level_design', keys_15lpa)
        self.assertIn('docker_cloud_devops', keys_15lpa)
        self.assertIn('dsa_advanced', keys_15lpa)

        print("\n[PASS] Test 3: System Design and advanced scaling correctly calibrated to 15 LPA vs 4 LPA.")

    def test_4_branch_adaptation(self):
        """
        Test 4: Enter a different academic branch.
        Verify recommendations consider the branch:
        - ECE student receives Embedded Systems & IoT.
        - AIML student receives Math for ML / Machine Learning Core.
        """
        ece_profile = {
            'name': 'Karthik Rao',
            'branch': 'Electronics & Communication Engineering (ECE)',
            'semester': 4,
            'cgpa': 7.6,
            'programming_level': 'Beginner',
            'known_languages': ['C'],
            'known_skills': [],
            'target_package': '6 LPA'
        }
        res_ece = generate_learning_path(ece_profile)
        keys_ece = [r['resource_key'] for r in res_ece['recommendations']]
        self.assertIn('ece_embedded_iot', keys_ece)

        aiml_profile = {
            'name': 'Sneha Sen',
            'branch': 'Artificial Intelligence & Machine Learning (AIML)',
            'semester': 4,
            'cgpa': 8.5,
            'programming_level': 'Intermediate',
            'known_languages': ['Python'],
            'known_skills': [],
            'target_package': '10 LPA'
        }
        res_aiml = generate_learning_path(aiml_profile)
        keys_aiml = [r['resource_key'] for r in res_aiml['recommendations']]
        self.assertIn('machine_learning_core', keys_aiml)
        self.assertIn('deep_learning_mlops', keys_aiml)

        print("\n[PASS] Test 4: Branch adaptation successfully integrated ECE Embedded & AIML MLOps.")

if __name__ == '__main__':
    unittest.main()
