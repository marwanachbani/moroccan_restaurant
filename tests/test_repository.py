"""
Unit Tests for Repository Layer
"""
import unittest
from src.core.repository import MenuRepository, TestimonialRepository, GalleryRepository
from src.core.models import MenuCategory, SpiceLevel

class TestMenuRepository(unittest.TestCase):
    def setUp(self):
        self.repo = MenuRepository()

    def test_singleton_pattern(self):
        repo2 = MenuRepository()
        self.assertIs(self.repo, repo2)

    def test_get_all(self):
        items = self.repo.get_all()
        self.assertGreater(len(items), 0)

    def test_get_by_category(self):
        items = self.repo.get_by_category(MenuCategory.TAGINES)
        self.assertTrue(all(item.category == MenuCategory.TAGINES for item in items))

    def test_get_featured(self):
        items = self.repo.get_featured()
        self.assertTrue(all(item.is_featured for item in items))
        self.assertGreater(len(items), 0)

    def test_get_by_id(self):
        item = self.repo.get_by_id("1")
        self.assertIsNotNone(item)
        self.assertEqual(item.id, "1")

    def test_get_by_id_not_found(self):
        item = self.repo.get_by_id("999")
        self.assertIsNone(item)

class TestTestimonialRepository(unittest.TestCase):
    def setUp(self):
        self.repo = TestimonialRepository()

    def test_get_all(self):
        testimonials = self.repo.get_all()
        self.assertGreater(len(testimonials), 0)

class TestGalleryRepository(unittest.TestCase):
    def setUp(self):
        self.repo = GalleryRepository()

    def test_get_all(self):
        images = self.repo.get_all()
        self.assertGreater(len(images), 0)

    def test_get_by_category(self):
        images = self.repo.get_by_category("interior")
        self.assertTrue(all(img.category == "interior" for img in images))

if __name__ == '__main__':
    unittest.main()
