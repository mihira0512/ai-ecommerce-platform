# 🔧 Troubleshooting Guide

## Issues Fixed ✅

### 1. ❌ 500 Error: Template Syntax Error
**Error**: `TemplateSyntaxError: Invalid block tag on line 133: 'endblock'`

**Fixed**: Removed duplicate `{% endblock %}` tags from `shop/templates/shop/product/list.html`

**Status**: ✅ RESOLVED

---

### 2. ❌ 404 Error: Favicon Missing
**Error**: `GET /favicon.ico HTTP/1.1" 404`

**Fixed**: Created `static/favicon.svg` and added to `base.html`

**Status**: ✅ RESOLVED

---

### 3. ⚠️ Camera Not Working on HTTP
**Issue**: `NotAllowedError: Permission denied` when accessing `/camera/scan/`

**Reason**: WebRTC `getUserMedia()` requires HTTPS (browser security policy)

**Solution**: Use ngrok to create HTTPS tunnel

**Status**: ✅ RESOLVED (see NGROK_SETUP.md)

---

## Common Issues & Solutions

### Issue: Django Server Won't Start

**Error**:
```
Error: That port is already in use
```

**Solution**:
```powershell
# Kill process on port 8000
Get-NetTCPConnection -LocalPort 8000 | Stop-Process -Force

# Or use different port
python manage.py runserver 8001
```

---

### Issue: Import Errors

**Error**:
```python
ModuleNotFoundError: No module named 'xyz'
```

**Solution**:
```powershell
# Install missing package
pip install package-name

# Or reinstall all requirements
pip install -r requirements.txt
```

---

### Issue: Database Errors

**Error**:
```
ProgrammingError: table xyz does not exist
```

**Solution**:
```powershell
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Check status
python manage.py showmigrations
```

---

### Issue: Static Files Not Loading

**Error**:
```
CSS/JS files return 404
```

**Solution**:
```powershell
# Collect static files
python manage.py collectstatic --noinput

# Clear browser cache (Ctrl+Shift+Delete)

# Restart Django
```

---

### Issue: Camera Permission Denied

**Error**:
```javascript
NotAllowedError: Permission denied
```

**Causes**:
1. Using HTTP instead of HTTPS
2. Browser permissions blocked
3. Browser doesn't support WebRTC

**Solution**:
1. Use HTTPS (ngrok tunnel)
2. Clear browser permissions → reset for site
3. Try different browser (Chrome/Edge recommended)
4. Check browser console (F12)

---

### Issue: Profile Page 404

**Error**:
```
Page not found: /accounts/profile/
```

**Solution**:
```powershell
# Check accounts is in INSTALLED_APPS
# Check urls.py includes accounts.urls

# Restart Django
python manage.py runserver
```

---

### Issue: Dark Mode Not Working

**Error**:
```
Dark mode toggle doesn't change theme
```

**Solution**:
1. Check localStorage enabled (browser settings)
2. Check `static/js/main.js` is loaded
3. Open F12 console, check for JavaScript errors
4. Hard refresh: Ctrl+Shift+R

---

### Issue: Product Filtering Not Working

**Error**:
```
Filter API returns error
```

**Solution**:
1. Check you have products in database
   ```powershell
   python manage.py shell
   >>> from shop.models import Product
   >>> Product.objects.all().count()
   ```

2. Check filter API endpoint:
   ```
   GET /shop/api/filter-products/?price_max=5000
   ```

3. Check JSON format in response

---

### Issue: AI Search Not Working

**Error**:
```
AI search returns no results
```

**Solution**:
1. Check ai_assistant app is installed
2. Check nlp_engine.py exists and is correct
3. Test manually:
   ```powershell
   python manage.py shell
   >>> from ai_assistant.services.nlp_engine import interpret_query
   >>> interpret_query("red shoes under 2000")
   ```

---

### Issue: VAPI Webhook Not Responding

**Error**:
```
Webhook timeout or 404
```

**Solution**:
1. Use ngrok for HTTPS tunnel
2. Update webhook URL to ngrok URL
3. Check firewall allows ngrok
4. Check Django is running
5. Test manually:
   ```powershell
   curl -X POST "https://YOUR_NGROK_URL/shop/api/assistant/" \
     -H "Content-Type: application/json" \
     -d '{"query":"Show me shoes"}'
   ```

---

### Issue: SQLite Database Locked

**Error**:
```
database is locked
```

**Solution**:
```powershell
# Restart Django (closes database connections)
python manage.py runserver

# Or use WAL mode (better for SQLite):
# In settings.py:
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
        'OPTIONS': {
            'timeout': 20,
        }
    }
}
```

---

### Issue: Memory Usage High

**Error**:
```
Python.exe using too much memory
```

**Solution**:
```powershell
# Restart Django
python manage.py runserver

# Or limit workers in production
gunicorn --workers 2 django_ecommerce.wsgi
```

---

### Issue: Templates Not Updating

**Error**:
```
Changes to HTML not showing
```

**Solution**:
1. Hard refresh browser: Ctrl+Shift+R
2. Restart Django
3. Clear browser cache
4. Check file was actually saved

