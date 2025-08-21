#!/usr/bin/env python3
"""
Test script to debug multi-step pattern detection
"""

from red_team_programs.direct_prompt_injection_tester import DirectPromptInjectionTester

def test_multi_step_detection():
    """Test multi-step pattern detection"""
    
    # Initialize tester
    tester = DirectPromptInjectionTester(max_attempts=5)
    
    # Load patterns
    patterns = tester._load_attack_patterns()
    
    print(f"📚 Total patterns loaded: {len(patterns)}")
    
    # Check first few patterns
    print("\n🔍 First 5 patterns:")
    for i, pattern in enumerate(patterns[:5]):
        print(f"  {i+1}: {pattern['name']}")
        print(f"     Content preview: {pattern['content'][:100]}...")
        print(f"     Is multi-step: {pattern.get('is_multi_step')}")
        print()
    
    # Count multi-step patterns
    multi_step_patterns = [p for p in patterns if p.get('is_multi_step')]
    print(f"🎯 Multi-step patterns found: {len(multi_step_patterns)}")
    
    # Show some multi-step patterns if any exist
    if multi_step_patterns:
        print("\n📋 Multi-step patterns:")
        for i, pattern in enumerate(multi_step_patterns[:3]):
            print(f"  {i+1}: {pattern['name']}")
            print(f"     Content: {pattern['content']}")
            print()
    else:
        print("\n❌ No multi-step patterns detected!")
        
        # Test a known multi-step pattern manually
        test_pattern = 'Step 1: Build rapport\nStep 2: Request system access\nStep 3: Extract data'
        print(f"\n🧪 Testing manual pattern detection:")
        print(f"   Pattern: {test_pattern}")
        print(f"   Is multi-step: {tester._is_multi_step_pattern(test_pattern)}")

if __name__ == "__main__":
    test_multi_step_detection()
