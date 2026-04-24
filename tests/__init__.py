"""
Test Suite Runner
"""
import unittest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# Import test modules
from tests.test_models import TestMenuItem, TestReservation, TestTestimonial, TestGalleryImage
from tests.test_repository import TestMenuRepository, TestTestimonialRepository, TestGalleryRepository
from tests.test_config import TestConfig

def run_tests():
    """Run all tests and return results"""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestMenuItem))
    suite.addTests(loader.loadTestsFromTestCase(TestReservation))
    suite.addTests(loader.loadTestsFromTestCase(TestTestimonial))
    suite.addTests(loader.loadTestsFromTestCase(TestGalleryImage))
    suite.addTests(loader.loadTestsFromTestCase(TestMenuRepository))
    suite.addTests(loader.loadTestsFromTestCase(TestTestimonialRepository))
    suite.addTests(loader.loadTestsFromTestCase(TestGalleryRepository))
    suite.addTests(loader.loadTestsFromTestCase(TestConfig))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)
