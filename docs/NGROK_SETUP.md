# 🔐 HTTPS Setup with ngrok for Camera WebRTC

## ✅ Current Status

- ✅ Django server running on: `http://127.0.0.1:8000/`
- ✅ Template error fixed
- ✅ Favicon added
- ⚠️ Camera requires HTTPS (webrtc.getUserMedia requires secure context)

---

## 🎯 Goal

Get an HTTPS URL like `https://xxxxxxx-xx.ngrok.io/` so the camera module works with WebRTC.

---

## 📋 Quick Setup (3 Steps)

### Step 1: Install ngrok

**PowerShell:**
```powershell
# Option A: Using choco (if installed)
choco install ngrok

# Option B: Download from https://ngrok.com/download
# Then add to PATH

# Option C: Using Python
pip install pyngrok
```

### Step 2: Get Free ngrok Account & Auth Token

1. Go to https://ngrok.com/
2. Sign up (free)
3. Get **Auth Token** from dashboard
4. Run in PowerShell:
```powershell
ngrok config add-authtoken YOUR_TOKEN_HERE
```

### Step 3: Start ngrok Tunnel

**New PowerShell Window:**
```powershell
ngrok http 8000
```

You'll see:
```
Forwarding  https://abc123-xx.ngrok.io -> http://localhost:8000
```

---

## 🌐 Using the HTTPS URL

### Test Camera
1. **Get your ngrok URL** from the output above
2. Visit: `https://YOUR_NGROK_URL/camera/scan/`
3. Click "Capture"
4. **Browser asks for camera permission** → Click "Allow"
5. ✅ **Camera works!**

### Update ALLOWED_HOSTS (Optional)

Edit `django_ecommerce/settings.py`:
```python
ALLOWED_HOSTS = [
    '127.0.0.1',
    'localhost',
    '*.ngrok.io',  # Allow any ngrok subdomain
]
```

### Test VAPI Webhook

Set webhook URL in VAPI dashboard to:
```
https://YOUR_NGROK_URL/shop/api/assistant/
```

Then voice queries work!

---

## 🎬 Step-by-Step Walkthrough

### Terminal 1: Django Server (Already Running)
```powershell
cd e:\Ecommerce\AI_Ecommerce
python manage.py runserver
# Running on: http://127.0.0.1:8000/
```

### Terminal 2: Start ngrok
```powershell
ngrok http 8000
```

**Output:**
```
ngrok                                                                          (Ctrl+C to quit)

Session Status                online
Account                       your-email@example.com (Plan: Free)
Version                       3.5.0
Region                        us (United States)
Latency                       10ms
Web Interface                 http://127.0.0.1:4040
Forwarding                    https://abc123def456-xx.ngrok.io -> http://localhost:8000

Connections                   0 / 40 (free plan max)
```

**Copy the HTTPS URL:**
```
https://abc123def456-xx.ngrok.io
```

### Terminal 3: Test the Platform

```powershell
# Test main site
start https://abc123def456-xx.ngrok.io/

# Test camera (most important)
start https://abc123def456-xx.ngrok.io/camera/scan/

# Test admin
start https://abc123def456-xx.ngrok.io/admin/
```

---

## 🎥 Testing Camera with HTTPS

1. Go to: `https://YOUR_NGROK_URL/camera/scan/`
2. Wait for camera permission prompt
3. Click **"Allow"**
4. See live video feed
5. Click **"Capture"** button
6. Enter a tag (e.g., "shoes")
7. See matching products!

---

## 🔧 Troubleshooting

