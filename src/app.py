"""
Flask Application - Main Entry Point
Implements Clean Architecture with Service Layer
"""
from flask import Flask, render_template, request, jsonify, redirect
from core.config import config
from core.models import Reservation, MenuCategory
from core.repository import MenuRepository, TestimonialRepository, GalleryRepository
import urllib.parse
import os

def create_app():
    """Application Factory Pattern"""
    app = Flask(__name__,
                template_folder='templates',
                static_folder='static')

    app.secret_key = os.environ.get('SECRET_KEY', 'marrakech-nights-dev-key')

    # Initialize repositories
    menu_repo = MenuRepository()
    testimonial_repo = TestimonialRepository()
    gallery_repo = GalleryRepository()

    # ============ CONTEXT PROCESSORS ============
    @app.context_processor
    def inject_globals():
        return {
            'restaurant_name': config.restaurant_name,
            'tagline': config.tagline,
            'phone': config.phone,
            'address': config.address,
            'email': config.email,
            'whatsapp_link': config.whatsapp_link,
            'social_media': config.social_media,
            'opening_hours': config.opening_hours,
            'current_year': 2026
        }

    # ============ ROUTES ============
    @app.route('/')
    def index():
        """Homepage with all sections"""
        featured_items = menu_repo.get_featured()
        testimonials = testimonial_repo.get_all()
        gallery_images = gallery_repo.get_all()

        return render_template('pages/index.html',
                             featured_items=featured_items,
                             testimonials=testimonials,
                             gallery_images=gallery_images,
                             categories=[c for c in MenuCategory])

    @app.route('/menu')
    def menu():
        """Full menu page"""
        category_filter = request.args.get('category', None)

        if category_filter:
            try:
                cat = MenuCategory[category_filter.upper()]
                items = menu_repo.get_by_category(cat)
            except KeyError:
                items = menu_repo.get_all()
        else:
            items = menu_repo.get_all()

        # Group by category
        menu_by_category = {}
        for item in items:
            if item.category.value not in menu_by_category:
                menu_by_category[item.category.value] = []
            menu_by_category[item.category.value].append(item)

        return render_template('pages/menu.html',
                             menu_by_category=menu_by_category,
                             categories=[c for c in MenuCategory])

    @app.route('/reservation', methods=['GET', 'POST'])
    def reservation():
        """Reservation page with WhatsApp integration"""
        if request.method == 'POST':
            # Create reservation from form data
            reservation = Reservation(
                name=request.form.get('name'),
                phone=request.form.get('phone'),
                date=request.form.get('date'),
                time=request.form.get('time'),
                guests=int(request.form.get('guests', 2)),
                special_requests=request.form.get('special_requests')
            )

            # Generate WhatsApp link with pre-filled message
            message = reservation.to_whatsapp_message()
            encoded_message = urllib.parse.quote(message)
            whatsapp_url = f"{config.whatsapp_link}?text={encoded_message}"

            return redirect(whatsapp_url)

        return render_template('pages/reservation.html')

    @app.route('/about')
    def about():
        """About page"""
        return render_template('pages/about.html')

    @app.route('/gallery')
    def gallery():
        """Gallery page"""
        images = gallery_repo.get_all()
        return render_template('pages/gallery.html', images=images)

    @app.route('/contact')
    def contact():
        """Contact page"""
        return render_template('pages/contact.html')

    # ============ API ENDPOINTS ============
    @app.route('/api/menu')
    def api_menu():
        """API endpoint for menu items"""
        items = menu_repo.get_all()
        return jsonify([{
            'id': item.id,
            'name': item.name,
            'description': item.description,
            'price': item.price,
            'category': item.category.value,
            'spice_level': item.spice_level.value,
            'is_vegetarian': item.is_vegetarian,
            'is_featured': item.is_featured
        } for item in items])

    @app.route('/api/testimonials')
    def api_testimonials():
        """API endpoint for testimonials"""
        testimonials = testimonial_repo.get_all()
        return jsonify([{
            'id': t.id,
            'name': t.name,
            'rating': t.rating,
            'comment': t.comment,
            'date': t.date
        } for t in testimonials])

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
