# 🚀 ngrok HTTPS Setup - Complete Guide

## Overview
This guide walks you through setting up HTTPS for camera access using ngrok.

---

## ⚡ Quick Start (5 minutes)

### Step 1: Get ngrok Auth Token
1. Visit https://ngrok.com/
2. Click **Sign Up** (free account)
3. Create account with email
4. Verify email
5. Go to **Dashboard** → copy **Auth Token**

### Step 2: Configure ngrok
Open PowerShell and run:
```powershell
ngrok config add-authtoken YOUR_TOKEN_HERE
```
Replace `YOUR_TOKEN_HERE` with the token from step 1.

**Example:**
```powershell
ngrok config add-authtoken 2WQP5xlEJ4d3f5g7h9k1j3m5n7p9q2r4
```

### Step 3: Start Two Terminals

**Terminal 1 - Django Server:**
```powershell
cd e:\Ecommerce\AI_Ecommerce
python manage.py runserver
```
Expected: `Starting development server at http://127.0.0.1:8000/`

**Terminal 2 - ngrok Tunnel:**
```powershell
cd e:\Ecommerce\AI_Ecommerce
python start_ngrok.py
```

Expected output:
```
✅ Tunnel Started Successfully!

📱 Public HTTPS URL: https://abc123def456.ngrok.io
```

### Step 4: Test Camera
Open browser: **https://abc123def456.ngrok.io/camera/scan/**

You should see:
- Camera permission prompt → Click **Allow**
- Live webcam feed
- **Capture** button to scan products

**✅ Camera works with HTTPS!**

---

## 🎯 Using the Batch Files (Windows Only)

### Option A: Double-Click (Easiest)

1. **run_django.bat** - Starts Django server
2. **run_ngrok.bat** - Starts ngrok tunnel

Both files are in: `e:\Ecommerce\AI_Ecommerce\`

### Option B: Command Line

```powershell
# Terminal 1
cd e:\Ecommerce\AI_Ecommerce
.\run_django.bat

# Terminal 2
cd e:\Ecommerce\AI_Ecommerce
.\run_ngrok.bat
```

---

## 🔗 Your HTTPS Endpoints

Once ngrok is running, you'll get URLs like:

```
https://abc123def456.ngrok.io/                    # Home
https://abc123def456.ngrok.io/camera/scan/        # Camera Scanner
https://abc123def456.ngrok.io/admin/              # Admin Panel
https://abc123def456.ngrok.io/analytics/          # Analytics
https://abc123def456.ngrok.io/shop/api/filter/    # API Filter
https://abc123def456.ngrok.io/shop/api/ai-search/ # AI Search
```

---

## 📞 Integrating VAPI (Voice Assistant)

### Step 1: Get VAPI Account
1. Visit https://vapi.ai/
2. Sign up (free tier available)
3. Create new assistant

### Step 2: Set Webhook
In VAPI dashboard:
- **Webhook URL**: `https://YOUR_NGROK_URL/shop/api/assistant/`
- Replace `YOUR_NGROK_URL` with your ngrok URL

**Example:**
```
https://abc123def456.ngrok.io/shop/api/assistant/
```

### Step 3: Test Voice
1. Open https://YOUR_NGROK_URL/
2. Click **🎤 Mic** button
3. Say: "Show me red shoes under 2000"
4. VAPI processes query → returns matching products

---

## 🐛 Troubleshooting

### Problem: "Auth token not found"
**Solution:**
```powershell
# Check if ngrok is installed
pip install pyngrok

# Add token
ngrok config add-authtoken YOUR_TOKEN
```

### Problem: "Failed to connect to localhost:8000"
**Solution:**
- Make sure Django server is running in another terminal
- Check: http://127.0.0.1:8000/

### Problem: "Address already in use"
**Solution:**
```powershell
# Find process using port 8000
Get-NetTCPConnection -LocalPort 8000

# Kill it (replace PID with actual process ID)
Stop-Process -Id PID -Force
```

### Problem: Camera still doesn't work
**Solution:**
1. ✅ Use HTTPS URL (not HTTP)
2. ✅ Check browser camera permissions
3. ✅ Try different browser (Chrome/Firefox/Edge)
4. ✅ Refresh page after allowing camera
5. ✅ Check ngrok tunnel is active

### Problem: ngrok tunnel keeps disconnecting
**Solution:**
- Free ngrok tunnels expire after 2 hours
- Upgrade to paid plan for persistent tunnels
- Or restart: `python start_ngrok.py`

---

## 📊 Monitoring

### View ngrok Dashboard
While tunnel is running, open: **http://127.0.0.1:4040/**

This shows:
- All HTTP requests to your tunnel
- Request/response details
- Bandwidth usage
- Real-time logs

---

## 🔐 Security Notes

⚠️ **Warning:** Your ngrok URL is public!

**Do:**
- Use VAPI's authentication for voice queries
- Validate incoming requests on server side
- Keep auth token secret
- Use paid ngrok for production

**Don't:**
- Share your ngrok URL publicly
- Store credentials in code
- Use free ngrok for real production
- Disable CSRF protection

---

## 💻 Alternative: Self-Signed SSL

If you don't want to use ngrok, you can create self-signed SSL:

```powershell
# Generate certificate
openssl req -x509 -newkey rsa:4096 -nodes -out cert.pem -keyout key.pem -days 365

# Run Django with SSL
python manage.py runserver --certfile=cert.pem --keyfile=key.pem
```

Browser will show warning, but camera will work.

---

## 🚀 Production Setup

For production:
1. **Use paid ngrok** for persistent tunnels
2. **Buy domain** and SSL certificate
3. **Deploy to server** (AWS, Heroku, DigitalOcean)
4. **Configure firewall** and security
5. **Enable VAPI** with API keys

---

## ✅ Checklist

- [ ] Created ngrok account at https://ngrok.com/
- [ ] Copied auth token from dashboard
- [ ] Ran: `ngrok config add-authtoken YOUR_TOKEN`
- [ ] Django server running on http://127.0.0.1:8000/
- [ ] ngrok tunnel running: `python start_ngrok.py`
- [ ] Visited camera URL with ngrok HTTPS
- [ ] Camera permission allowed
- [ ] Live video feed displays
- [ ] Can click Capture button
- [ ] (Optional) VAPI configured with webhook URL

---

## 📞 Support Commands

```powershell
# Check pyngrok version
pip show pyngrok

# Check ngrok version
ngrok version

# Check Python version
python --version

# List active ngrok tunnels
ngrok list

# View ngrok config
ngrok config edit
```

---

## 🎉 Success!

Once you see the camera feed at your HTTPS URL, everything is working! 

Next steps:
1. Test all features (search, filter, voice)
2. Configure VAPI for voice assistant
3. Deploy to production when ready

Questions? Check TROUBLESHOOTING.md or NGROK_SETUP.md!
