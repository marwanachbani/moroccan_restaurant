"""
Unit Tests for Configuration
"""
import unittest
from src.core.config import config, AppConfig

class TestConfig(unittest.TestCase):
    def test_singleton_config(self):
        self.assertIsInstance(config, AppConfig)

    def test_config_values(self):
        self.assertEqual(config.restaurant_name, "Marrakech Nights")
        self.assertEqual(config.tagline, "Authentic Moroccan Cuisine")
        self.assertIn("whatsapp", config.whatsapp_link)

    def test_opening_hours(self):
        self.assertIn("monday", config.opening_hours)
        self.assertIn("sunday", config.opening_hours)

    def test_social_media(self):
        self.assertIn("instagram", config.social_media)
        self.assertIn("facebook", config.social_media)

if __name__ == '__main__':
    unittest.main()
