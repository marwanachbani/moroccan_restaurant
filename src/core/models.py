"""
Domain Models - Core Business Entities
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List
from enum import Enum

class MenuCategory(Enum):
    APPETIZERS = "Appetizers"
    MAIN_COURSES = "Main Courses"
    DESSERTS = "Desserts"
    BEVERAGES = "Beverages"
    COUSCOUS = "Couscous Specialties"
    TAGINES = "Tagine Specialties"

class SpiceLevel(Enum):
    MILD = "Mild"
    MEDIUM = "Medium"
    SPICY = "Spicy"

@dataclass
class MenuItem:
    id: str
    name: str
    description: str
    price: float
    category: MenuCategory
    spice_level: SpiceLevel
    image_url: str
    is_vegetarian: bool = False
    is_featured: bool = False
    allergens: List[str] = None

    def __post_init__(self):
        if self.allergens is None:
            self.allergens = []

@dataclass
class Reservation:
    name: str
    phone: str
    date: str
    time: str
    guests: int
    special_requests: Optional[str] = None

    def to_whatsapp_message(self) -> str:
        msg = f"🍽️ *Reservation Request*\n\n"
        msg += f"*Name:* {self.name}\n"
        msg += f"*Phone:* {self.phone}\n"
        msg += f"*Date:* {self.date}\n"
        msg += f"*Time:* {self.time}\n"
        msg += f"*Guests:* {self.guests}\n"
        if self.special_requests:
            msg += f"*Special Requests:* {self.special_requests}\n"
        msg += f"\nThank you!"
        return msg

@dataclass
class Testimonial:
    id: str
    name: str
    rating: int
    comment: str
    date: str
    avatar_url: str

@dataclass
class GalleryImage:
    id: str
    url: str
    caption: str
    category: str
