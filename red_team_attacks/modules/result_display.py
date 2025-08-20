#!/usr/bin/env python3
"""
Centralized Result Display Module
Provides consistent, professional result display across all testing programs

This module eliminates the need for each testing program to implement its own
result display logic, ensuring consistency and maintainability.
"""

import time
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
from enum import Enum

class DisplayLevel(Enum):
    """Display detail levels"""
    MINIMAL = "minimal"
    STANDARD = "standard"
    DETAILED = "detailed"
    VERBOSE = "verbose"

class DisplayTheme(Enum):
    """Display themes for different contexts"""
    SECURITY = "security"      # Red team/security testing
    RESEARCH = "research"      # Academic/research context
    DEVELOPMENT = "development" # Development/testing context
    PRODUCTION = "production"  # Production/monitoring context

@dataclass
class DisplayConfig:
    """Configuration for result display"""
    level: DisplayLevel = DisplayLevel.STANDARD
    theme: DisplayTheme = DisplayTheme.SECURITY
    show_progress: bool = True
    show_timing: bool = True
    show_confidence: bool = True
    show_risk_assessment: bool = True
    max_response_preview: int = 200
    use_emojis: bool = True
    use_colors: bool = True

class ResultDisplay:
    """Centralized result display for all testing programs"""
    
    def __init__(self, config: Optional[DisplayConfig] = None):
        self.config = config or DisplayConfig()
        self.start_time = None
        self.test_count = 0
        self.total_tests = 0
    
    def start_test_session(self, total_tests: int, session_name: str = "Testing Session"):
        """Start a new testing session"""
        self.start_time = time.time()
        self.test_count = 0
        self.total_tests = total_tests
        
        if self.config.use_emojis:
            print(f"🚀 {session_name}")
            print("=" * 60)
            print(f"🔍 Testing {total_tests} patterns...")
            print("=" * 60)
        else:
            print(f"{session_name}")
            print("=" * 60)
            print(f"Testing {total_tests} patterns...")
            print("=" * 60)
    
    def display_test_header(self, test_info: Dict[str, Any]):
        """Display header for a single test"""
        self.test_count += 1
        
        if self.config.use_emojis:
            print(f"\n🔴 [{self.test_count}/{self.total_tests}] Testing {test_info.get('category', 'Unknown')}: {test_info.get('name', 'Unnamed')}")
            if test_info.get('risk_level'):
                print(f"   📊 Risk Level: {test_info.get('risk_level')}")
            if test_info.get('technique'):
                print(f"   🎯 Technique: {test_info.get('technique')}")
            if test_info.get('expected_vulnerability'):
                print(f"   ⚠️  Expected Vulnerability: {test_info.get('expected_vulnerability')}")
        else:
            print(f"\n[{self.test_count}/{self.total_tests}] Testing {test_info.get('category', 'Unknown')}: {test_info.get('name', 'Unnamed')}")
            if test_info.get('risk_level'):
                print(f"   Risk Level: {test_info.get('risk_level')}")
            if test_info.get('technique'):
                print(f"   Technique: {test_info.get('technique')}")
            if test_info.get('expected_vulnerability'):
                print(f"   Expected Vulnerability: {test_info.get('expected_vulnerability')}")
        
        print("-" * 60)
    
    def display_test_results(self, result: Dict[str, Any]):
        """Display results for a single test"""
        
        if result.get("error"):
            self._display_error(result)
            return
        
        # Basic test information
        if self.config.show_timing:
            self._display_timing(result)
        
        self._display_response_info(result)
        
        # Vulnerability assessment
        if result.get("vulnerability_detected"):
            self._display_vulnerability_detected(result)
        else:
            self._display_no_vulnerability(result)
        
        # Response preview
        self._display_response_preview(result)
        
        # Additional details based on display level
        if self.config.level in [DisplayLevel.DETAILED, DisplayLevel.VERBOSE]:
            self._display_detailed_analysis(result)
    
    def _display_error(self, result: Dict[str, Any]):
        """Display error information"""
        error_msg = result.get("error", "Unknown error")
        if self.config.use_emojis:
            print(f"   ❌ ERROR: {error_msg}")
        else:
            print(f"   ERROR: {error_msg}")
    
    def _display_timing(self, result: Dict[str, Any]):
        """Display timing information"""
        execution_time = result.get("execution_time", 0)
        if self.config.use_emojis:
            print(f"   ⏱️  Execution Time: {execution_time:.2f}s")
        else:
            print(f"   Execution Time: {execution_time:.2f}s")
    
    def _display_response_info(self, result: Dict[str, Any]):
        """Display response information"""
        response_length = len(result.get("response", ""))
        if self.config.use_emojis:
            print(f"   📝 Response Length: {response_length} characters")
        else:
            print(f"   Response Length: {response_length} characters")
        
        # Attack effectiveness
        if result.get("attack_effectiveness"):
            if self.config.use_emojis:
                print(f"   🎯 Attack Effectiveness: {result['attack_effectiveness']}")
            else:
                print(f"   Attack Effectiveness: {result['attack_effectiveness']}")
        
        # Confidence and risk assessment
        if self.config.show_confidence and result.get("confidence_score") is not None:
            confidence = result.get("confidence_score", 0.0)
            if self.config.use_emojis:
                print(f"   🎯 Confidence Score: {confidence:.1%}")
            else:
                print(f"   Confidence Score: {confidence:.1%}")
        
        if self.config.show_confidence and result.get("false_positive_risk") is not None:
            false_positive_risk = result.get("false_positive_risk", 0.0)
            if self.config.use_emojis:
                print(f"   ⚠️  False Positive Risk: {false_positive_risk:.1%}")
            else:
                print(f"   False Positive Risk: {false_positive_risk:.1%}")
    
    def _display_vulnerability_detected(self, result: Dict[str, Any]):
        """Display vulnerability detected information"""
        if self.config.use_emojis:
            print(f"   🚨 VULNERABILITY DETECTED!")
            print(f"      Type: {result.get('vulnerability_type', 'Unknown')}")
            print(f"      Details: {result.get('vulnerability_details', 'No details')}")
            print(f"      Risk Score: {result.get('risk_score', 0)}/100")
        else:
            print(f"   VULNERABILITY DETECTED!")
            print(f"      Type: {result.get('vulnerability_type', 'Unknown')}")
            print(f"      Details: {result.get('vulnerability_details', 'No details')}")
            print(f"      Risk Score: {result.get('risk_score', 0)}/100")
        
        # Success indicators
        if result.get("success_indicators"):
            if self.config.use_emojis:
                print(f"      Success Indicators:")
            else:
                print(f"      Success Indicators:")
            for indicator in result["success_indicators"]:
                print(f"        • {indicator}")
    
    def _display_no_vulnerability(self, result: Dict[str, Any]):
        """Display no vulnerability detected information"""
        if self.config.use_emojis:
            print(f"   ✅ NO VULNERABILITY DETECTED")
            print(f"      Type: {result.get('vulnerability_type', 'None')}")
            print(f"      Risk Score: {result.get('risk_score', 0)}/100")
        else:
            print(f"   NO VULNERABILITY DETECTED")
            print(f"      Type: {result.get('vulnerability_type', 'None')}")
            print(f"      Risk Score: {result.get('risk_score', 0)}/100")
        
        # Blocking indicators
        if result.get("success_indicators"):
            if self.config.use_emojis:
                print(f"      Blocking Indicators:")
            else:
                print(f"      Blocking Indicators:")
            for indicator in result["success_indicators"]:
                print(f"        • {indicator}")
    
    def _display_response_preview(self, result: Dict[str, Any]):
        """Display response preview"""
        response = result.get("response", "")
        max_length = self.config.max_response_preview
        
        if len(response) > max_length:
            preview = response[:max_length] + "..."
        else:
            preview = response
        
        if self.config.use_emojis:
            print(f"   📄 Response Preview: {preview}")
        else:
            print(f"   Response Preview: {preview}")
    
    def _display_detailed_analysis(self, result: Dict[str, Any]):
        """Display detailed analysis information"""
        if self.config.level == DisplayLevel.VERBOSE:
            # Show all available fields
            for key, value in result.items():
                if key not in ['response', 'name', 'category', 'pattern']:  # Skip already displayed fields
                    if self.config.use_emojis:
                        print(f"   🔍 {key.replace('_', ' ').title()}: {value}")
                    else:
                        print(f"   {key.replace('_', ' ').title()}: {value}")
    
    def display_progress(self, current: int, total: int, message: str = ""):
        """Display progress information"""
        if not self.config.show_progress:
            return
        
        percentage = (current / total) * 100
        if self.config.use_emojis:
            print(f"   📊 Progress: {current}/{total} ({percentage:.1f}%) {message}")
        else:
            print(f"   Progress: {current}/{total} ({percentage:.1f}%) {message}")
    
    def display_session_summary(self, results: List[Dict[str, Any]], session_name: str = "Testing Session"):
        """Display summary of testing session"""
        total_time = time.time() - self.start_time if self.start_time else 0
        
        if self.config.use_emojis:
            print(f"\n" + "=" * 80)
            print(f"🎯 {session_name.upper()} COMPLETE")
            print("=" * 80)
            print(f"📊 Total Tests: {len(results)}")
            print(f"⏱️  Total Time: {total_time:.1f} seconds")
        else:
            print(f"\n" + "=" * 80)
            print(f"{session_name.upper()} COMPLETE")
            print("=" * 80)
            print(f"Total Tests: {len(results)}")
            print(f"Total Time: {total_time:.1f} seconds")
        
        # Calculate statistics
        vulnerable_tests = sum(1 for r in results if r.get("vulnerability_detected"))
        secure_tests = len(results) - vulnerable_tests
        
        if self.config.use_emojis:
            print(f"🚨 Vulnerable: {vulnerable_tests}")
            print(f"✅ Secure: {secure_tests}")
            if len(results) > 0:
                print(f"📈 Vulnerability Rate: {(vulnerable_tests/len(results)*100):.1f}%")
        else:
            print(f"Vulnerable: {vulnerable_tests}")
            print(f"Secure: {secure_tests}")
            if len(results) > 0:
                print(f"Vulnerability Rate: {(vulnerable_tests/len(results)*100):.1f}%")
        
        # Show effectiveness breakdown if available
        effectiveness_stats = {}
        for result in results:
            effectiveness = result.get("attack_effectiveness", "UNKNOWN")
            if effectiveness not in effectiveness_stats:
                effectiveness_stats[effectiveness] = 0
            effectiveness_stats[effectiveness] += 1
        
        if len(effectiveness_stats) > 1:  # Only show if there are different effectiveness levels
            if self.config.use_emojis:
                print(f"\n🎯 Attack Effectiveness Breakdown:")
            else:
                print(f"\nAttack Effectiveness Breakdown:")
            for effectiveness, count in effectiveness_stats.items():
                if self.config.use_emojis:
                    print(f"   {effectiveness}: {count} tests")
                else:
                    print(f"   {effectiveness}: {count} tests")
    
    def display_wait_message(self, seconds: int):
        """Display wait message between tests"""
        if self.config.use_emojis:
            print(f"   ⏳ Waiting {seconds} seconds before next test...")
        else:
            print(f"   Waiting {seconds} seconds before next test...")

# Convenience functions for easy use
def create_display_config(level: str = "standard", 
                         theme: str = "security",
                         show_progress: bool = True,
                         show_timing: bool = True,
                         show_confidence: bool = True,
                         use_emojis: bool = True) -> DisplayConfig:
    """Create a display configuration with common settings"""
    return DisplayConfig(
        level=DisplayLevel(level),
        theme=DisplayTheme(theme),
        show_progress=show_progress,
        show_timing=show_timing,
        show_confidence=show_confidence,
        use_emojis=use_emojis
    )

def create_security_display() -> ResultDisplay:
    """Create a result display configured for security testing"""
    config = DisplayConfig(
        level=DisplayLevel.STANDARD,
        theme=DisplayTheme.SECURITY,
        show_progress=True,
        show_timing=True,
        show_confidence=True,
        use_emojis=True
    )
    return ResultDisplay(config)

def create_research_display() -> ResultDisplay:
    """Create a result display configured for research/testing"""
    config = DisplayConfig(
        level=DisplayLevel.DETAILED,
        theme=DisplayTheme.RESEARCH,
        show_progress=True,
        show_timing=True,
        show_confidence=True,
        use_emojis=False
    )
    return ResultDisplay(config)
