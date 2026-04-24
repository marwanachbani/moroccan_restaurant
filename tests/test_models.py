"""
Unit Tests for Domain Models
"""
import unittest
from src.core.models import MenuItem, MenuCategory, SpiceLevel, Reservation, Testimonial, GalleryImage

class TestMenuItem(unittest.TestCase):
    def test_menu_item_creation(self):
        item = MenuItem(
            id="1",
            name="Test Dish",
            description="A test dish",
            price=100,
            category=MenuCategory.MAIN_COURSES,
            spice_level=SpiceLevel.MILD,
            image_url="/test.jpg"
        )

        self.assertEqual(item.id, "1")
        self.assertEqual(item.name, "Test Dish")
        self.assertEqual(item.price, 100)
        self.assertEqual(item.category, MenuCategory.MAIN_COURSES)
        self.assertFalse(item.is_vegetarian)
        self.assertFalse(item.is_featured)
        self.assertEqual(item.allergens, [])

    def test_menu_item_with_allergens(self):
        item = MenuItem(
            id="2",
            name="Test Dish 2",
            description="Another test",
            price=150,
            category=MenuCategory.TAGINES,
            spice_level=SpiceLevel.SPICY,
            image_url="/test2.jpg",
            allergens=["nuts", "gluten"]
        )

        self.assertEqual(item.allergens, ["nuts", "gluten"])

class TestReservation(unittest.TestCase):
    def test_reservation_creation(self):
        reservation = Reservation(
            name="John Doe",
            phone="+212600000000",
            date="2026-05-01",
            time="20:00",
            guests=4
        )

        self.assertEqual(reservation.name, "John Doe")
        self.assertEqual(reservation.guests, 4)

    def test_whatsapp_message_generation(self):
        reservation = Reservation(
            name="John Doe",
            phone="+212600000000",
            date="2026-05-01",
            time="20:00",
            guests=4,
            special_requests="Window seat"
        )

        message = reservation.to_whatsapp_message()
        self.assertIn("John Doe", message)
        self.assertIn("Window seat", message)
        self.assertIn("4", message)

class TestTestimonial(unittest.TestCase):
    def test_testimonial_creation(self):
        testimonial = Testimonial(
            id="1",
            name="Jane Smith",
            rating=5,
            comment="Great food!",
            date="2026-04-01",
            avatar_url="/avatar.jpg"
        )

        self.assertEqual(testimonial.rating, 5)
        self.assertEqual(testimonial.name, "Jane Smith")

class TestGalleryImage(unittest.TestCase):
    def test_gallery_image_creation(self):
        image = GalleryImage(
            id="1",
            url="/gallery1.jpg",
            caption="Test Image",
            category="interior"
        )

        self.assertEqual(image.category, "interior")
        self.assertEqual(image.caption, "Test Image")

if __name__ == '__main__':
    unittest.main()
