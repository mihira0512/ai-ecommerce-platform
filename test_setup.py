#!/usr/bin/env python
"""
Test script to verify ngrok setup is working
"""

import subprocess
import sys
import json

def test_imports():
    """Check if required packages are installed"""
    print("🔍 Checking dependencies...\n")
    
    packages = {
        'django': 'Django',
        'rest_framework': 'Django REST Framework',
        'pyngrok': 'pyngrok (ngrok)',
        'PIL': 'Pillow (image processing)',
    }
    
    all_ok = True
    for package, name in packages.items():
        try:
            __import__(package)
            print(f"✅ {name}")
        except ImportError:
            print(f"❌ {name} - NOT INSTALLED")
            all_ok = False
    
    return all_ok

def test_django():
    """Check if Django project is configured"""
    print("\n🔍 Checking Django setup...\n")
    
    try:
        result = subprocess.run(
            [sys.executable, 'manage.py', 'check'],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            print("✅ Django project is valid")
            return True
        else:
            print("❌ Django errors found:")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ Error checking Django: {e}")
        return False

def test_database():
    """Check if database is accessible"""
    print("\n🔍 Checking database...\n")
    
    try:
        result = subprocess.run(
            [sys.executable, 'manage.py', 'migrate', '--plan'],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            print("✅ Database is accessible")
            return True
        else:
            print("❌ Database error:")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ Error checking database: {e}")
        return False

def test_ngrok():
    """Check if ngrok is configured"""
    print("\n🔍 Checking ngrok setup...\n")
    
    try:
        from pyngrok import ngrok  # type: ignore
        
        # Check if auth token is set
        try:
            token = ngrok.get_authtoken()
            if token:
                print(f"✅ ngrok auth token configured")
                return True
            else:
                print("❌ ngrok auth token NOT configured")
                print("   Run: ngrok config add-authtoken YOUR_TOKEN")
                return False
        except Exception as e:
            print("❌ ngrok auth token NOT configured")
            print("   Run: ngrok config add-authtoken YOUR_TOKEN")
            return False
    except ImportError:
        print("❌ pyngrok not installed")
        print("   Run: pip install pyngrok")
        return False

def main():
    print("=" * 60)
    print("🧪 AI Ecommerce Platform - Setup Verification")
    print("=" * 60)
    print()
    
    results = {
        'Dependencies': test_imports(),
        'Django Setup': test_django(),
        'Database': test_database(),
        'ngrok Config': test_ngrok(),
    }
    
    print("\n" + "=" * 60)
    print("📊 TEST RESULTS")
    print("=" * 60 + "\n")
    
    all_passed = True
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{status} - {test_name}")
        if not passed:
            all_passed = False
    
    print("\n" + "=" * 60)
    
    if all_passed:
        print("✅ ALL TESTS PASSED!")
        print("\n🚀 You're ready to go! Run:")
        print("   Terminal 1: python manage.py runserver")
        print("   Terminal 2: python start_ngrok.py")
        return 0
    else:
        print("❌ SOME TESTS FAILED")
        print("\n📋 Fix errors above, then run tests again:")
        print("   python test_setup.py")
        return 1

if __name__ == "__main__":
    sys.exit(main())
