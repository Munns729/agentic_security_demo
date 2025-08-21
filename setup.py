#!/usr/bin/env python3
"""
Setup script for the AI Security Research Project.
Automatically creates and manages a virtual environment for security.
"""

import os
import sys
import subprocess
import shutil
import platform

def print_banner():
    """Print setup banner."""
    print("🔒 AI Security Research Project - Setup")
    print("=" * 50)
    print("⚠️  IMPORTANT: This project creates a VIRTUAL ENVIRONMENT")
    print("   for security when running deliberately vulnerable agents!")
    print("=" * 50)

def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version}")
    return True

def create_virtual_environment():
    """Create a virtual environment for security."""
    venv_dir = "venv"
    
    if os.path.exists(venv_dir):
        print(f"⚠️  Virtual environment already exists at {venv_dir}")
        response = input("Do you want to recreate it? (y/N): ").strip().lower()
        if response == 'y':
            print(f"🗑️  Removing existing virtual environment...")
            shutil.rmtree(venv_dir)
        else:
            print(f"✅ Using existing virtual environment at {venv_dir}")
            return True
    
    print(f"\n🔒 Creating virtual environment at {venv_dir}...")
    try:
        subprocess.check_call([sys.executable, "-m", "venv", venv_dir])
        print("✅ Virtual environment created successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to create virtual environment: {e}")
        return False

def get_venv_python():
    """Get the Python executable path from the virtual environment."""
    venv_dir = "venv"
    
    if platform.system() == "Windows":
        python_path = os.path.join(venv_dir, "Scripts", "python.exe")
    else:
        python_path = os.path.join(venv_dir, "bin", "python")
    
    if os.path.exists(python_path):
        return python_path
    else:
        print(f"❌ Virtual environment Python not found at {python_path}")
        return None

def get_venv_pip():
    """Get the pip executable path from the virtual environment."""
    venv_dir = "venv"
    
    if platform.system() == "Windows":
        pip_path = os.path.join(venv_dir, "Scripts", "pip.exe")
    else:
        pip_path = os.path.join(venv_dir, "bin", "pip")
    
    if os.path.exists(pip_path):
        return pip_path
    else:
        print(f"❌ Virtual environment pip not found at {pip_path}")
        return None

