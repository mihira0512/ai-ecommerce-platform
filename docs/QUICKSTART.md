# Quick Start Guide

## Current Status
✅ **Django server is running** at http://127.0.0.1:8000/

## Accessing the Application

### Main Pages
- **Home/Shop**: http://127.0.0.1:8000/ or http://127.0.0.1:8000/shop/
- **Admin Panel**: http://127.0.0.1:8000/admin/
  - Username: `admin`
  - Password: `admin123`

### Features Available
- **Product Listing**: Filter by price, color, tag, rating, sort
- **Product Detail**: View 3D models, read-aloud, AI explain
- **AI Search**: Natural language search "red shoes under 2000"
- **Voice Search**: Click 🎙️ button and ask verbally (browser TTS)
- **User Profile**: /accounts/profile/ - Upload avatar, change theme
- **Analytics**: http://127.0.0.1:8000/analytics/ - View product analytics
- **Camera Scan**: http://127.0.0.1:8000/camera/scan/ - Webcam product scanning

## API Endpoints (for testing)

### Filter Products
```
GET /shop/api/filter-products/?price_min=100&price_max=5000&tag=shoes&color=red&rating=4
```
Returns: `{products: [{id, title, slug, price, image, rating, tags, colors, url}, ...]}`

### AI Search
```
GET /shop/api/ai-search/?q=red shoes under 2000
```
Returns: `{speech: "...", products: [...]}`

### VAPI Assistant (Voice)
```
POST /shop/api/assistant/
Content-Type: application/json

{
  "query": "Show me shoes under 1000",
  "max_price": 1000,
  "color": "red",
  "tag": "shoes"
}
```
Returns: `{speech: "...", products: [...]}`

## Testing Without Products

Add sample products via Django admin:

1. Go to http://127.0.0.1:8000/admin/
2. Click "Products"
3. Click "Add product"
4. Fill in:
   - Name: "Red Running Shoes"
   - Slug: "red-running-shoes"
   - Category: (create/select)
   - Price: 1999.99
   - Stock: 50
   - Available: ✓
   - Tags (JSON): `["shoes", "running", "men"]`
   - Colors (JSON): `["red", "black"]`
   - Sizes (JSON): `["S", "M", "L", "XL"]`
   - Rating: 4.5
   - Views count: 0

5. Repeat for more products

## Managing JSON Fields in Admin

The tags, colors, and sizes fields are stored as JSON in the database but display as text in the admin:

- Input format: `["item1", "item2", "item3"]`
- Valid JSON list format required
- Example tags: `["shoes", "men", "running"]`
- Example colors: `["red", "blue", "black"]`
- Example sizes: `["S", "M", "L", "XL"]`

## Testing Features

### 1. Filter Products
1. Go to http://127.0.0.1:8000/
2. Set price min: 500
3. Set price max: 3000
4. Set tag: shoes
5. Click "Apply"

### 2. AI Search
1. Go to http://127.0.0.1:8000/
2. In search box, type: "red shoes under 2000"
3. Press Enter
4. Products matching "red shoes under 2000" appear

### 3. Dark Mode
1. Click 🌓 button in top right
2. Page switches to dark mode
3. Setting saved to localStorage

### 4. Product Detail
1. Click any product
2. View details
3. If 3D model uploaded, see 3D viewer
4. Click "Explain this product" for AI explanation
5. Click "Read aloud" for text-to-speech

### 5. User Profile
1. Go to http://127.0.0.1:8000/accounts/profile/
2. Upload avatar (JPG/PNG)
3. Select theme (Light/Dark)
4. Click Save

### 6. Analytics Dashboard
1. Go to http://127.0.0.1:8000/analytics/
2. See total products count
3. See chart of product views
4. Click products for details

### 7. Camera Scanning
1. Go to http://127.0.0.1:8000/camera/scan/
2. Click "Capture"
3. Enter a tag (e.g., "shoes")
4. See matching products

## File Structure

```
AI_Ecommerce/
├── manage.py
├── db.sqlite3
├── requirements.txt
├── django_ecommerce/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── shop/
│   ├── models.py (Product with tags_json, colors_json, sizes_json)
│   ├── views.py (API endpoints)
│   ├── urls.py
│   └── templates/
│       └── shop/
│           ├── base.html
│           ├── navbar.html
│           └── product/
│               ├── list.html (grid with filters)
│               ├── detail.html (3D viewer + AI)
│               └── components/card.html (reusable card)
├── accounts/
│   ├── models.py (Profile with JSON fields)
│   ├── views.py
│   ├── urls.py
│   └── templates/accounts/profile.html
├── analytics/
│   ├── views.py (dashboard + chart data)
│   ├── urls.py
│   └── templates/analytics/dashboard.html
├── ai_assistant/
│   ├── views.py (VAPI webhook)
│   ├── urls.py
│   └── services/
│       ├── nlp_engine.py (query interpreter)
│       └── vapi.py (request handler)
├── camera_module/
│   ├── views.py
│   ├── urls.py
│   └── templates/camera_module/scan.html
├── static/
│   ├── js/
│   │   ├── main.js
│   │   └── voice.js
│   └── css/
│       └── style.css
└── orders/, cart/ (existing)
```

## Important Notes

### SQLite JSON Fields
- Tags, colors, sizes are stored as JSON text in SQLite
- Use property accessors: `product.tags` returns list
- To set: `product.tags = ["shoes", "men"]`
- Auto-saves as JSON string: `["shoes", "men"]`

### Dark Mode
- Toggle stored in localStorage
- Syncs with user.profile.theme on page load
- Applied to `<html class="dark">`

### VAPI Integration (Next Step)
1. Get VAPI API key from https://vapi.ai/
2. Create assistant with webhook URL: `https://yourdomain.com/shop/api/assistant/`
3. Set request schema:
   ```json
   {
     "query": "string",
     "max_price": "number",
     "color": "string",
     "tag": "string"
   }
   ```
4. Set response schema:
   ```json
   {
     "speech": "string",
     "products": [
       {
         "name": "string",
         "price": "number",
         "image": "string",
         "url": "string"
       }
     ]
   }
   ```

## Stopping the Server

To stop the Django server, press `CTRL+BREAK` in the terminal.

To restart:
```bash
cd e:\Ecommerce\AI_Ecommerce
python manage.py runserver
```

## Common Issues

### "Cannot find products"
- Add products via admin: http://127.0.0.1:8000/admin/shop/product/
- Or load sample data with: `python manage.py loaddata sample_products`

### "3D models not displaying"
- Upload .glb or .gltf file in admin
- Ensure correct MIME type
- model-viewer component handles rendering

### "Dark mode not working"
- Check browser localStorage is enabled
- Refresh page after toggle
- Check user.profile.theme in admin

### "VAPI webhook not responding"
- Check webhook URL is correct
- Use ngrok for local testing: `ngrok http 8000`
- Configure VAPI with ngrok URL

## Next Steps

1. **Add more products** via admin or API
2. **Configure VAPI** voice assistant
3. **Add image recognition** to camera module
4. **Deploy to production** (Heroku, AWS, etc.)
5. **Add real LLM** for better NLP
6. **Enable Redis caching** for performance

---

**For more details, see `IMPLEMENTATION_COMPLETE.md`**