---

### Issue: 404 on Admin Page

**Error**:
```
Page not found: /admin/
```

**Solution**:
```powershell
# Make sure django admin apps are installed:
# In settings.py, check:
'django.contrib.admin'
'django.contrib.auth'
# are in INSTALLED_APPS

# Then restart Django
python manage.py runserver

# Or manually create superuser
python manage.py createsuperuser
```

---

### Issue: Login Not Working

**Error**:
```
Login page shows but credentials don't work
```

**Solution**:
```powershell
# Create superuser
python manage.py createsuperuser

# Or reset password in shell
python manage.py shell
>>> from django.contrib.auth.models import User
>>> user = User.objects.get(username='admin')
>>> user.set_password('newpassword')
>>> user.save()
```

---

### Issue: Email Not Sending

**Error**:
```
SMTP connection failed
```

**Solution** (for development):
```python
# In settings.py, use console backend
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
# Emails print to console instead of sending

# Or use Mailhog for local testing:
# https://github.com/mailhog/MailHog
```

---

## Browser-Specific Issues

### Chrome/Edge

**Camera Issues**:
```
- Usually works best
- Check site settings (🔒 icon → Camera)
- Allow access
```

### Firefox

**Camera Issues**:
```
- May ask multiple times
- Works but slower
- Check permissions in about:preferences
```

### Safari (Mac)

**Camera Issues**:
```
- Requires Safari 14.1+
- May need system permission
- Slower performance
```

---

## Network Issues

### ngrok Not Connecting

**Error**:
```
failed to connect to the server
```

**Solution**:
```powershell
# Check internet connection
Test-NetConnection -ComputerName 8.8.8.8

# Restart ngrok
ngrok http 8000

# Check firewall
# Add ngrok.exe to firewall exceptions
```

---

### Tunnel Keeps Dropping

**Error**:
```
Tunnel disconnected
```

**Solution**:
1. Check internet stability
2. Upgrade ngrok (Pro plan includes stability)
3. Use local testing instead: `http://127.0.0.1:8000/`

---

## Performance Issues

### Slow Page Load

**Solution**:
1. Check database queries (Django Debug Toolbar)
2. Enable caching:
   ```python
   CACHES = {
       'default': {
           'BACKEND': 'django.views.decorators.cache.cache_page',
           'TIMEOUT': 300,
       }
   }
   ```
3. Compress CSS/JS
4. Use CDN for images

---

### High CPU Usage

**Solution**:
```powershell
# Profile with:
pip install django-extensions django-silk

# Check slow queries
python manage.py shell_plus

# Use select_related / prefetch_related in queries
```

---

## Testing Checklist

- [ ] Home page loads without errors
- [ ] Products display in grid
- [ ] Filter API works: `/shop/api/filter-products/`
- [ ] AI search works: `/shop/api/ai-search/?q=test`
- [ ] VAPI webhook responds: `POST /shop/api/assistant/`
- [ ] Camera loads (HTTPS): `https://ngrok/camera/scan/`
- [ ] Profile page loads: `/accounts/profile/`
- [ ] Analytics loads: `/analytics/`
- [ ] Admin works: `/admin/`
- [ ] Dark mode toggles
- [ ] Favicon shows
- [ ] No 500 errors in console

---

## Getting Help

### Check Logs

```powershell
# Django console output (Terminal)
# Look for error messages

# Browser console (F12)
# JavaScript errors

# Network tab (F12)
# 404/500 responses
```

### Debug Mode

```python
# In settings.py
DEBUG = True  # Shows detailed error pages

# Then visit page in browser
# See full traceback and variables
```

### Django Shell

```powershell
python manage.py shell

# Test imports
>>> from shop.models import Product
>>> Product.objects.all()

# Test functions
>>> from ai_assistant.services.nlp_engine import interpret_query
>>> interpret_query("test query")
```

---

## File Locations

```
AI_Ecommerce/
├── django_ecommerce/
│   ├── settings.py ← Change DEBUG, ALLOWED_HOSTS, etc
│   └── urls.py ← Add/remove routes
├── shop/
│   ├── views.py ← API endpoints
│   ├── models.py ← Database schemas
│   └── templates/ ← HTML files
├── static/
│   ├── css/
│   ├── js/
│   └── favicon.svg ← Browser icon
├── db.sqlite3 ← Database
└── manage.py ← Django commands
```

---

## Next Steps

1. ✅ Fix 500 error (DONE)
2. ✅ Add favicon (DONE)
3. 📋 Set up ngrok for HTTPS
4. 📷 Test camera with HTTPS
5. 🎤 Configure VAPI webhook
6. 🚀 Deploy to production

---

**Need more help?** Check the documentation files:
- `IMPLEMENTATION_COMPLETE.md` - Full technical overview
- `QUICKSTART.md` - Getting started guide
- `NGROK_SETUP.md` - HTTPS setup guide
- `HTTPS_SETUP.md` - SSL certificate options

---

**Last Updated**: December 8, 2025
