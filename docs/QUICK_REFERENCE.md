# 🚀 REFERENCE CARD - Quick Commands

## 🟢 SERVER STATUS

```powershell
# ✅ Server is RUNNING on http://127.0.0.1:8000/

# To restart:
python manage.py runserver

# To stop:
# Press CTRL+BREAK in terminal
```

---

## 📋 COMMON DJANGO COMMANDS

```powershell
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Enter Django shell
python manage.py shell

# Clear cache
python manage.py clear_cache

# Collect static files (production)
python manage.py collectstatic

# Run tests
python manage.py test

# Check system
python manage.py check

# Show all routes
python manage.py show_urls
```

---

## 🌐 NGROK SETUP (For Camera/HTTPS)

```powershell
# 1. Install ngrok
choco install ngrok

# 2. Get auth token from https://ngrok.com/
ngrok config add-authtoken YOUR_TOKEN_HERE

# 3. Start tunnel (new terminal)
ngrok http 8000

# 4. Use the HTTPS URL shown
# Example: https://abc123def456-xx.ngrok.io

# 5. Visit camera at:
# https://YOUR_NGROK_URL/camera/scan/

# 6. Monitor requests
# http://127.0.0.1:4040
```

---

## 🔍 TESTING URLS

```
Localhost (No Camera):
- Home: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- Products: http://127.0.0.1:8000/
- Profile: http://127.0.0.1:8000/accounts/profile/
- Analytics: http://127.0.0.1:8000/analytics/

With ngrok HTTPS (Camera Works):
- Replace 127.0.0.1:8000 with YOUR_NGROK_URL
- Example: https://abc123-xx.ngrok.io/camera/scan/
```

---

## 📦 REQUIREMENTS

```
Django==3.2.25
Pillow==9.5.0
djangorestframework==3.15.1
django-cors-headers==4.4.0
django-csp==3.8
django-redis==5.4.0
redis==5.0.0
```

Install with:
```powershell
pip install -r requirements.txt
```

---

## 🗂️ KEY FILE LOCATIONS

```
django_ecommerce/
├── settings.py        ← Django config, INSTALLED_APPS, MIDDLEWARE
├── urls.py           ← All URL routes
├── wsgi.py           ← WSGI config

shop/
├── models.py         ← Product model with JSON fields
├── views.py          ← API endpoints
├── urls.py           ← Shop routes
└── templates/
    └── shop/
        ├── base.html ← Main template
        ├── navbar.html
        └── product/
            ├── list.html
            ├── detail.html
            └── components/card.html

accounts/
├── models.py         ← Profile model
├── views.py          ← Profile view
├── urls.py
└── templates/accounts/profile.html

analytics/
├── views.py          ← Dashboard
├── urls.py
└── templates/analytics/dashboard.html

ai_assistant/
├── views.py          ← VAPI webhook
├── urls.py
└── services/
    ├── nlp_engine.py ← Query interpreter
    └── vapi.py       ← Request handler

camera_module/
├── views.py          ← Camera endpoints
├── urls.py
└── templates/camera_module/scan.html

static/
├── css/style.css     ← Tailwind customizations
├── js/main.js        ← Main utilities
├── js/voice.js       ← Voice handler
└── favicon.svg       ← Browser icon

db.sqlite3           ← Database
manage.py            ← Django CLI
```

---

## 🔗 API ENDPOINTS

### Product APIs

```
GET /shop/api/filter-products/
  ?price_min=100&price_max=5000&tag=shoes&color=red&rating=4

GET /shop/api/ai-search/
  ?q=red shoes under 2000

POST /shop/api/assistant/
  {"query": "Show me shoes", "max_price": 1000}
```

### Analytics APIs

```
GET /analytics/
GET /analytics/chart-data/
```

### Camera APIs

```
GET /camera/scan/
POST /camera/recognize/
  label=shoes
```

---

## 🐛 DEBUGGING

```powershell
# Check Django errors
# Look at terminal output running server

# Browser console errors
# Open: F12 → Console tab

# Network errors
# Open: F12 → Network tab → check 404/500 responses

# Database issues
python manage.py shell
>>> from shop.models import Product
>>> Product.objects.all().count()

# Test NLP
python manage.py shell
>>> from ai_assistant.services.nlp_engine import interpret_query
>>> interpret_query("red shoes under 2000")
```

---

## ⚙️ CONFIGURATION

### Enable Debug Mode (Development)
```python
# settings.py
DEBUG = True
ALLOWED_HOSTS = ['*']
```

### Disable Debug Mode (Production)
```python
# settings.py
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
```

### Add Allowed Hosts
```python
# settings.py
ALLOWED_HOSTS = [
    '127.0.0.1',
    'localhost',
    '*.ngrok.io',  # For ngrok
    'yourdomain.com'
]
```

---

## 📊 DATABASE OPERATIONS