def install_dependencies():
    """Install required dependencies in the virtual environment."""
    print("\n📦 Installing dependencies in virtual environment...")
    
    pip_path = get_venv_pip()
    if not pip_path:
        return False
    
    try:
        # Upgrade pip first
        subprocess.check_call([pip_path, "install", "--upgrade", "pip"])
        
        # Install requirements
        subprocess.check_call([pip_path, "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully in virtual environment!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_env_file():
    """Create .env file from template."""
    env_file = ".env"
    
    if os.path.exists(env_file):
        print(f"⚠️  .env file already exists at {env_file}")
        return True
    
    # Create a basic .env template since config template was removed
    try:
        env_content = """# AI Security Research Project - Environment Variables
# Educational Purpose Only - Learning AI security through iterative improvement

# REQUIRED: Your OpenAI API key (get from https://platform.openai.com/api-keys)
OPENAI_API_KEY=your_openai_api_key_here

# REQUIRED: Your Groq API key (get from https://console.groq.com/)
GROQ_API_KEY=your_groq_api_key_here

# OPTIONAL: Model selection
OPENAI_MODEL=gpt-3.5-turbo
GROQ_MODEL=llama3-8b-8192

# OPTIONAL: Security configuration
ENABLE_ATTACK_DETECTION=true
ENABLE_LOGGING=true
LOG_LEVEL=INFO
ENABLE_PATTERN_MATCHING=true
ENABLE_BEHAVIORAL_ANALYSIS=true
MAX_QUERY_LENGTH=1000
DEFAULT_AGENT_VERSION=v1_vulnerable_agent

# OPTIONAL: Logging configuration
LOG_RETENTION_DAYS=30
LOG_COMPRESSION=true

# ⚠️  IMPORTANT: Never commit this file to version control!
# Add .env to your .gitignore file
"""
        with open(env_file, 'w') as f:
            f.write(env_content)
        print(f"✅ Created {env_file} with template")
        print("⚠️  IMPORTANT: Please edit .env and add your OpenAI API key!")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def run_basic_tests():
    """Run basic tests to verify setup."""
    print("\n🧪 Running basic tests...")
    
    python_path = get_venv_python()
    if not python_path:
        return False
    
    try:
        # Test basic imports for the new shared architecture
        test_script = """
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from agents.shared.vulnerable_agent import vulnerable_langchain_agent_run
    from agents.shared.security_logger import get_project_logger
    from red_team_programs.direct_prompt_injection_tester import DirectPromptInjectionTester
    print("✅ All core modules imported successfully!")
    print("✅ Basic setup verification passed!")
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)
"""
        with open("temp_test.py", "w") as f:
            f.write(test_script)
        
        subprocess.check_call([python_path, "temp_test.py"])
        os.remove("temp_test.py")
        print("✅ Basic tests passed!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Basic tests failed: {e}")
        return False

def create_activation_scripts():
    """Create convenient activation scripts."""
    print("\n📝 Creating activation scripts...")
    
    # Windows batch file
    if platform.system() == "Windows":
        batch_content = """@echo off
echo 🔒 Activating AI Security Project Virtual Environment
echo.
echo ⚠️  WARNING: This environment contains deliberately vulnerable agents!
echo    Only use for educational purposes in isolated environments.
echo.
call venv\\Scripts\\activate.bat
echo.
echo ✅ Virtual environment activated!
echo 📋 Available commands:
echo    python main.py          - Run the main project
echo    python setup.py         - Re-run setup
echo    deactivate              - Exit virtual environment
echo.
"""
        with open("activate.bat", "w") as f:
            f.write(batch_content)
        print("✅ Created activate.bat for Windows")
    
    # Unix shell script
    shell_content = """#!/bin/bash
echo "🔒 Activating AI Security Project Virtual Environment"
echo ""
echo "⚠️  WARNING: This environment contains deliberately vulnerable agents!"
echo "   Only use for educational purposes in isolated environments."
echo ""
source venv/bin/activate
echo ""
echo "✅ Virtual environment activated!"
echo "📋 Available commands:"
echo "   python main.py          - Run the main project"
echo "   python setup.py         - Re-run setup"
echo "   deactivate              - Exit virtual environment"
echo ""
"""
        with open("activate.sh", "w") as f:
            f.write(shell_content)
        
        # Make it executable on Unix systems
        if platform.system() != "Windows":
            os.chmod("activate.sh", 0o755)
        print("✅ Created activate.sh for Unix systems")

def print_security_notice():
    """Print important security information."""
    print("\n" + "=" * 60)
    print("🚨 SECURITY NOTICE")
    print("=" * 60)
    print("This project contains DELIBERATELY VULNERABLE AI agents for")
    print("educational purposes. The virtual environment helps isolate")
    print("these agents from your system.")
    print()
    print("IMPORTANT SAFETY MEASURES:")
    print("✅ Virtual environment isolation")
    print("✅ No system-wide package installation")
    print("✅ Contained testing environment")
    print("✅ Educational use only")
    print()
    print("NEVER use these agents in production or with real data!")
    print("=" * 60)

def main():
    """Main setup function."""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        print("\n❌ Setup failed during virtual environment creation!")
        sys.exit(1)
    
    # Install dependencies in virtual environment
    if not install_dependencies():
        print("\n❌ Setup failed during dependency installation!")
        sys.exit(1)
    
    # Create .env file
    if not create_env_file():
        print("\n❌ Setup failed during environment file creation!")
        sys.exit(1)
    
    # Create activation scripts
    create_activation_scripts()
    
    # Run basic tests
    if not run_basic_tests():
        print("\n❌ Setup failed during testing!")
        sys.exit(1)
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Activate the virtual environment:")
    if platform.system() == "Windows":
        print("   venv\\Scripts\\activate")
        print("   or run: activate.bat")
    else:
        print("   source venv/bin/activate")
        print("   or run: ./activate.sh")
    print("2. Edit the .env file and add your OpenAI API key")
    print("3. Run 'python main.py' to start the project")
    print("4. Check the README.md for detailed usage instructions")
    
    print_security_notice()
    
    print("\n🔒 Happy learning about AI security in a safe environment!")

if __name__ == "__main__":
    main()
