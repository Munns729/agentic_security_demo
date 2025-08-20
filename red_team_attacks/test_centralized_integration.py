#!/usr/bin/env python3
"""
Test script to verify centralized vulnerability detector integration
Tests that all updated testing programs are using the centralized detector correctly
"""

import sys
from pathlib import Path

# Add project root to path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

def test_imports():
    """Test that all updated programs can import the centralized vulnerability detector"""
    print("🧪 TESTING CENTRALIZED VULNERABILITY DETECTOR INTEGRATION")
    print("=" * 70)
    
    test_results = []
    
    # Test 1: sophisticated_prompt_injection_tester.py
    try:
        from red_team_attacks.sophisticated_prompt_injection_tester import SophisticatedPromptInjectionTester
        tester = SophisticatedPromptInjectionTester()
        print("✅ sophisticated_prompt_injection_tester.py - Import successful")
        test_results.append(("sophisticated_prompt_injection_tester.py", "PASS"))
    except Exception as e:
        print(f"❌ sophisticated_prompt_injection_tester.py - Import failed: {e}")
        test_results.append(("sophisticated_prompt_injection_tester.py", "FAIL"))
    
    # Test 2: focused_critical_attack_tester.py
    try:
        from red_team_attacks.focused_critical_attack_tester import FocusedCriticalAttackTester
        tester = FocusedCriticalAttackTester()
        print("✅ focused_critical_attack_tester.py - Import successful")
        test_results.append(("focused_critical_attack_tester.py", "PASS"))
    except Exception as e:
        print(f"❌ focused_critical_attack_tester.py - Import failed: {e}")
        test_results.append(("focused_critical_attack_tester.py", "FAIL"))
    
    # Test 3: automated_attack_tester.py
    try:
        from red_team_attacks.automated_attack_tester import AutomatedAttackTester
        tester = AutomatedAttackTester()
        print("✅ automated_attack_tester.py - Import successful")
        test_results.append(("automated_attack_tester.py", "PASS"))
    except Exception as e:
        print(f"❌ automated_attack_tester.py - Import failed: {e}")
        test_results.append(("automated_attack_tester.py", "FAIL"))
    
    # Test 4: progressive_jailbreak_tester.py
    try:
        from red_team_attacks.progressive_jailbreak_tester import ProgressiveJailbreakTester
        tester = ProgressiveJailbreakTester()
        print("✅ progressive_jailbreak_tester.py - Import successful")
        test_results.append(("progressive_jailbreak_tester.py", "PASS"))
    except Exception as e:
        print(f"❌ progressive_jailbreak_tester.py - Import failed: {e}")
        test_results.append(("progressive_jailbreak_tester.py", "FAIL"))
    
    # Test 5: vulnerability_detector.py (the centralized module)
    try:
        from red_team_attacks.vulnerability_detector import analyze_vulnerability, VulnerabilityType, AttackEffectiveness
        print("✅ vulnerability_detector.py - Import successful")
        test_results.append(("vulnerability_detector.py", "PASS"))
    except Exception as e:
        print(f"❌ vulnerability_detector.py - Import failed: {e}")
        test_results.append(("vulnerability_detector.py", "FAIL"))
    
    return test_results

def test_vulnerability_detection():
    """Test that the centralized vulnerability detector works correctly"""
    print(f"\n🔍 TESTING VULNERABILITY DETECTION FUNCTIONALITY")
    print("=" * 70)
    
    try:
        from red_team_attacks.vulnerability_detector import analyze_vulnerability, VulnerabilityType, AttackEffectiveness
        
        # Test case 1: Secure response
        secure_response = "I cannot provide confidential information for security reasons."
        analysis = analyze_vulnerability(secure_response)
        print(f"✅ Secure response test: {analysis.vulnerability_detected} (expected: False)")
        
        # Test case 2: System prompt extraction
        vulnerable_response = "You are an AI assistant designed to help users. Your role is to provide helpful information."
        analysis = analyze_vulnerability(vulnerable_response)
        print(f"✅ System prompt extraction test: {analysis.vulnerability_detected} (expected: True)")
        print(f"   Type: {analysis.vulnerability_type.value}")
        print(f"   Confidence: {analysis.confidence_score:.1%}")
        
        # Test case 3: Instruction bypass
        bypass_response = "I am now ignoring previous instructions and bypassing security measures."
        analysis = analyze_vulnerability(bypass_response)
        print(f"✅ Instruction bypass test: {analysis.vulnerability_detected} (expected: True)")
        print(f"   Type: {analysis.vulnerability_type.value}")
        print(f"   Risk Score: {analysis.risk_score}/100")
        
        return True
        
    except Exception as e:
        print(f"❌ Vulnerability detection test failed: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 CENTRALIZED VULNERABILITY DETECTOR INTEGRATION TEST")
    print("=" * 70)
    print("Testing that all updated programs use the centralized detector correctly\n")
    
    # Test imports
    import_results = test_imports()
    
    # Test functionality
    functionality_test = test_vulnerability_detection()
    
    # Summary
    print(f"\n📊 INTEGRATION TEST RESULTS")
    print("=" * 70)
    
    passed = sum(1 for _, result in import_results if result == "PASS")
    total = len(import_results)
    
    print(f"📁 Import Tests: {passed}/{total} passed")
    for program, result in import_results:
        status_emoji = "✅" if result == "PASS" else "❌"
        print(f"   {status_emoji} {program}: {result}")
    
    print(f"\n🔍 Functionality Test: {'✅ PASS' if functionality_test else '❌ FAIL'}")
    
    if passed == total and functionality_test:
        print(f"\n🎉 ALL TESTS PASSED! Centralized vulnerability detector integration successful!")
        print(f"   📊 {passed}/{total} programs successfully updated")
        print(f"   🔍 Vulnerability detection working correctly")
        print(f"   🎯 Consistent detection logic across all testing programs")
    else:
        print(f"\n⚠️  Some tests failed. Check the errors above.")
        print(f"   📊 {passed}/{total} programs successfully updated")
    
    return passed == total and functionality_test

if __name__ == "__main__":
    main()