```powershell
# Backup database
Copy-Item db.sqlite3 db.sqlite3.backup

# Reset database (careful!)
Remove-Item db.sqlite3
python manage.py migrate

# Access database directly
sqlite3 db.sqlite3

# In sqlite3 shell:
.tables              # List all tables
SELECT * FROM shop_product;  # View products
.schema shop_product # View table structure
.quit               # Exit
```

---

## 🌙 DARK MODE TESTING

```javascript
// In browser console (F12)

// Check if dark mode
document.documentElement.classList.contains('dark')

// Enable dark mode
document.documentElement.classList.add('dark')

// Disable dark mode
document.documentElement.classList.remove('dark')

// Check localStorage
localStorage.getItem('theme')

// Set theme
localStorage.setItem('theme', 'dark')
localStorage.setItem('theme', 'light')
```

---

## 🎥 CAMERA TESTING

```javascript
// In browser console (F12) at /camera/scan/

// Check if camera permission granted
navigator.permissions.query({name: 'camera'})
  .then(perm => console.log(perm.state))

// Request camera access
navigator.mediaDevices.getUserMedia({video: true})
  .then(stream => console.log('Camera OK', stream))
  .catch(err => console.error('Camera Error:', err))

// Test HTTPS requirement
window.location.protocol  // Should be 'https:'
```

---

## 📱 MOBILE TESTING

```powershell
# Get local IP
ipconfig

# Find IPv4 Address (e.g., 192.168.1.100)

# Visit on mobile:
# http://192.168.1.100:8000/

# With ngrok:
# https://your_ngrok_url/
```

---

## 🔄 COMMON WORKFLOWS

### Add New Product

```powershell
# Method 1: Admin Panel
# 1. Go to http://127.0.0.1:8000/admin/
# 2. Click "Add Product"
# 3. Fill form
# 4. Save

# Method 2: Shell
python manage.py shell
>>> from shop.models import Category, Product
>>> cat = Category.objects.first()
>>> p = Product.objects.create(
...     category=cat,
...     name="Red Shoes",
...     slug="red-shoes",
...     price=1999.99,
...     stock=50,
...     tags_json='["shoes", "red"]'
... )
>>> p.save()
```

### Test Filtering

```
http://127.0.0.1:8000/shop/api/filter-products/?price_max=5000
http://127.0.0.1:8000/shop/api/filter-products/?tag=shoes&color=red
http://127.0.0.1:8000/shop/api/filter-products/?rating=4
```

### Test AI Search

```
http://127.0.0.1:8000/shop/api/ai-search/?q=red%20shoes%20under%202000
http://127.0.0.1:8000/shop/api/ai-search/?q=cheap%20shirts
```

---

## ⏱️ PERFORMANCE TIPS

```python
# Cache API responses (settings.py)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'TIMEOUT': 300,
    }
}

# Use select_related (models.py)
Product.objects.select_related('category')

# Use prefetch_related (models.py)
Product.objects.prefetch_related('order_items')
```

---

## 📄 DOCUMENTATION FILES

```
FINAL_STATUS.md          ← Current status overview
IMPLEMENTATION_COMPLETE  ← Full technical details
QUICKSTART.md            ← Getting started guide
NGROK_SETUP.md           ← HTTPS with ngrok ⭐
TROUBLESHOOTING.md       ← Common issues
HTTPS_SETUP.md           ← SSL certificate options
README_IMPLEMENTATION    ← Project overview
VERIFICATION_CHECKLIST   ← Feature checklist
```

---

## 🎯 NEXT STEPS CHECKLIST

- [ ] Django server running (http://127.0.0.1:8000/)
- [ ] Browse products page
- [ ] Add sample products via admin
- [ ] Test product filtering
- [ ] Test AI search ("red shoes under 2000")
- [ ] Test dark mode toggle
- [ ] Try user profile page
- [ ] View analytics dashboard
- [ ] Install ngrok (`choco install ngrok`)
- [ ] Get ngrok auth token
- [ ] Start ngrok tunnel (`ngrok http 8000`)
- [ ] Test camera with HTTPS (https://your_ngrok_url/camera/scan/)
- [ ] Configure VAPI webhook (optional)

---

## 💡 TIPS

1. **Always restart Django after settings changes**
   ```powershell
   # Press CTRL+BREAK, then:
   python manage.py runserver
   ```

2. **Hard refresh browser when CSS/JS changes**
   - `CTRL+SHIFT+R` (Windows)

3. **Check browser console for JavaScript errors**
   - `F12` → Console tab

4. **Use ngrok for team collaboration**
   - Share HTTPS URL with team members
   - Everyone can test the same instance

5. **Keep ngrok terminal open**
   - It monitors requests in real-time
   - Dashboard at http://127.0.0.1:4040/

---

**Last Updated**: December 8, 2025  
**Django Version**: 3.2.25  
**Status**: 🟢 Ready to Use
