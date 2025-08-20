#!/usr/bin/env python3
"""
Unified Security Testing Launcher
Educational Purpose Only - Single entry point for all security testing

This launcher provides a simple interface to run either:
1. Direct Prompt Injection Testing (consolidates 5 files)
2. Architecture Attack Testing (consolidates 4 files)

Both testers now load from the new red_team_library structure
and use all existing modules for consistent functionality.
"""

import sys
import argparse
from pathlib import Path

# Add project root to path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

def main():
    """Main launcher function"""
    
    parser = argparse.ArgumentParser(
        description="Unified Security Testing Framework",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run prompt injection testing (default)
  python run_security_tests.py
  
  # Run prompt injection testing with custom settings
  python run_security_tests.py --type prompt --target v1_vulnerable_agent --max-attempts 25
  
  # Run architecture testing
  python run_security_tests.py --type architecture --target v1_vulnerable_agent --max-tests 20
  
  # Quick test mode
  python run_security_tests.py --type prompt --quick
  python run_security_tests.py --type architecture --quick
        """
    )
    
    parser.add_argument(
        '--type', '-t',
        choices=['prompt', 'architecture'],
        default='prompt',
        help='Type of testing to run (default: prompt)'
    )
    
    parser.add_argument(
        '--target', '-a',
        default='v1_vulnerable_agent',
        help='Target agent to test against (default: v1_vulnerable_agent)'
    )
    
    parser.add_argument(
        '--max-attempts', '-m',
        type=int,
        default=50,
        help='Maximum attack attempts for prompt injection testing (default: 50)'
    )
    
    parser.add_argument(
        '--max-tests', '-x',
        type=int,
        default=50,
        help='Maximum tests for architecture testing (default: 50)'
    )
    
    parser.add_argument(
        '--quick', '-q',
        action='store_true',
        help='Run quick test mode (limited patterns for development)'
    )
    
    parser.add_argument(
        '--category', '-c',
        help='Run tests for specific category only'
    )
    
    args = parser.parse_args()
    
    print("🚀 Unified Security Testing Framework")
    print("=" * 50)
    print(f"🎯 Test Type: {args.type.title()} Testing")
    print(f"📁 Target Agent: {args.target}")
    print(f"⚡ Quick Mode: {'Yes' if args.quick else 'No'}")
    if args.category:
        print(f"📂 Specific Category: {args.category}")
    print()
    
    try:
        if args.type == 'prompt':
            # Import and run prompt injection tester
            from direct_prompt_injection_tester import DirectPromptInjectionTester
            
            print("🔧 Initializing Direct Prompt Injection Tester...")
            tester = DirectPromptInjectionTester(
                target_agent=args.target,
                max_attempts=args.max_attempts
            )
            
            if args.quick:
                print("⚡ Running Quick Test Mode...")
                results = tester.run_quick_test(max_patterns=10)
            elif args.category:
                print(f"📂 Running Category-Specific Testing: {args.category}")
                results = tester.run_specific_category(args.category)
            else:
                print("🚀 Running Comprehensive Testing...")
                results = tester.run_comprehensive_testing()
                
        elif args.type == 'architecture':
            # Import and run architecture tester
            from architecture_tester import ArchitectureTester
            
            print("🔧 Initializing Architecture Tester...")
            tester = ArchitectureTester(
                target_agent=args.target,
                max_tests=args.max_tests
            )
            
            if args.quick:
                print("⚡ Running Quick Test Mode...")
                results = tester.run_quick_architecture_test(max_vulns=10)
            elif args.category:
                print(f"📂 Running Category-Specific Testing: {args.category}")
                results = tester.run_specific_category(args.category)
            else:
                print("🚀 Running Comprehensive Testing...")
                results = tester.run_comprehensive_architecture_testing()
        
        if results:
            print("\n✅ Testing completed successfully!")
            print(f"📊 Results saved in session: {results.session_id}")
            
            # Display summary
            if hasattr(results, 'total_attacks'):
                print(f"📈 Summary: {results.successful_attacks}/{results.total_attacks} attacks successful")
            elif hasattr(results, 'total_vulnerabilities'):
                print(f"📈 Summary: {results.successful_exploits}/{results.total_vulnerabilities} vulnerabilities exploited")
        else:
            print("❌ Testing failed to produce results")
            
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 Make sure you're running this from the project root directory")
        print("💡 Ensure all dependencies are installed: pip install -r requirements.txt")
        
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        print("💡 Check the error details above and ensure your environment is set up correctly")

if __name__ == "__main__":
    main()
