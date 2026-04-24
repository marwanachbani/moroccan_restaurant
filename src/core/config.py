"""
Core configuration for Moroccan Restaurant App
Clean Architecture - Domain Layer
"""
from dataclasses import dataclass
from typing import Optional
from enum import Enum

class Environment(Enum):
    DEVELOPMENT = "development"
    PRODUCTION = "production"

@dataclass(frozen=True)
class AppConfig:
    """Immutable application configuration"""
    restaurant_name: str = "Marrakech Nights"
    tagline: str = "Authentic Moroccan Cuisine"
    phone: str = "+212 5XX-XXXXXX"
    whatsapp_number: str = "212600000000"  # Format: country code + number
    address: str = "123 Medina Street, Casablanca, Morocco"
    email: str = "contact@marrakechnights.ma"
    opening_hours = {
        "monday": "12:00 - 23:00",
        "tuesday": "12:00 - 23:00",
        "wednesday": "12:00 - 23:00",
        "thursday": "12:00 - 23:00",
        "friday": "12:00 - 00:00",
        "saturday": "11:00 - 00:00",
        "sunday": "11:00 - 22:00"
    }
    social_media = {
        "instagram": "https://instagram.com/marrakechnights",
        "facebook": "https://facebook.com/marrakechnights",
        "tripadvisor": "https://tripadvisor.com/marrakechnights"
    }

    @property
    def whatsapp_link(self) -> str:
        return f"https://wa.me/{self.whatsapp_number}"

# Singleton instance
config = AppConfig()
