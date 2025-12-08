#!/usr/bin/env python
"""
🌐 ngrok HTTPS Tunnel Launcher (Free Tier - No Auth Token Required)
This script starts ngrok tunnel and displays all endpoints
"""

import subprocess
import time
import sys
import re
import signal
import os

def signal_handler(sig, frame):
    """Handle CTRL+C gracefully"""
    print("\n\n⏹️  Stopping ngrok tunnel...")
    sys.exit(0)

def start_ngrok():
    """Start ngrok tunnel for HTTPS access"""
    
    print("\n" + "=" * 70)
    print("🌐 NGROK HTTPS TUNNEL LAUNCHER")
    print("=" * 70)
    print()
    
    signal.signal(signal.SIGINT, signal_handler)
    
    print("⏳ Starting ngrok on port 8000...\n")
    
    try:
        # Use subprocess to call ngrok directly
        # Free tier works without auth token
        proc = subprocess.Popen(
            ['ngrok', 'http', '8000', '--log=stdout'],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            universal_newlines=True
        )
        
        ngrok_url = None
        startup_complete = False
        
        # Read ngrok output
        while True:
            try:
                line = proc.stdout.readline() if proc.stdout else ""
                if not line:
                    time.sleep(0.1)
                    continue
                
                # Print ngrok output
                if 'Forwarding' in line or 'session established' in line or 'started' in line.lower():
                    print(line.strip())
                
                # Extract HTTPS URL
                if 'https://' in line and 'ngrok' in line and not startup_complete:
                    match = re.search(r'https://[a-z0-9-]+\.ngrok(?:-free)?\.app', line)
                    if match:
                        ngrok_url = match.group(0)
                        startup_complete = True
            
            except:
                continue
        
        if not startup_complete and not ngrok_url:
            # Fallback: ngrok might already be running, try to connect
            print("\n⏳ Waiting for tunnel to establish...\n")
            time.sleep(3)
    
    except FileNotFoundError:
        print("❌ ngrok command not found")
        print("\nTo install ngrok:")
        print("  - Windows: choco install ngrok")
        print("  - Or: pip install pyngrok")
        sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n✅ Tunnel stopped.")
        sys.exit(0)
    
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

def show_banner():
    """Show startup banner"""
    
    banner = """
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║           🚀 AI ECOMMERCE WITH AUTHENTICATION & NGROK 🚀           ║
║                                                                    ║
║                       LOGIN SYSTEM ENABLED                        ║
║                       HTTPS VIA NGROK READY                       ║
║                       CAMERA ACCESS READY                         ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝
"""
    print(banner)

def show_endpoints(ngrok_url=None):
    """Display all accessible endpoints"""
    
    if not ngrok_url:
        ngrok_url = "https://YOUR-NGROK-URL.ngrok-free.app"
    
    print("\n" + "=" * 70)
    print("🔗 ENDPOINTS - Access these URLs in your browser")
    print("=" * 70)
    print(f"""
📱 HOME PAGE
   {ngrok_url}/

🔐 AUTHENTICATION
   Sign Up:     {ngrok_url}/accounts/register/
   Sign In:     {ngrok_url}/accounts/login/
   Profile:     {ngrok_url}/accounts/profile/
   Logout:      {ngrok_url}/accounts/logout/

🛍️  SHOPPING
   Products:    {ngrok_url}/shop/
   Cart:        {ngrok_url}/cart/detail/

📷 CAMERA (HTTPS REQUIRED)
   Scan:        {ngrok_url}/camera/scan/

📊 ANALYTICS
   Dashboard:   {ngrok_url}/analytics/

🔨 ADMIN
   Admin:       {ngrok_url}/admin/
   (Username: admin, Password: admin123)

🤖 VAPI WEBHOOK (for voice integration)
   Webhook:     {ngrok_url}/shop/api/assistant/
""")
    
    print("=" * 70)
    print("👤 DEMO ACCOUNT")
    print("=" * 70)
    print("""
   Username: admin
   Password: admin123
""")
    
    print("=" * 70)
    print("ℹ️  HOW TO USE")
    print("=" * 70)
    print("""
1. This script displays your ngrok HTTPS URL above

2. Copy any endpoint URL and paste in browser

3. For camera:
   - Go to https://YOUR-NGROK-URL/camera/scan/
   - Click "Allow" when browser asks for camera
   - Camera feed will appear
   - Click "Capture" to take photo

4. For first time:
   - Click "Create Account" 
   - Or use demo login (admin/admin123)

5. Dark mode:
   - Click moon icon (🌙) in navbar
   - Your preference is saved

⚠️  Keep this terminal open - ngrok tunnel is running!
⏹️  Press CTRL+C to stop tunnel (both will stop)
""")
    
    print("=" * 70)
    print("✨ READY TO USE!")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    show_banner()
    show_endpoints()
    start_ngrok()
