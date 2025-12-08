#!/usr/bin/env python
"""
ngrok HTTPS tunnel launcher for AI Ecommerce - No Auth Token Required
This uses subprocess to call ngrok directly without authentication
"""

import subprocess
import time
import sys
import re
import os

def start_ngrok_free():
    """Start ngrok using system command (free tier, no auth needed)"""
    
    print("=" * 70)
    print("🚀 Starting ngrok HTTPS Tunnel (Free Tier - No Auth Required)")
    print("=" * 70)
    print()
    
    try:
        # Start ngrok process
        print("⏳ Launching ngrok on port 8000...\n")
        
        # Run ngrok command - free tier works without auth token
        proc = subprocess.Popen(
            ['ngrok', 'http', '8000'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1,
            universal_newlines=True
        )
        
        # Read output to find the public URL
        ngrok_url = None
        ngrok = None  # type: ignore
        start_time = time.time()
        timeout = 10
        
        while time.time() - start_time < timeout:
            line = proc.stdout.readline() if proc.stdout else ""
            if not line:
                time.sleep(0.1)
                continue
            
            print(line.strip())
            
            # Look for the forwarding URL in ngrok output
            # Pattern: "Forwarding https://xxxx-xxxx.ngrok-free.app -> http://localhost:8000"
            if 'Forwarding' in line and 'https://' in line:
                match = re.search(r'https://[a-z0-9-]+\.ngrok(?:-free)?\.app', line)
                if match:
                    ngrok_url = match.group(0)
                    break
        
        if ngrok_url:
            print("\n" + "=" * 70)
            print("✅ NGROK TUNNEL ACTIVE!")
            print("=" * 70)
            print(f"\n📱 Your HTTPS URL: {ngrok_url}\n")
            
            print("=" * 70)
            print("📷 CAMERA ACCESS")
            print("=" * 70)
            print(f"\n   {ngrok_url}/camera/scan/\n")
            
            print("=" * 70)
            print("🔗 OTHER ENDPOINTS")
            print("=" * 70)
            print(f"   Home:     {ngrok_url}/")
            print(f"   Admin:    {ngrok_url}/admin/")
            print(f"   Products: {ngrok_url}/shop/")
            print(f"   Analytics: {ngrok_url}/analytics/\n")
            
            print("=" * 70)
            print("📋 SETUP INSTRUCTIONS")
            print("=" * 70)
            print("""
1. Open your camera URL in browser:
   """)
            print(f"   {ngrok_url}/camera/scan/")
            print("""
2. Click "Allow" when browser asks for camera permission

3. Use the camera to scan products

4. (Optional) Configure VAPI webhook:
   - Go to https://vapi.ai/
   - Webhook URL:""")
            print(f"      {ngrok_url}/shop/api/assistant/")
            
            print("\n" + "=" * 70)
            print("⏹️  Press CTRL+C to stop the tunnel")
            print("=" * 70 + "\n")
            
            # Keep the process running
            try:
                proc.wait()
            except KeyboardInterrupt:
                print("\n\n⏹️  Stopping ngrok tunnel...")
                proc.terminate()
                proc.wait(timeout=5)
                print("✅ Tunnel stopped.")
        else:
            print("\n❌ Could not find ngrok URL in output")
            print("Make sure:")
            print("  1. Django is running on http://127.0.0.1:8000/")
            print("  2. ngrok is installed: pip install pyngrok")
            print("  3. Try again")
            sys.exit(1)
    
    except FileNotFoundError:
        print("❌ ngrok command not found!")
        print("\nTrying with pyngrok instead...\n")
        return start_with_pyngrok()
    
    except KeyboardInterrupt:
        print("\n\n✅ Stopped.")
        sys.exit(0)
    
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nFallback: Using pyngrok...")
        return start_with_pyngrok()

def start_with_pyngrok():
    """Fallback: Use pyngrok if ngrok command not available"""
    
    try:
        from pyngrok import ngrok  # type: ignore
        
        print("=" * 70)
        print("🚀 Starting ngrok with pyngrok")
        print("=" * 70)
        print()
        
        # Kill any existing tunnels
        try:
            ngrok.kill()
            time.sleep(1)
        except:
            pass
        
        print("⏳ Connecting to ngrok...\n")
        
        # Start tunnel (free tier doesn't require auth)
        public_url = ngrok.connect(8000, "http")
        
        print(f"\n✅ TUNNEL STARTED!\n")
        print(f"📱 Your HTTPS URL: {public_url}\n")
        
        print("=" * 70)
        print("Keep this window open (CTRL+C to stop)")
        print("=" * 70 + "\n")
        
        # Keep it running
        while True:
            time.sleep(1)
    
    except KeyboardInterrupt:
        print("\n\n✅ Stopped.")
        try:
            from pyngrok import ngrok as ng  # type: ignore
            ng.kill()
        except:
            pass
        sys.exit(0)
    
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nPlease install ngrok:")
        print("  pip install pyngrok")
        sys.exit(1)

if __name__ == "__main__":
    start_ngrok_free()
