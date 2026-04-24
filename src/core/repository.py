"""
Repository Pattern - Data Access Layer
No Database - In-memory with JSON persistence option
"""
from typing import List, Optional
from core.models import MenuItem, MenuCategory, SpiceLevel, Testimonial, GalleryImage

class MenuRepository:
    """Repository for menu items"""

    _instance = None
    _menu_items: List[MenuItem] = []

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize_data()
        return cls._instance

    def _initialize_data(self):
        """Initialize with mock data"""
        if not self._menu_items:
            self._menu_items = [
                MenuItem("1", "Lamb Tagine with Prunes", 
                        "Slow-cooked lamb with sweet prunes, almonds, and honey glaze",
                        180, MenuCategory.TAGINES, SpiceLevel.MILD,
                        "/static/images/lamb-tagine.jpg", is_featured=True),
                MenuItem("2", "Chicken Pastilla",
                        "Sweet and savory pie with chicken, almonds, and cinnamon",
                        150, MenuCategory.MAIN_COURSES, SpiceLevel.MILD,
                        "/static/images/pastilla.jpg", is_featured=True),
                MenuItem("3", "Vegetable Couscous",
                        "Steamed couscous with seven vegetables and chickpeas",
                        120, MenuCategory.COUSCOUS, SpiceLevel.MILD,
                        "/static/images/veg-couscous.jpg", is_vegetarian=True, is_featured=True),
                MenuItem("4", "Harira Soup",
                        "Traditional Moroccan tomato and lentil soup with herbs",
                        60, MenuCategory.APPETIZERS, SpiceLevel.MEDIUM,
                        "/static/images/harira.jpg"),
                MenuItem("5", "Zaalouk",
                        "Smoky eggplant salad with tomatoes and garlic",
                        55, MenuCategory.APPETIZERS, SpiceLevel.MILD,
                        "/static/images/zaalouk.jpg", is_vegetarian=True),
                MenuItem("6", "Beef Kefta Tagine",
                        "Spiced meatballs in tomato sauce with eggs",
                        160, MenuCategory.TAGINES, SpiceLevel.SPICY,
                        "/static/images/kefta.jpg"),
                MenuItem("7", "Seafood Pastilla",
                        "Crispy pastry filled with spiced seafood",
                        200, MenuCategory.MAIN_COURSES, SpiceLevel.MEDIUM,
                        "/static/images/seafood-pastilla.jpg"),
                MenuItem("8", "Mint Tea",
                        "Traditional Moroccan mint tea with fresh mint leaves",
                        25, MenuCategory.BEVERAGES, SpiceLevel.MILD,
                        "/static/images/mint-tea.jpg"),
                MenuItem("9", "Baklava",
                        "Layered pastry with nuts and honey syrup",
                        70, MenuCategory.DESSERTS, SpiceLevel.MILD,
                        "/static/images/baklava.jpg", is_vegetarian=True),
                MenuItem("10", "Msemen",
                        "Flaky Moroccan pancakes with honey",
                        45, MenuCategory.DESSERTS, SpiceLevel.MILD,
                        "/static/images/msemen.jpg", is_vegetarian=True),
            ]

    def get_all(self) -> List[MenuItem]:
        return self._menu_items

    def get_by_category(self, category: MenuCategory) -> List[MenuItem]:
        return [item for item in self._menu_items if item.category == category]

    def get_featured(self) -> List[MenuItem]:
        return [item for item in self._menu_items if item.is_featured]

    def get_by_id(self, id: str) -> Optional[MenuItem]:
        return next((item for item in self._menu_items if item.id == id), None)

class TestimonialRepository:
    """Repository for testimonials"""

    _testimonials = []

    def __init__(self):
        if not self._testimonials:
            self._testimonials = [
                Testimonial("1", "Sarah Johnson", 5, 
                           "The most authentic Moroccan food I've had outside of Marrakech! The lamb tagine was perfection.",
                           "2026-03-15", "/static/images/avatar1.jpg"),
                Testimonial("2", "Ahmed Benali", 5,
                           "A true taste of home. The atmosphere and service remind me of my grandmother's cooking.",
                           "2026-03-10", "/static/images/avatar2.jpg"),
                Testimonial("3", "Emma Williams", 4,
                           "Beautiful decor and incredible flavors. The mint tea ceremony was a lovely touch!",
                           "2026-02-28", "/static/images/avatar3.jpg"),
                Testimonial("4", "Carlos Rodriguez", 5,
                           "Best pastilla in the city! The sweet and savory combination is addictive.",
                           "2026-02-20", "/static/images/avatar4.jpg"),
            ]

    def get_all(self) -> List[Testimonial]:
        return self._testimonials

class GalleryRepository:
    """Repository for gallery images"""

    _images = []

    def __init__(self):
        if not self._images:
            self._images = [
                GalleryImage("1", "/static/images/gallery1.jpg", "Traditional Dining Room", "interior"),
                GalleryImage("2", "/static/images/gallery2.jpg", "Chef Preparing Tagine", "kitchen"),
                GalleryImage("3", "/static/images/gallery3.jpg", "Moroccan Decor Details", "interior"),
                GalleryImage("4", "/static/images/gallery4.jpg", "Rooftop Terrace", "exterior"),
                GalleryImage("5", "/static/images/gallery5.jpg", "Plating Art", "food"),
                GalleryImage("6", "/static/images/gallery6.jpg", "Live Music Night", "events"),
            ]

    def get_all(self) -> List[GalleryImage]:
        return self._images

    def get_by_category(self, category: str) -> List[GalleryImage]:
        return [img for img in self._images if img.category == category]
