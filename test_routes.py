"""
Flask Route Integration & End-to-End Test Suite.
Validates all 5 pages, POST submissions, error handling, and REST APIs.
"""

import unittest
import sys
import os
import json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import app
from database.init_db import init_database

class TestFlaskApp(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        init_database()
        cls.client = app.test_client()

    def test_page_1_landing_page(self):
        """Landing Page: Returns 200, contains tagline and two core modules."""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("Youth Skill Development and Internship Finder", html)
        self.assertIn("Learn the Right Skills. Discover the Right Opportunities. Build Your Future.", html)
        self.assertIn("Package-Based Skill &amp; Course Finder", html)
        self.assertIn("Centralized Internship Directory", html)
        self.assertIn("Expected salary packages are learning-guidance inputs", html)

    def test_page_2_dashboard(self):
        """Dashboard Page: Returns 200, contains student summary and module shortcuts."""
        response = self.client.get('/dashboard')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("Student Dashboard", html)
        self.assertIn("Skill &amp; Course Finder", html)
        self.assertIn("Internship Finder", html)

    def test_page_3_profile_form_get_and_post(self):
        """Profile Form: GET displays form fields; POST validates and redirects."""
        # 1. GET form
        response = self.client.get('/profile')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("Configure Your Academic Profile", html)
        self.assertIn("Generate My Learning Path", html)
        self.assertIn("Expected Salary Package", html)

        # 2. POST valid form (Test 1 profile: AIML, 3rd sem, 7.5 CGPA, Java known, 8 LPA)
        post_data = {
            'name': 'Test Student',
            'branch': 'Artificial Intelligence & Machine Learning (AIML)',
            'semester': '3',
            'cgpa': '7.5',
            'programming_level': 'Beginner',
            'known_languages': ['Java'],
            'known_skills': [],
            'target_package': '8 LPA'
        }
        post_response = self.client.post('/profile', data=post_data, follow_redirects=True)
        self.assertEqual(post_response.status_code, 200)
        post_html = post_response.get_data(as_text=True)
        self.assertIn("Personalized Technical Learning Path", post_html)
        self.assertIn("8 LPA", post_html)

    def test_page_3_profile_validation_errors(self):
        """Profile validation should reject invalid CGPA or empty name with helpful errors."""
        bad_data = {
            'name': '',
            'branch': '',
            'semester': '12', # invalid sem
            'cgpa': '15.0',   # invalid CGPA
            'programming_level': 'InvalidLevel',
            'target_package': '50 LPA'
        }
        response = self.client.post('/profile', data=bad_data, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("Please enter your full name.", html)
        self.assertIn("Semester must be between 1 and 8.", html)
        self.assertIn("CGPA must be between 0.0 and 10.0.", html)

    def test_page_4_recommendations_view(self):
        """Recommendations: Contains YouTube learning button, duration, and disclaimer."""
        response = self.client.get('/recommendations')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("Personalized Technical Learning Path", html)
        self.assertIn("Watch on YouTube", html)
        self.assertIn("Why this is critical for your profile:", html)
        self.assertIn("Expected salary packages are learning-guidance inputs, not guaranteed salary outcomes.", html)

    def test_page_5_internships_directory_and_filters(self):
        """Internships Directory: Returns 200, category tabs, filter parameters, and Apply Now buttons."""
        response = self.client.get('/internships')
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("Centralized Internship Directory", html)
        self.assertIn("Government Programmes", html)
        self.assertIn("Private Companies", html)
        self.assertIn("Apply Now", html)
        self.assertIn("target=\"_blank\"", html)

    def test_rest_apis(self):
        """REST APIs: JSON endpoints for internships and recommendation generation."""
        # Internships API
        api_res = self.client.get('/api/internships?domain=Python')
        self.assertEqual(api_res.status_code, 200)
        data = json.loads(api_res.data)
        self.assertEqual(data['status'], 'success')
        self.assertTrue(data['count'] >= 1)

        # Recommendation Generation API
        payload = {
            'name': 'API Test User',
            'branch': 'Computer Science & Engineering (CSE)',
            'semester': 6,
            'cgpa': 8.5,
            'programming_level': 'Intermediate',
            'known_languages': ['Python', 'Java'],
            'known_skills': ['Basic Data Structures (Arrays/Strings)', 'SQL / Relational Databases'],
            'target_package': '15 LPA'
        }
        rec_res = self.client.post('/api/recommendations/generate',
                                   data=json.dumps(payload),
                                   content_type='application/json')
        self.assertEqual(rec_res.status_code, 200)
        rec_data = json.loads(rec_res.data)
        self.assertEqual(rec_data['status'], 'success')
        recs = rec_data['learning_path']['recommendations']
        keys = [r['resource_key'] for r in recs]
        # High Level Design and Low Level Design expected for 15 LPA
        self.assertIn('high_level_design', keys)
        self.assertIn('low_level_design', keys)

if __name__ == '__main__':
    unittest.main()
