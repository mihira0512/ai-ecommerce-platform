# HTTPS Setup for WebRTC Camera Access

## Problem
- Camera module requires HTTPS (secure context)
- HTTP doesn't allow webcam access (browser security policy)
- Need SSL certificate for local development

## Solution: Using ngrok

ngrok creates a secure tunnel to your local Django server and provides a free HTTPS URL with auto-signed certificate.

---

## Step 1: Install ngrok

### Windows Option 1: Using Chocolatey
```powershell
choco install ngrok
```

### Windows Option 2: Download directly
1. Go to https://ngrok.com/download
2. Download ngrok for Windows
3. Extract to a folder (e.g., C:\ngrok)
4. Add to PATH or use full path

### Windows Option 3: Using Python
```powershell
pip install pyngrok
```

---

## Step 2: Sign up for ngrok Account (Free)

1. Visit https://ngrok.com/
2. Click "Sign Up" (free account)
3. Verify email
4. Get your **Auth Token** from dashboard
5. Copy the token

---

## Step 3: Configure ngrok Auth Token

```powershell
ngrok config add-authtoken YOUR_AUTH_TOKEN_HERE
```

Replace `YOUR_AUTH_TOKEN_HERE` with your actual token from ngrok dashboard.

---

## Step 4: Start Django Server

Keep the current Django server running:
```powershell
cd e:\Ecommerce\AI_Ecommerce
python manage.py runserver
```

Server runs on: `http://127.0.0.1:8000/`

---

## Step 5: Start ngrok Tunnel (New Terminal)

Open a **new PowerShell terminal** and run:

```powershell
ngrok http 8000
```

Output will show:
```
Forwarding  https://xxxxxxx-xx.ngrok.io -> http://localhost:8000
```

Copy the HTTPS URL (e.g., `https://xxxxxxx-xx.ngrok.io`)

---

## Step 6: Update Django Settings for HTTPS

Edit `django_ecommerce/settings.py`:

```python
# At the end of settings.py, add:

SECURE_SSL_REDIRECT = False  # Don't force HTTPS (ngrok handles it)
SESSION_COOKIE_SECURE = True  # Cookies only over HTTPS
CSRF_COOKIE_SECURE = True  # CSRF tokens over HTTPS
ALLOWED_HOSTS = ['127.0.0.1', 'localhost', '*.ngrok.io']  # Allow ngrok URLs
```

---

## Step 7: Update CORS Settings

Still in `django_ecommerce/settings.py`:

```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:8000",
    "https://127.0.0.1:8000",
]

# Add ngrok origins dynamically (if running)
try:
    import requests
    response = requests.get('http://localhost:4040/api/tunnels', timeout=1)
    if response.status_code == 200:
        tunnels = response.json()['tunnels']
        for tunnel in tunnels:
            if tunnel['public_url'].startswith('https'):
                CORS_ALLOWED_ORIGINS.append(tunnel['public_url'])
except:
    pass
```

---

## Step 8: Test Camera with HTTPS URL

1. Open browser
2. Go to: `https://xxxxxxx-xx.ngrok.io/camera/scan/`
3. Click "Capture"
4. Browser asks for camera permission (✓ Allow)
5. Webcam works!

---

## Step 9: Using VAPI with HTTPS Webhook

Now you can use VAPI webhook with the ngrok HTTPS URL:

1. Go to VAPI Dashboard
2. Create/edit assistant
3. Set webhook URL: `https://xxxxxxx-xx.ngrok.io/shop/api/assistant/`
4. Test voice queries!

---

## Alternative: Using Python's Built-in SSL

If you want to run HTTPS locally without ngrok:

### Option A: Create Self-Signed Certificate

```powershell
# PowerShell
$params = @{
    'DnsName' = 'localhost'
    'CertStoreLocation' = 'Cert:\CurrentUser\My'
    'FriendlyName' = 'Django Local Dev'
    'KeyUsage' = 'DigitalSignature','KeyEncipherment'
    'Type' = 'SSLServerAuthentication'
}
New-SelfSignedCertificate @params
```

### Option B: Using OpenSSL (if installed)

```powershell
# Generate private key
openssl genrsa -out key.pem 2048

# Generate certificate
openssl req -new -x509 -key key.pem -out cert.pem -days 365

# Answer prompts (all can be blank except Common Name = localhost)
```

### Run Django with SSL

```powershell
# Install django-extensions
pip install django-extensions

# Then run:
python manage.py runserver_plus --cert-file cert.pem --key-file key.pem
```

Server will be at: `https://localhost:8000/`

Browser will show certificate warning (ignore for local dev)

---

## Alternative: Using Certifi Library

For a simpler approach with automatic certificates:

```powershell
pip install django-cors-headers certifi

# Run with:
python manage.py runserver_plus --cert localhost
```

---

## Troubleshooting

### Camera still won't work on HTTP
- **Solution**: Must use HTTPS (browser security policy)
- Use ngrok or self-signed certificate

### ngrok URL changes every time
- **Solution**: Upgrade to ngrok Pro ($5/month) for static URLs
- Or update ALLOWED_HOSTS each time

### Webhook not responding
- **Solution**: Verify ngrok tunnel is running
- Check ngrok logs: `ngrok http 8000 --log=stdout`

### Certificate warning in browser
- **Solution**: Click "Advanced" → "Proceed anyway"
- Or use ngrok (provides valid cert)

### Django settings not updating
- **Solution**: Restart Django server after changes
- Press CTRL+BREAK to stop, then `python manage.py runserver`

---

## Quick Start (TL;DR)

```powershell
# Terminal 1: Django server
cd e:\Ecommerce\AI_Ecommerce
python manage.py runserver

# Terminal 2: ngrok tunnel
ngrok http 8000

# Terminal 3: Test
# Go to: https://xxxxxxx-xx.ngrok.io/camera/scan/
```

Done! Camera works over HTTPS.

---

## For Production Deployment

For actual production, use Let's Encrypt:

```bash
# Using Certbot
certbot certonly --standalone -d yourdomain.com

# Use generated certificates with gunicorn:
gunicorn \
  --certfile=/etc/letsencrypt/live/yourdomain.com/fullchain.pem \
  --keyfile=/etc/letsencrypt/live/yourdomain.com/privkey.pem \
  django_ecommerce.wsgi:application
```

Or use nginx as reverse proxy with Let's Encrypt certificates.

---

## Summary

| Method | Pros | Cons |
|--------|------|------|
| **ngrok** | Easy, free HTTPS, works immediately | URL changes (free tier) |
| **Self-signed** | Free, persistent | Certificate warnings |
| **Certbot** | Production-ready, free | More setup |
| **Django-extensions** | Simple | Limited customization |

**Recommended for Development**: ngrok (easiest)  
**Recommended for Production**: Let's Encrypt + nginx