### Camera still not working
```
Error: NotAllowedError: Permission denied
```
**Solution**: 
- HTTPS is required (you're using ngrok, so should work)
- Check browser console (F12 → Console)
- Try incognito mode
- Restart browser

### ngrok URL not working
```
Error: Timeout
```
**Solution**:
- Check ngrok is running in Terminal 2
- Check Django is running on 8000 (Terminal 1)
- Check ALLOWED_HOSTS includes `*.ngrok.io`
- Restart both servers

### Certificate warning in browser
```
Security warning about SSL certificate
```
**Solution** (Normal):
- Click "Advanced" → "Proceed anyway"
- ngrok's certificate is valid, browser is just being cautious
- This is expected for free ngrok accounts

### "Page not found" on HTTPS
```
404 Not Found
```
**Solution**:
- Check URL is correct: `https://YOUR_NGROK_URL/camera/scan/`
- Not `http://` (must be HTTPS)
- Restart Django after changes
- Clear browser cache (CTRL+SHIFT+DELETE)

---

## 📊 ngrok Dashboard

While ngrok is running, check:
```
http://127.0.0.1:4040
```

See:
- Real-time requests
- Response codes
- Request/response headers
- Network activity
- Replay requests for testing

---

## 💾 Django Settings Update (Optional)

For better security, edit `django_ecommerce/settings.py`:

```python
# Around line 30 in settings.py

ALLOWED_HOSTS = [
    '127.0.0.1',
    'localhost',
    '*.ngrok.io',
]

# Optional: Enable HTTPS redirect for ngrok
SECURE_SSL_REDIRECT = False  # Let ngrok handle SSL

# Optional: Secure cookies over HTTPS
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

**Then restart Django:**
```powershell
# Press CTRL+BREAK in Django terminal
# Then run:
python manage.py runserver
```

---

## 🎯 Complete Test Workflow

```powershell
# Terminal 1: Start Django (if not running)
cd e:\Ecommerce\AI_Ecommerce
python manage.py runserver

# Terminal 2: Start ngrok
ngrok http 8000

# Copy the HTTPS URL from ngrok output
# Example: https://abc123-xx.ngrok.io

# Terminal 3: Visit the HTTPS URL
https://YOUR_NGROK_URL/

# Click on camera icon 📷 in navbar
# Or visit: https://YOUR_NGROK_URL/camera/scan/

# Allow camera permission when prompted
# ✅ Webcam should work now!
```

---

## 🚀 What You Can Do Now

| Feature | HTTPS URL |
|---------|-----------|
| Product listing | `https://abc123-xx.ngrok.io/` |
| Camera scan | `https://abc123-xx.ngrok.io/camera/scan/` |
| Product detail | `https://abc123-xx.ngrok.io/shop/product/{id}/{slug}/` |
| User profile | `https://abc123-xx.ngrok.io/accounts/profile/` |
| Analytics | `https://abc123-xx.ngrok.io/analytics/` |
| Admin | `https://abc123-xx.ngrok.io/admin/` |
| VAPI webhook | `https://abc123-xx.ngrok.io/shop/api/assistant/` |

---

## 💡 Pro Tips

1. **Keep URL consistent**: Upgrade to ngrok Pro ($5/month) for static URLs
2. **Monitor requests**: Open `http://127.0.0.1:4040` while testing
3. **Test locally first**: Always test on `http://localhost:8000/` before using ngrok
4. **Browser compatibility**: 
   - Chrome/Edge: Works great
   - Firefox: Works great
   - Safari: Works (may ask for permission differently)
5. **Share with team**: Easy way to share development environment

---

## 🔄 Restarting ngrok

Each time you run ngrok, you get a **different URL**.

To keep the same URL, upgrade to ngrok Pro or manually update endpoints.

**Free plan URL example:**
```
First run:  https://abc123-xx.ngrok.io
Next run:   https://xyz789-xx.ngrok.io  (different!)
```

---

## 🛑 Stopping Everything

```powershell
# Stop ngrok
# Press CTRL+C in ngrok terminal

# Stop Django
# Press CTRL+BREAK in Django terminal
```

---

## 🎓 Advanced: Using VAPI Voice Assistant

Once you have HTTPS working:

1. Get VAPI API key from https://vapi.ai/
2. Create new assistant in VAPI dashboard
3. Set webhook URL to: `https://YOUR_NGROK_URL/shop/api/assistant/`
4. Set request schema: `{query, max_price, color, tag}`
5. Set response schema: `{speech, products}`
6. Test voice commands!

---

## 📱 Summary

| What | Where |
|------|-------|
| **Django Server** | `http://127.0.0.1:8000/` |
| **ngrok Tunnel** | `https://xxxxxxx-xx.ngrok.io/` |
| **ngrok Dashboard** | `http://127.0.0.1:4040/` |
| **Camera (must use HTTPS)** | `https://xxxxxxx-xx.ngrok.io/camera/scan/` |

---

## ✅ Done!

You now have:
- ✅ Django running on HTTP
- ✅ ngrok tunnel providing HTTPS
- ✅ Camera working with WebRTC
- ✅ Ready for VAPI integration
- ✅ Team members can access via HTTPS URL

**Happy coding! 🚀**
