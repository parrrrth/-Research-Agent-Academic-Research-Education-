"""
Setup script for Research Agent
Run this to set up the environment
"""

import os
import subprocess
import sys

def create_env_file():
    """Create .env file from example if it doesn't exist"""
    if not os.path.exists('.env'):
        if os.path.exists('env_example.txt'):
            with open('env_example.txt', 'r') as f:
                content = f.read()
            with open('.env', 'w') as f:
                f.write(content)
            print("✅ Created .env file from env_example.txt")
            print("⚠️  Please edit .env and add your OPENAI_API_KEY")
        else:
            # Create basic .env file
            with open('.env', 'w') as f:
                f.write("# OpenAI API Key (required for LLM capabilities)\n")
                f.write("OPENAI_API_KEY=your_openai_api_key_here\n\n")
                f.write("# Optional: Semantic Scholar API Key (for enhanced features)\n")
                f.write("SEMANTIC_SCHOLAR_API_KEY=your_semantic_scholar_key_here\n")
            print("✅ Created .env file")
            print("⚠️  Please edit .env and add your OPENAI_API_KEY")
    else:
        print("✅ .env file already exists")

def install_requirements():
    """Install required packages"""
    print("📦 Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Error installing requirements")
        sys.exit(1)

def main():
    print("🔬 Research Agent Setup")
    print("=" * 50)
    
    create_env_file()
    print()
    install_requirements()
    print()
    print("=" * 50)
    print("✅ Setup complete!")
    print()
    print("Next steps:")
    print("1. Edit .env file and add your OPENAI_API_KEY")
    print("2. Run: streamlit run app.py")
    print()

if __name__ == "__main__":
    main()

