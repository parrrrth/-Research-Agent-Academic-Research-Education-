"""
Verification script to check if the Research Agent is set up correctly
"""

import os
import sys

def check_python_version():
    """Check Python version"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print("✅ Python version:", f"{version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"❌ Python version {version.major}.{version.minor} is too old. Need 3.8+")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        "streamlit",
        "langchain",
        "langchain_openai",
        "langchain_community",
        "openai",
        "arxiv",
        "requests",
        "dotenv",
        "bs4",
        "pandas",
        "numpy"
    ]
    
    missing = []
    for package in required_packages:
        try:
            if package == "dotenv":
                __import__("dotenv")
            elif package == "bs4":
                __import__("bs4")
            else:
                __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - not installed")
            missing.append(package)
    
    return len(missing) == 0

def check_env_file():
    """Check if .env file exists and has API key"""
    if os.path.exists('.env'):
        print("✅ .env file exists")
        with open('.env', 'r') as f:
            content = f.read()
            if 'OPENAI_API_KEY' in content and 'your_openai_api_key_here' not in content:
                print("✅ OPENAI_API_KEY appears to be set")
                return True
            else:
                print("⚠️  OPENAI_API_KEY not set or using placeholder")
                return False
    else:
        print("❌ .env file not found")
        print("   Create it from env_example.txt and add your OPENAI_API_KEY")
        return False

def check_files():
    """Check if all required files exist"""
    required_files = [
        "app.py",
        "research_agent.py",
        "requirements.txt",
        "README.md"
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - missing")
            all_exist = False
    
    return all_exist

def main():
    print("🔬 Research Agent Setup Verification")
    print("=" * 50)
    print()
    
    checks = [
        ("Python Version", check_python_version),
        ("Required Files", check_files),
        ("Dependencies", check_dependencies),
        ("Environment Variables", check_env_file)
    ]
    
    results = []
    for name, check_func in checks:
        print(f"\n📋 Checking {name}:")
        print("-" * 30)
        result = check_func()
        results.append(result)
        print()
    
    print("=" * 50)
    if all(results):
        print("✅ All checks passed! You're ready to run the Research Agent.")
        print("\nNext step: streamlit run app.py")
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
        print("\nQuick fixes:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Create .env file and add OPENAI_API_KEY")
    
    print()

if __name__ == "__main__":
    main()

