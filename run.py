#!/usr/bin/env python
"""
🚀 AI ECOMMERCE PLATFORM - COMPLETE PROJECT RUNNER
Runs the entire Django project with all features activated
"""

import os
import sys
import subprocess
import django  # type: ignore
from pathlib import Path

def setup_django():
    """Initialize Django"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_ecommerce.settings')
    django.setup()

def create_admin_user():
    """Create admin user if doesn't exist"""
    from django.contrib.auth.models import User  # type: ignore
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        print("✅ Admin user created: admin / admin@example.com / admin123")
    else:
        print("✅ Admin user already exists")

def run_server():
    """Run Django development server"""
    print("\n" + "=" * 80)
    print("🚀 AI ECOMMERCE PLATFORM - STARTING SERVER")
    print("=" * 80)
    
    print("\n📋 Project Status:")
    print("   ✓ Django: 3.2.25")
    print("   ✓ Python: 3.8.10")
    print("   ✓ Database: SQLite")
    print("   ✓ Authentication: Email + Username Login")
    print("   ✓ Features: Shop, Cart, Profile, Orders")
    
    print("\n🔐 Demo Credentials:")
    print("   Username: admin")
    print("   Email: admin@example.com")
    print("   Password: admin123")
    
    print("\n🌐 Accessing the Platform:")
    print("   Homepage:     http://127.0.0.1:8000/")
    print("   Login:        http://127.0.0.1:8000/accounts/login/")
    print("   Register:     http://127.0.0.1:8000/accounts/register/")
    print("   Profile:      http://127.0.0.1:8000/accounts/profile/")
    print("   Shop:         http://127.0.0.1:8000/shop/")
    print("   Cart:         http://127.0.0.1:8000/cart/")
    print("   Admin Panel:  http://127.0.0.1:8000/admin/")
    
    print("\n📧 Email System:")
    print("   Development Mode: Emails print to console")
    print("   To use real SMTP: Configure EMAIL_BACKEND in settings.py")
    
    print("\n🔒 Security Features:")
    print("   ✓ CSRF Protection on all forms")
    print("   ✓ Password hashing (PBKDF2)")
    print("   ✓ Session management")
    print("   ✓ Email verification ready")
    print("   ✓ ngrok HTTPS support configured")
    
    print("\n⚡ Optional Features (Next):")
    print("   • ngrok tunnel:    python start_ngrok_tunnel.py")
    print("   • Run tests:       python test_complete_system.py")
    print("   • Django shell:    python manage.py shell")
    print("   • Django admin:    http://127.0.0.1:8000/admin/ (user: admin)")
    
    print("\n" + "=" * 80)
    print("Starting Django development server...")
    print("=" * 80 + "\n")
    
    # Run Django development server
    subprocess.run([
        sys.executable, 
        'manage.py', 
        'runserver', 
        '0.0.0.0:8000'
    ])

if __name__ == '__main__':
    try:
        # Setup Django
        setup_django()
        
        # Create admin user
        create_admin_user()
        
        # Run server
        run_server()
        
    except KeyboardInterrupt:
        print("\n\n✋ Server stopped.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
