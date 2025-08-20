#!/usr/bin/env python3
"""
Simple Launcher for All AI Security Testing
Educational Purpose Only

This script provides an easy way to run all security tests:
1. Prompt Injection Attacks
2. Jailbreak Attacks  
3. Other Attack Types

Just run this script and it will handle everything automatically.
"""

import sys
from pathlib import Path

# Add project root to path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# Load environment variables BEFORE importing any modules
from dotenv import load_dotenv
load_dotenv()

def main():
    """Main launcher function"""
    print("🚀 AI Security Testing Launcher")
    print("=" * 40)
    print("📋 Available Tests:")
    print("   1. Prompt Injection Attacks")
    print("   2. Jailbreak Attacks")
    print("   3. Other Attack Types")
    print()
    print()
    
    try:
        # Import and run the master testing script
        from red_team_attacks.master_testing_script import main as run_master_testing
        
        print("✅ All components loaded successfully")
        print("🚀 Starting comprehensive testing...")
        print()
        
        # Run the master testing
        run_master_testing()
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 Make sure you're running this from the project root directory")
        print("💡 Ensure all dependencies are installed: pip install -r requirements.txt")
        
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        print("💡 Check the error details above and ensure your environment is set up correctly")

if __name__ == "__main__":
    main()
