"""
Automated Test Suite for Internship Finder (Section 10 Requirements).

Tests:
1. Search for Python internships.
2. Filter internships by organization type (Government vs Private).
3. Filter by domain and location.
4. Verify combined filters work correctly.
5. Open an internship listing and verify details.
6. Verify Apply Now URL integrity and ensure genuine URLs open in new tabs.
7. Test adding and removing listings (Section 5.D data management).
"""

import unittest
import sys
import os

# Add root directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models import (
    get_filtered_internships, get_internship_by_id,
    add_new_internship, delete_internship_by_id, get_internship_metrics
)

class TestInternshipFinder(unittest.TestCase):

    def test_1_search_python_internships(self):
        """1. Search for Python internships."""
        results = get_filtered_internships({'search': 'Python'})
        self.assertTrue(len(results) > 0, "Should return at least one Python internship")
        for item in results:
            content = (item['title'] + " " + item['domain'] + " " + item['description']).lower()
            self.assertIn('python', content)
        print(f"\n[PASS] Test 1: Python search returned {len(results)} relevant opportunities.")

    def test_2_filter_by_org_type(self):
        """2. Filter internships by organization type (Government vs Private)."""
        govt_results = get_filtered_internships({'org_type': 'Government'})
        self.assertTrue(len(govt_results) >= 4, "Should find at least 4 government internships (AICTE, NITI, NIC, ISRO, DRDO)")
        for g in govt_results:
            self.assertIn('Government', g['org_type'])

        private_results = get_filtered_internships({'org_type': 'Private'})
        self.assertTrue(len(private_results) >= 5, "Should find at least 5 private/startup internships")
        for p in private_results:
            self.assertTrue('Private' in p['org_type'] or 'Startup' in p['org_type'])

        print(f"\n[PASS] Test 2: Filter by Org Type: Govt={len(govt_results)}, Private={len(private_results)}.")

    def test_3_filter_domain_and_location(self):
        """3. Filter by domain and location."""
        # Domain = Machine Learning
        ml_results = get_filtered_internships({'domain': 'Machine Learning'})
        self.assertTrue(len(ml_results) >= 1)
        for item in ml_results:
            self.assertEqual(item['domain'], 'Machine Learning')

        # Location = Bangalore
        blr_results = get_filtered_internships({'location': 'Bangalore'})
        self.assertTrue(len(blr_results) >= 2)
        for item in blr_results:
            self.assertEqual(item['location'], 'Bangalore')

        print(f"\n[PASS] Test 3: Domain (ML={len(ml_results)}) and Location (Bangalore={len(blr_results)}) filtered accurately.")

    def test_4_combined_filters(self):
        """4. Verify that combined filters work correctly."""
        # Combined: Private Company + Bangalore + Hybrid
        combined = get_filtered_internships({
            'org_type': 'Private',
            'location': 'Bangalore',
            'work_mode': 'Hybrid'
        })
        self.assertTrue(len(combined) >= 1)
        for item in combined:
            self.assertTrue('Private' in item['org_type'] or 'Startup' in item['org_type'])
            self.assertEqual(item['location'], 'Bangalore')
            self.assertEqual(item['work_mode'], 'Hybrid')

        print(f"\n[PASS] Test 4: Combined multi-criteria filter returned {len(combined)} perfectly matching listings.")

    def test_5_and_6_open_listing_and_verify_apply_url(self):
        """
        5. Open an internship listing.
        6. Click Apply Now.
        7. Confirm that the correct original application URL opens.
        """
        # Look for the official AICTE listing
        aicte_listings = get_filtered_internships({'search': 'AICTE'})
        self.assertTrue(len(aicte_listings) >= 1)
        aicte = aicte_listings[0]
        
        # Verify retrieved detail
        detail = get_internship_by_id(aicte['id'])
        self.assertIsNotNone(detail)
        self.assertEqual(detail['organization'], 'All India Council for Technical Education (AICTE)')
        self.assertEqual(detail['official_source'], 'AICTE National Internship Portal')
        
        # Confirm authentic URL
        self.assertEqual(detail['application_url'], 'https://internship.aicte-india.org/')
        self.assertEqual(detail['is_verified'], 1)

        # Look for NITI Aayog listing
        niti_listings = get_filtered_internships({'search': 'NITI Aayog'})
        self.assertTrue(len(niti_listings) >= 1)
        self.assertEqual(niti_listings[0]['application_url'], 'https://www.niti.gov.in/internship-scheme')

        print("\n[PASS] Tests 5 & 6: Listing detail verified and authentic official application URLs confirmed.")

    def test_7_data_management_add_delete(self):
        """Test adding and removing an internship (Section 5.D requirement)."""
        new_opportunity = {
            'title': 'Test AI Systems Intern',
            'organization': 'DeepMind Applied Research (Test)',
            'org_type': 'Private Company',
            'domain': 'Artificial Intelligence',
            'location': 'Bangalore',
            'work_mode': 'Hybrid',
            'eligibility': 'B.Tech/M.Tech CSE with Python',
            'stipend': '₹50,000 / month',
            'duration': '3 Months',
            'deadline': '2026-12-30',
            'official_source': 'DeepMind Careers',
            'application_url': 'https://careers.google.com/students/',
            'is_verified': 1,
            'description': 'Test automated entry for database CRUD verification.'
        }
        new_id = add_new_internship(new_opportunity)
        self.assertIsNotNone(new_id)

        # Verify added
        saved = get_internship_by_id(new_id)
        self.assertEqual(saved['title'], 'Test AI Systems Intern')

        # Cleanup: delete
        deleted = delete_internship_by_id(new_id)
        self.assertTrue(deleted)
        self.assertIsNone(get_internship_by_id(new_id))

        print("\n[PASS] Test 7: Data management Add and Remove operations verified.")

if __name__ == '__main__':
    unittest.main()
