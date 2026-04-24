# 🌙 Marrakech Nights - Moroccan Restaurant Landing Page

A stunning, dynamic, and fully responsive Moroccan restaurant landing page built with **Python Flask**, **Jinja2 templating**, and modern **CSS3/JavaScript** animations. Features WhatsApp integration for reservations without requiring a database.

## ✨ Features

- 🎨 **Beautiful Moroccan Design** - Authentic aesthetic with zellige patterns and warm colors
- 📱 **Fully Responsive** - Works perfectly on desktop, tablet, and mobile
- ⚡ **Dynamic Animations** - Scroll-triggered animations, parallax effects, and interactive UI
- 📋 **Clean Architecture** - Domain-driven design with repository pattern
- 💬 **WhatsApp Reservations** - Direct booking through WhatsApp API
- 🍽️ **Interactive Menu** - Filterable menu with spice level indicators
- 🖼️ **Gallery with Lightbox** - Masonry layout with fullscreen viewer
- ⭐ **Testimonials Slider** - Auto-rotating customer reviews
- 📊 **Animated Statistics** - Counter animations on scroll
- 🚀 **Production Ready** - Docker deployment with Nginx

## 🏗️ Architecture

```
moroccan_restaurant/
├── src/
│   ├── core/                    # Domain layer (Clean Architecture)
│   │   ├── config.py           # App configuration
│   │   ├── models.py           # Domain entities
│   │   └── repository.py       # Data access (in-memory)
│   ├── templates/
│   │   ├── layouts/
│   │   │   └── base.html       # Base layout
│   │   ├── components/         # Reusable components
│   │   │   ├── navigation.html
│   │   │   ├── hero.html
│   │   │   ├── menu_showcase.html
│   │   │   ├── testimonials.html
│   │   │   ├── gallery_preview.html
│   │   │   ├── reservation_cta.html
│   │   │   ├── stats.html
│   │   │   ├── about_section.html
│   │   │   ├── footer.html
│   │   │   └── whatsapp_button.html
│   │   └── pages/              # Page templates
│   │       ├── index.html
│   │       ├── menu.html
│   │       ├── reservation.html
│   │       ├── about.html
│   │       ├── gallery.html
│   │       └── contact.html
│   ├── static/
│   │   ├── css/                # Stylesheets
│   │   │   ├── main.css
│   │   │   ├── animations.css
│   │   │   ├── components.css
│   │   │   ├── menu.css
│   │   │   ├── reservation.css
│   │   │   ├── about.css
│   │   │   ├── gallery.css
│   │   │   └── contact.css
│   │   └── js/                 # JavaScript
│   │       ├── main.js
│   │       ├── animations.js
│   │       ├── components.js
│   │       ├── menu.js
│   │       └── gallery.js
│   ├── app.py                  # Flask application
│   └── utils/
├── tests/                      # Unit tests
│   ├── test_models.py
│   ├── test_repository.py
│   ├── test_config.py
│   └── __init__.py
├── deployment/                 # Deployment configs
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── nginx.conf
├── requirements.txt
├── .env.example
└── README.md
```

## 🚀 Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd moroccan_restaurant
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python src/app.py
   ```

5. **Open in browser**
   ```
   http://localhost:5000
   ```

### Docker Deployment

1. **Build and run with Docker Compose**
   ```bash
   cd deployment
   docker-compose up --build
   ```

2. **Access the application**
   ```
   http://localhost
   ```

## 🧪 Running Tests

```bash
python -m unittest discover tests/
```

Or run the test suite:
```bash
python tests/__init__.py
```

## 📱 WhatsApp Reservation Setup

1. Update the WhatsApp number in `src/core/config.py`:
   ```python
   whatsapp_number: str = "212YOURNUMBER"  # Format: country code + number
   ```

2. The reservation form will redirect users to WhatsApp with pre-filled booking details.

## 🎨 Customization

### Colors
Edit CSS variables in `src/static/css/main.css`:
```css
:root {
    --color-primary: #C19A6B;      /* Moroccan gold */
    --color-secondary: #2C1810;     /* Dark brown */
    --color-accent: #D2691E;        /* Terracotta */
}
```

### Menu Items
Edit `src/core/repository.py` to update menu items, prices, and descriptions.

### Content
Update restaurant details in `src/core/config.py`:
- Restaurant name
- Address
- Phone
- Social media links
- Opening hours

## 📦 Production Checklist

- [ ] Update `SECRET_KEY` in environment variables
- [ ] Update WhatsApp number
- [ ] Configure real restaurant images
- [ ] Set up SSL certificates
- [ ] Configure domain name in nginx.conf
- [ ] Enable Google Maps API (optional)
- [ ] Test all reservation flows
- [ ] Run full test suite

## 🛠️ Tech Stack

- **Backend**: Python 3.11, Flask, Jinja2
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Architecture**: Clean Architecture / Domain-Driven Design
- **Deployment**: Docker, Nginx, Gunicorn
- **No Database**: In-memory repositories (easily extensible)

## 📄 License

MIT License - feel free to use for your portfolio or client projects.

## 🙏 Credits

- Fonts: Google Fonts (Cormorant Garamond, Montserrat)
- Icons: Font Awesome
- Design Inspiration: Moroccan Zellige patterns and Riad architecture

---

**Crafted with ❤️ in Morocco**
