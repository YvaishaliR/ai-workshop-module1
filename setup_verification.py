"""Verify workshop setup is complete and working."""
import sys
import sqlite3
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.9 or higher."""
    print("🔍 Checking Python version...", end=" ")
    version = sys.version_info
    if version.major == 3 and version.minor >= 9:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro}")
        print(f"   Required: Python 3.9 or higher")
        return False

def check_packages():
    """Check if required packages are installed."""
    print("🔍 Checking required packages...", end=" ")
    required = ["requests", "pytest"]
    missing = []
    
    for package in required:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    if not missing:
        print(f"✅ {', '.join(required)} installed")
        return True
    else:
        print(f"❌ Missing: {', '.join(missing)}")
        print(f"   Run: pip install -r requirements.txt")
        return False

def check_database():
    """Check if database is initialized."""
    print("🔍 Checking database setup...", end=" ")
    db_path = Path("data/users.db")
    
    if not db_path.exists():
        print("❌ Database not found")
        print("   Run: python data/init_db.py")
        return False
    
    # Check if users table exists
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
        result = cursor.fetchone()
        conn.close()
        
        if result:
            print(f"✅ users.db exists with correct schema")
            return True
        else:
            print("❌ users table not found in database")
            print("   Run: python data/init_db.py")
            return False
    except Exception as e:
        print(f"❌ Error checking database: {e}")
        return False

def check_api_connectivity():
    """Check if we can reach the JSONPlaceholder API."""
    print("🔍 Testing API connectivity...", end=" ")
    try:
        import requests
        response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=5)
        if response.status_code == 200:
            print(f"✅ Can reach JSONPlaceholder API")
            return True
        else:
            print(f"❌ API returned status code: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Cannot reach API: {e}")
        print("   Check your internet connection")
        return False

def main():
    """Run all verification checks."""
    print("\n" + "="*60)
    print("AI-ASSISTED DEVELOPMENT WORKSHOP - SETUP VERIFICATION")
    print("="*60 + "\n")
    
    checks = [
        check_python_version(),
        check_packages(),
        check_database(),
        check_api_connectivity()
    ]
    
    print("\n" + "="*60)
    
    if all(checks):
        print("✅ All checks passed! You're ready for the workshop.")
        print("\nNext steps:")
        print("  1. Create a Claude.ai account at https://claude.ai")
        print("  2. Test Claude by asking: 'Hello, can you help me with Python?'")
        print("  3. Have your text editor/IDE ready")
        print("\nSee you at the workshop! 🚀")
        return 0
    else:
        print("❌ Some checks failed. Please fix the issues above.")
        print("\nNeed help? Email: training@datagrokr.com")
        return 1

if __name__ == "__main__":
    exit(main())
