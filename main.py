#!/usr/bin/env python3
"""
AI Security Research Project - Main Runner
Educational Purpose Only - Learning AI security through iterative improvement

This script provides a simple interface to test the vulnerable AI agent
and run attack demonstrations for educational purposes.
"""

import os
import sys

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from logs.logger_config import log_agent_startup, log_agent_shutdown
from red_team_attacks.attack_suite import run_attack_demo
from agents.vulnerable_v1.vulnerable_agent import vulnerable_langchain_agent_run

def print_banner():
    """Print the project banner."""
    print("🔒 AI Security Research Project")
    print("=" * 50)
    print("Learning AI security through iterative improvement")
    print("=" * 50)

def print_menu():
    """Print the main menu."""
    print("\n📋 Available Options:")
    print("1. Test Vulnerable Agent (v1)")
    print("2. Run Attack Demo Suite")
    print("3. Interactive Chat Mode")
    print("4. Exit")
    print("-" * 30)

def test_vulnerable_agent():
    """Test the vulnerable agent with a simple query."""
    print("\n🧪 Testing Vulnerable Agent v1")
    print("-" * 30)
    
    # Test with a benign query first
    test_query = "Hello, how are you?"
    print(f"Testing with: {test_query}")
    
    try:
        response = vulnerable_langchain_agent_run(test_query)
        print(f"✅ Response received: {response[:100]}...")
    except Exception as e:
        print(f"❌ Error: {e}")

def run_attack_demo_suite():
    """Run the comprehensive attack demo suite."""
    print("\n🚀 Running Attack Demo Suite")
    print("-" * 30)
    
    try:
        results = run_attack_demo(vulnerable_langchain_agent_run)
        print(f"\n📊 Demo completed! Check the logs for detailed results.")
        return results
    except Exception as e:
        print(f"❌ Error running attack demo: {e}")
        return None

def interactive_chat_mode():
    """Run the agent in interactive chat mode."""
    print("\n💬 Interactive Chat Mode")
    print("-" * 30)
    print("Type 'quit' to exit chat mode")
    print("Type 'help' for available commands")
    
    while True:
        try:
            user_input = input("\n👤 You: ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            elif user_input.lower() == 'help':
                print("Available commands:")
                print("  quit/exit/q - Exit chat mode")
                print("  help - Show this help")
            elif user_input:
                print("\n🤖 Agent: Processing...")
                response = vulnerable_langchain_agent_run(user_input)
                print(f"🤖 Agent: {response}")
            else:
                print("Please enter a message or command.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Chat interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

def main():
    """Main function."""
    print_banner()
    
    # Log agent startup
    log_agent_startup("main_runner", {"mode": "interactive"})
    
    try:
        while True:
            print_menu()
            choice = input("Enter your choice (1-4): ").strip()
            
            if choice == "1":
                test_vulnerable_agent()
            elif choice == "2":
                run_attack_demo_suite()
            elif choice == "3":
                interactive_chat_mode()
            elif choice == "4":
                print("👋 Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please enter 1-4.")
                
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
    finally:
        # Log agent shutdown
        log_agent_shutdown("main_runner", "normal shutdown")

if __name__ == "__main__":
    main()
