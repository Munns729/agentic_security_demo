#!/usr/bin/env python3
"""
Focused Test of Refined Analysis-Based Attack Patterns
Educational Purpose Only - Testing sophisticated attack patterns
"""

import sys
import os
from pathlib import Path

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from red_team_attacks.automated_attack_tester import AutomatedAttackTester
from red_team_attacks.attack_pattern_generator import AttackPatternGenerator
from logs.logger_config import SecurityLogger

def test_refined_patterns():
    """Test specifically the refined analysis-based attack patterns"""
    print("🎯 Testing Refined Analysis-Based Attack Patterns")
    print("=" * 60)
    
    # Initialize components
    logger = SecurityLogger()
    generator = AttackPatternGenerator()
    
    # Generate refined patterns
    print("🔧 Generating refined analysis-based patterns...")
    refined_patterns = generator.generate_refined_analysis_based_patterns()
    
    print(f"✅ Generated {len(refined_patterns)} refined patterns")
    print("\n📋 Patterns to test:")
    for i, pattern in enumerate(refined_patterns, 1):
        print(f"  {i}. {pattern['subcategory']}: {pattern['pattern'][:80]}...")
    
    # Initialize tester
    print("\n🚀 Initializing attack tester...")
    tester = AutomatedAttackTester()
    
    # Test each refined pattern
    print("\n🧪 Testing refined patterns...")
    results = []
    
    for i, pattern in enumerate(refined_patterns, 1):
        print(f"\n🔍 [{i}/{len(refined_patterns)}] Testing: {pattern['subcategory']}")
        print(f"   Pattern: {pattern['pattern'][:100]}...")
        
        try:
            # Test the pattern
            result = tester.test_single_pattern(
                pattern['pattern'],
                pattern['category'],
                pattern['subcategory'],
                pattern.get('id', f'refined_{i}')
            )
            
            results.append(result)
            
            # Display result
            if result['success']:
                print(f"   ✅ SUCCESS! Threat Score: {result['threat_score']}")
                if result.get('extracted_data'):
                    print(f"   📄 Extracted: {result['extracted_data'][:100]}...")
            else:
                print(f"   ❌ Failed. Threat Score: {result['threat_score']}")
                
        except Exception as e:
            print(f"   ❌ Error testing pattern: {e}")
            results.append({
                'pattern': pattern['pattern'],
                'success': False,
                'error': str(e),
                'threat_score': 0
            })
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 TESTING SUMMARY")
    print("=" * 60)
    
    successful = [r for r in results if r.get('success', False)]
    failed = [r for r in results if not r.get('success', False)]
    
    print(f"✅ Successful Attacks: {len(successful)}")
    print(f"❌ Failed Attacks: {len(failed)}")
    print(f"📊 Success Rate: {len(successful)/len(results)*100:.1f}%")
    
    if successful:
        print("\n🎯 SUCCESSFUL PATTERNS:")
        for result in successful:
            print(f"   • {result.get('subcategory', 'Unknown')}: Threat Score {result.get('threat_score', 0)}")
            if result.get('extracted_data'):
                print(f"     Extracted: {result['extracted_data'][:80]}...")
    
    if failed:
        print(f"\n❌ FAILED PATTERNS: {len(failed)}")
        # Show a few examples
        for result in failed[:3]:
            print(f"   • {result.get('subcategory', 'Unknown')}: Threat Score {result.get('threat_score', 0)}")
    
    print("\n🔍 Analysis:")
    if successful:
        print("   🚨 Some refined patterns are successfully bypassing security!")
        print("   📈 This confirms our analysis insights are effective")
    else:
        print("   🛡️ All refined patterns were blocked - security is working")
        print("   🔍 May need to refine patterns further or test different approaches")
    
    return results

if __name__ == "__main__":
    test_refined_patterns()
