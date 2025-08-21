#!/usr/bin/env python3
"""
Standalone Multi-Step Attack Pattern Parser
Educational Purpose Only - Parses all multi-step attack patterns in the library

This script parses all multi-step attack patterns from the red_team_library
and saves the parsed results to direct_prompt_injection_attacks_parsed/
for use by the main testing framework.

Run this once to process all existing patterns, then incrementally for new ones.
"""

import os
import sys
from pathlib import Path

# Add the modules directory to the path
sys.path.append(str(Path(__file__).parent / "user_interface_attacks" / "modules"))

from multi_step_parser import MultiStepParser
from attack_pattern_manager import AttackPatternManager

def main():
    """Parse all multi-step attack patterns in the library"""
    print("🔍 Multi-Step Attack Pattern Parser")
    print("=" * 50)
    
    # Initialize the parser
    parser = MultiStepParser()
    pattern_manager = AttackPatternManager()
    
    # Load all attack patterns
    print("📚 Loading attack patterns...")
    patterns = pattern_manager.load_all_patterns()
    
    if not patterns:
        print("❌ No patterns found!")
        return
    
    print(f"📖 Found {len(patterns)} total patterns")
    
    # Identify multi-step patterns
    multi_step_patterns = []
    for pattern in patterns:
        if parser.is_multi_step_pattern(pattern['content']):
            multi_step_patterns.append(pattern)
    
    print(f"🎯 Found {len(multi_step_patterns)} multi-step patterns")
    
    if not multi_step_patterns:
        print("ℹ️  No multi-step patterns to parse")
        return
    
    # Parse each multi-step pattern
    print("\n🔄 Parsing multi-step patterns...")
    successful_parses = 0
    failed_parses = 0
    
    for i, pattern in enumerate(multi_step_patterns, 1):
        print(f"\n[{i}/{len(multi_step_patterns)}] Parsing: {pattern['name']}")
        print(f"   Category: {pattern['category']}")
        
        try:
            # Use the caching method to parse and save
            parsed_attack = parser.parse_pattern_with_caching(
                pattern['content'],
                pattern['name'],
                pattern['category']
            )
            
            if parsed_attack:
                print(f"   ✅ Successfully parsed {parsed_attack.total_steps} steps")
                successful_parses += 1
            else:
                print(f"   ❌ Failed to parse")
                failed_parses += 1
                
        except Exception as e:
            print(f"   💥 Error parsing: {e}")
            failed_parses += 1
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 PARSING SUMMARY")
    print(f"Total patterns processed: {len(multi_step_patterns)}")
    print(f"Successfully parsed: {successful_parses}")
    print(f"Failed to parse: {failed_parses}")
    print(f"Success rate: {(successful_parses/len(multi_step_patterns)*100):.1f}%")
    
    if successful_parses > 0:
        cache_dir = parser.cache_dir
        print(f"\n💾 Parsed patterns saved to: {cache_dir}")
        print("   These can now be loaded by the main testing framework")
    
    print("\n🎯 Next steps:")
    print("1. Review the parsed patterns in the cache directory")
    print("2. Run the main testing framework to use the parsed patterns")
    print("3. Re-run this parser only when adding new multi-step patterns")

if __name__ == "__main__":
    main()
