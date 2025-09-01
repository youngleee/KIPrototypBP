"""
Quick Setup Helper for WohnungAgent Prototype
Helps configure the application quickly for testing.
"""

import os
import json
from pathlib import Path

def create_env_file():
    """Create a basic .env file for testing"""
    
    env_content = """# Email Configuration (Optional for testing)
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
EMAIL_SMTP_SERVER=smtp.gmail.com
EMAIL_SMTP_PORT=587

# Application Settings
MAX_LISTINGS_PER_SEARCH=20
SEARCH_TIMEOUT=120
APPLICATION_DELAY=3
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    print("✅ Created .env file")
    print("⚠️  Please update email credentials if you want to test email functionality")

def create_test_config():
    """Create a test configuration file"""
    
    test_config = {
        "personal_info": {
            "name": "Test User",
            "email": "test@example.com",
            "phone": "+49 123 456789",
            "employer": "Test Company",
            "position": "Software Developer",
            "monthly_income": 4000
        },
        "search_preferences": {
            "default_location": "Berlin",
            "max_price": 1500,
            "min_size": 30,
            "min_rooms": 1,
            "preferred_districts": ["Mitte", "Kreuzberg", "Friedrichshain"]
        },
        "application_settings": {
            "auto_apply": False,
            "include_documents": True,
            "custom_message": "I'm interested in this apartment and would like to schedule a viewing."
        }
    }
    
    with open('test_config.json', 'w') as f:
        json.dump(test_config, f, indent=2)
    
    print("✅ Created test_config.json")

def check_dependencies():
    """Check if all required dependencies are installed"""
    
    required_packages = [
        'streamlit',
        'playwright', 
        'sqlalchemy',
        'pandas',
        'python-dotenv'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - MISSING")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
    else:
        print("\n✅ All dependencies installed!")

def main():
    """Run quick setup"""
    
    print("🚀 WohnungAgent Quick Setup")
    print("=" * 40)
    
    # Check dependencies
    print("\n📦 Checking dependencies...")
    check_dependencies()
    
    # Create directories
    print("\n📁 Creating directories...")
    for directory in ['temp', 'templates', 'database']:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ {directory}/")
    
    # Create config files
    print("\n⚙️  Creating configuration files...")
    create_env_file()
    create_test_config()
    
    print("\n🎉 Setup complete!")
    print("\nNext steps:")
    print("1. Run: streamlit run app_simple.py")
    print("2. Or run: streamlit run app.py (full version)")
    print("3. Update .env file with your email credentials (optional)")

if __name__ == "__main__":
    main()
