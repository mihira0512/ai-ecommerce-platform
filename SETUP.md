# ShopEase - AI-Powered E-Commerce Platform

A modern Django e-commerce platform with AI-powered features, Tailwind CSS styling, and voice assistant integration.

## Features

- ✨ **AI-Powered Search** - Natural language product search
- 🎤 **Voice Assistant** - VAPI integration for voice queries
- 📷 **Camera Module** - Product scanning with webcam
- 🌓 **Dark Mode** - Full dark mode support with Tailwind CSS
- 📊 **Analytics Dashboard** - Real-time product analytics
- 👤 **User Profiles** - Profile management with theme preferences
- 🎯 **Advanced Filtering** - Filter by price, color, rating, tags
- 3️⃣ **3D Models** - Support for 3D product models (Three.js)

## Requirements

- Python 3.6+
- Django 2.1+
- PostgreSQL or SQLite

## Installation

### 1. Clone and Setup

```bash
cd e:\Ecommerce\AI_Ecommerce
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Database Setup

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser

```bash
python manage.py createsuperuser
```

### 5. Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### 6. Run Development Server

```bash
python manage.py runserver
```

Visit: http://localhost:8000

## Project Structure

```
AI_Ecommerce/
├── django_ecommerce/      # Main project settings
├── shop/                  # Product listing and detail
├── cart/                  # Shopping cart functionality
├── orders/                # Order management
├── accounts/              # User profiles and accounts
├── analytics/             # Dashboard and analytics
├── ai_assistant/          # Voice assistant (VAPI)
├── camera_module/         # Camera scanning
├── theme/                 # Theme management
├── three_d/               # 3D model handling
├── static/                # CSS, JS, images
└── manage.py
```

## Key Apps

### Shop App
- Product listing with Tailwind CSS grid
- Advanced filtering (price, color, rating, tags)
- AI-powered search
- Product detail with 3D viewer
- Voice-enabled product descriptions

### Accounts App
- User profile management
- Theme preferences (light/dark)
- Avatar upload
- Recently viewed products

### Analytics App
- Product views leaderboard
- Dashboard with Chart.js graphs
- Real-time statistics

### AI Assistant
- NLP query interpreter
- VAPI webhook integration
- Natural language filtering

### Camera Module
- Webcam product scanning
- Frame capture and recognition
- Tag-based product matching

## API Endpoints

### Product Filtering
```
GET /shop/api/filter-products/?price_min=100&price_max=5000&tag=shoes
```

### AI Search
```
GET /shop/api/ai-search/?q=red shoes under 2000
```

### Voice Assistant
```
POST /shop/api/assistant/
Content-Type: application/json

{
  "query": "show me blue shirts",
  "max_price": 5000,
  "color": "blue"
}
```

## Configuration

### CORS
Edit `django_ecommerce/settings.py`:
```python
CORS_ALLOW_ALL_ORIGINS = True  # Development only
```

For production:
```python
CORS_ALLOWED_ORIGINS = [
    "https://yourdomain.com",
]
```

### Redis Cache (Optional)
```python
REDIS_URL = "redis://127.0.0.1:6379/1"
```

## Database Models

### Product
- name, slug, description, price
- image, category, stock
- **AI Fields**: tags, colors, sizes, rating, views_count, three_d_model

### Profile (User Extension)
- avatar, preferences
- theme (light/dark)
- recently_viewed (JSON)

## Frontend Technologies

- **Tailwind CSS** - Utility-first styling
- **Three.js** - 3D model rendering
- **Chart.js** - Data visualization
- **Lottie** - Animated components
- **VAPI** - Voice API integration

## Development

### Add New Product Field
```python
# In shop/models.py Product model
new_field = models.CharField(max_length=100, default='')

# Then run:
python manage.py makemigrations shop
python manage.py migrate
```

### Create Admin User
```bash
python manage.py createsuperuser
# Then visit: http://localhost:8000/admin
```

## Production Deployment

1. Set `DEBUG = False` in settings.py
2. Configure ALLOWED_HOSTS
3. Use PostgreSQL instead of SQLite
4. Setup Redis for caching
5. Configure CORS properly
6. Use environment variables for secrets

```bash
# Collect static files
python manage.py collectstatic

# Run with Gunicorn
gunicorn django_ecommerce.wsgi:application --bind 0.0.0.0:8000
```

## Troubleshooting

### Import Errors
Ensure all apps are in INSTALLED_APPS in settings.py

### Static Files Not Loading
```bash
python manage.py collectstatic --clear --noinput
```

### Database Migrations
```bash
python manage.py migrate --run-syncdb
```

### Template Not Found
Check TEMPLATES configuration in settings.py and template paths

## Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## License

MIT License - See LICENSE file for details

## Support

For issues and feature requests, please open an issue on GitHub.

---

**Built with Django + Tailwind CSS + VAPI Voice Integration**
