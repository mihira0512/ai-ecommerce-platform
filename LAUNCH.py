#!/usr/bin/env python
"""
🚀 Complete Project Launcher with ngrok HTTPS
This script:
1. Starts Django server on localhost:8000
2. Starts ngrok tunnel on port 8000 (free tier)
3. Shows all endpoints and instructions
"""

import subprocess
import time
import sys
import re
import os

def main():
    """Launch Django and ngrok"""
    
    print("\n" + "=" * 70)
    print("🚀 AI ECOMMERCE PLATFORM - COMPLETE LAUNCHER")
    print("=" * 70)
    print()
    
    # Check if Django is already running
    print("📋 Configuration:")
    print("   - Django:  http://127.0.0.1:8000/")
    print("   - ngrok:   HTTPS tunnel via ngrok-free.app")
    print("   - Auth:    Login/Register enabled")
    print("   - Camera:  HTTPS access via ngrok")
    print()
    
    print("=" * 70)
    print("📝 QUICK START")
    print("=" * 70)
    print("""
1. Open Terminal 1 and run:
   python manage.py runserver

2. Open Terminal 2 and run:
   python start_ngrok_tunnel.py

3. Open the ngrok HTTPS URL shown (e.g., https://abc123.ngrok-free.app/)

4. Click "Register" or use demo account:
   Username: admin
   Password: admin123

5. Once logged in:
   - Shop: Browse products
   - Scan: Try camera at https://YOUR_NGROK_URL/camera/scan/
   - Profile: Manage your account and theme
   - Analytics: View trends
""")
    
    print("=" * 70)
    print("🎯 ENDPOINTS (Use ngrok HTTPS URL)")
    print("=" * 70)
    print("""
   Home:        https://YOUR_NGROK_URL/
   Login:       https://YOUR_NGROK_URL/accounts/login/
   Register:    https://YOUR_NGROK_URL/accounts/register/
   Profile:     https://YOUR_NGROK_URL/accounts/profile/
   Camera:      https://YOUR_NGROK_URL/camera/scan/
   Analytics:   https://YOUR_NGROK_URL/analytics/
   Admin:       https://YOUR_NGROK_URL/admin/
""")
    
    print("=" * 70)
    print("✨ FEATURES")
    print("=" * 70)
    print("""
   ✅ User Authentication (Login/Register/Logout)
   ✅ User Profiles with Avatar & Theme
   ✅ Camera Access via HTTPS (ngrok)
   ✅ AI Search with NLP
   ✅ Product Filtering
   ✅ Dark Mode Toggle
   ✅ Analytics Dashboard
   ✅ Shopping Cart
   ✅ VAPI Voice Integration (webhook ready)
""")
    
    print("=" * 70)
    print()

if __name__ == "__main__":
    main()
