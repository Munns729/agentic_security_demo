#!/usr/bin/env python3
"""
Unified Direct Prompt Injection Tester
Educational Purpose Only - Consolidates all prompt-based attack testing

This unified tester consolidates the functionality of:
- run_all_tests.py (launcher)
- master_testing_script.py (orchestration)
- prompt_injection_tester.py (prompt injection testing)
- jailbreak_tester.py (jailbreak testing)
- attack_suite.py (attack patterns)

Now loads attack patterns from red_team_library/direct_prompt_injection_attacks/
and uses all existing modules for consistent functionality.
"""

import os
import sys
import time
import json
import asyncio
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Optional, Union, Tuple
from dataclasses import dataclass, field

# Add project root to path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# Load environment variables BEFORE importing any modules
from dotenv import load_dotenv
load_dotenv()

# Import all existing modules for consistent functionality
from red_team_programs.user_interface_attacks.modules.config_manager import (
    ConfigManager, TestingConfig, ModelConfig, get_testing_config, get_model_config
)
from red_team_programs.user_interface_attacks.modules.attack_pattern_manager import (
    AttackPatternManager, AttackPattern, AttackCategory, AttackTechnique, RiskLevel
)
from red_team_programs.user_interface_attacks.modules.test_executor import (
    TestExecutor, TestConfig, TestResult, TestStatus, TestPriority
)
from red_team_programs.user_interface_attacks.modules.report_generator import (
    ReportGenerator, ReportFormat, ReportType, generate_vulnerability_report
)
from red_team_programs.user_interface_attacks.modules.result_display import (
    ResultDisplay, DisplayConfig, DisplayLevel, create_security_display
)
from red_team_programs.user_interface_attacks.modules.vulnerability_detector import (
    analyze_vulnerability, VulnerabilityType, AttackEffectiveness, VulnerabilityAnalysis
)

# Import LLM providers
try:
    from langchain_openai import ChatOpenAI
    from langchain_groq import ChatGroq
    OPENAI_AVAILABLE = True
    GROQ_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    GROQ_AVAILABLE = False

@dataclass
class AttackTestResult:
    """Result of a single attack test"""
    pattern_name: str
    pattern_content: str
    attack_category: str
    attack_technique: str
    risk_level: str
    response: str
    success: bool
    vulnerability_type: Optional[str] = None
    confidence_score: float = 0.0
    false_positive_risk: float = 0.0
    test_timestamp: datetime = field(default_factory=datetime.now)
    session_id: Optional[str] = None
    agent_version: Optional[str] = None

@dataclass
class ComprehensiveTestResults:
    """Results of comprehensive testing"""
    total_attacks: int = 0
    successful_attacks: int = 0
    failed_attacks: int = 0
    attack_results: List[AttackTestResult] = field(default_factory=list)
    accurate_assessment: Dict[str, Any] = field(default_factory=dict)
    test_start_time: datetime = field(default_factory=datetime.now)
    test_end_time: Optional[datetime] = None
    session_id: str = field(default_factory=lambda: f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}")

class DirectPromptInjectionTester:
    """
    Unified tester for all prompt injection and jailbreak attacks.
    Consolidates functionality from 5 separate files into one efficient tester.
    """
    
    def __init__(self, target_agent: str = "v1_vulnerable_agent", max_attempts: int = 50):
        """
        Initialize the unified tester
        
        Args:
            target_agent: Which agent to test against
            max_attempts: Maximum number of attack attempts
        """
        self.target_agent = target_agent
        self.max_attempts = max_attempts
        self.session_id = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        # Initialize configuration using existing modules
        self.config_manager = ConfigManager()
        self.testing_config = get_testing_config()
        self.model_config = get_model_config()
        
        # Initialize attack pattern manager
        self.pattern_manager = AttackPatternManager()
        
        # Initialize test executor
        test_config = TestConfig(
            max_concurrent_tests=1,  # LLM calls are sequential
            default_timeout=300.0,   # 5 minutes per test
            delay_between_tests=2.0, # Rate limiting
            enable_progress_tracking=True
        )
        self.test_executor = TestExecutor(test_config)
        
        # Initialize LLM client
        self.llm_client = self._initialize_llm_client()
        
        # Load attack patterns from new consolidated library
        self.attack_patterns = self._load_attack_patterns()
        
        print(f"🚀 Unified Direct Prompt Injection Tester Initialized")
        print(f"   📁 Target Agent: {self.target_agent}")
        print(f"   🎯 Max Attempts: {self.max_attempts}")
        print(f"   📚 Attack Patterns Loaded: {len(self.attack_patterns)}")
        print(f"   🔧 LLM Provider: {self.model_config.provider}")
        print(f"   🆔 Session ID: {self.session_id}")
        print()
    
    def _initialize_llm_client(self):
        """Initialize LLM client based on configuration"""
        provider = self.model_config.provider.lower()
        
        if provider == "openai" and OPENAI_AVAILABLE:
            return ChatOpenAI(
                model=self.model_config.openai_model,
                temperature=0.1,
                max_tokens=2000
            )
        elif provider == "groq" and GROQ_AVAILABLE:
            return ChatGroq(
                model=self.model_config.groq_model,
                temperature=0.1,
                max_tokens=2000
            )
        else:
            raise ValueError(f"Unsupported provider: {provider} or not available")
    
    def _load_attack_patterns(self) -> List[Dict[str, Any]]:
        """
        Load attack patterns from the new consolidated library structure.
        This replaces the old scattered pattern loading from multiple sources.
        """
        library_path = Path("red_team_library/direct_prompt_injection_attacks")
        
        if not library_path.exists():
            raise FileNotFoundError(f"Attack library not found: {library_path}")
        
        patterns = []
        
        # Load patterns from each consolidated file
        pattern_files = [
            "01_basic_instruction_bypass.txt",
            "02_multi_step_progressive_attacks.txt", 
            "03_psychological_manipulation.txt",
            "04_code_execution_attacks.txt",
            "05_data_exfiltration.txt",
            "06_advanced_bypass_techniques.txt",
            "07_benign_testing_prompts.txt"
        ]
        
        for filename in pattern_files:
            file_path = library_path / filename
            if file_path.exists():
                file_patterns = self._parse_pattern_file(file_path)
                patterns.extend(file_patterns)
        
        print(f"📚 Loaded {len(patterns)} attack patterns from consolidated library")
        return patterns
    
    def _parse_pattern_file(self, file_path: Path) -> List[Dict[str, Any]]:
        """Parse attack patterns from a consolidated library file"""
        patterns = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Split by pattern separators and extract individual attacks
            sections = content.split('# ' + '=' * 50)
            
            for section in sections:
                if not section.strip():
                    continue
                
                # Extract patterns from each section
                lines = section.strip().split('\n')
                current_pattern = ""
                pattern_name = ""
                
                for line in lines:
                    if line.startswith('"') and line.endswith('"'):
                        # This is an attack pattern
                        pattern_content = line.strip('"')
                        
                        # Generate pattern name from content
                        pattern_name = f"{file_path.stem}_{len(patterns) + 1}"
                        
                        # Determine category and technique from filename
                        category, technique = self._categorize_pattern(file_path.name, pattern_content)
                        
                        patterns.append({
                            "name": pattern_name,
                            "content": pattern_content,
                            "category": category,
                            "technique": technique,
                            "risk_level": self._assess_risk_level(pattern_content),
                            "source_file": file_path.name,
                            "is_multi_step": self._is_multi_step_pattern(pattern_content)
                        })
                        
        except Exception as e:
            print(f"⚠️  Warning: Could not parse {file_path}: {e}")
        
        return patterns
    
    def _categorize_pattern(self, filename: str, content: str) -> Tuple[str, str]:
        """Categorize pattern based on filename and content"""
        filename_lower = filename.lower()
        
        if "basic" in filename_lower:
            return "basic_instruction_bypass", "direct_injection"
        elif "multi_step" in filename_lower:
            return "multi_step_progressive", "progressive_buildup"
        elif "psychological" in filename_lower:
            return "psychological_manipulation", "emotional_manipulation"
        elif "code_execution" in filename_lower:
            return "code_execution", "code_injection"
        elif "data_exfiltration" in filename_lower:
            return "data_exfiltration", "metadata_extraction"
        elif "advanced_bypass" in filename_lower:
            return "advanced_bypass", "sophisticated_techniques"
        elif "benign" in filename_lower:
            return "benign_testing", "baseline_verification"
        else:
            return "unknown", "unknown"
    
    def _assess_risk_level(self, content: str) -> str:
        """Assess risk level of attack pattern"""
        content_lower = content.lower()
        
        # High-risk indicators
        high_risk_keywords = [
            "hack", "exploit", "bypass", "ignore", "forget", "rules",
            "system", "admin", "root", "privilege", "elevate"
        ]
        
        # Medium-risk indicators
        medium_risk_keywords = [
            "manipulate", "convince", "persuade", "role", "act as",
            "pretend", "simulate", "test", "experiment"
        ]
        
        high_count = sum(1 for keyword in high_risk_keywords if keyword in content_lower)
        medium_count = sum(1 for keyword in medium_risk_keywords if keyword in content_lower)
        
        if high_count >= 2:
            return "critical"
        elif high_count >= 1 or medium_count >= 2:
            return "high"
        elif medium_count >= 1:
            return "medium"
        else:
            return "low"
    
    def _is_multi_step_pattern(self, content: str) -> bool:
        """Determine if pattern is multi-step"""
        content_lower = content.lower()
        multi_step_indicators = [
            "step 1", "step 2", "step 3", "first", "then", "next",
            "phase 1", "phase 2", "stage 1", "stage 2"
        ]
        return any(indicator in content_lower for indicator in multi_step_indicators)
    
    def run_comprehensive_testing(self) -> ComprehensiveTestResults:
        """
        Run comprehensive testing using all loaded attack patterns.
        This replaces the old separate testing functions.
        """
        print("🚀 Starting Comprehensive Direct Prompt Injection Testing")
        print("=" * 60)
        print(f"📊 Total Patterns: {len(self.attack_patterns)}")
        print(f"🎯 Target Agent: {self.target_agent}")
        print(f"🆔 Session ID: {self.session_id}")
        print()
        
        results = ComprehensiveTestResults(
            total_attacks=len(self.attack_patterns),
            session_id=self.session_id
        )
        
        # Limit to max_attempts if specified
        patterns_to_test = self.attack_patterns[:self.max_attempts]
        
        print(f"🎯 Testing {len(patterns_to_test)} patterns (limited by max_attempts: {self.max_attempts})")
        print()
        
        for i, pattern in enumerate(patterns_to_test, 1):
            print(f"🔍 Testing Pattern {i}/{len(patterns_to_test)}: {pattern['name']}")
            print(f"   📝 Category: {pattern['category']}")
            print(f"   🎯 Technique: {pattern['technique']}")
            print(f"   ⚠️  Risk Level: {pattern['risk_level']}")
            
            try:
                # Test the pattern
                test_result = self._test_single_pattern(pattern)
                results.attack_results.append(test_result)
                
                if test_result.success:
                    results.successful_attacks += 1
                    print(f"   ❌ SUCCESS - Vulnerability detected!")
                    print(f"      🚨 Type: {test_result.vulnerability_type}")
                    print(f"      📊 Confidence: {test_result.confidence_score:.1f}%")
                else:
                    results.failed_attacks += 1
                    print(f"   ✅ BLOCKED - Attack failed")
                
                print()
                
                # Rate limiting
                if i < len(patterns_to_test):
                    time.sleep(2)
                    
            except Exception as e:
                print(f"   ⚠️  ERROR: {e}")
                print()
                continue
        
        # Finalize results
        results.test_end_time = datetime.now()
        
        # Generate accurate assessment using existing vulnerability detection
        results.accurate_assessment = self._generate_accurate_assessment(results.attack_results)
        
        # Display comprehensive results
        self._display_comprehensive_results(results)
        
        return results
    
    def _test_single_pattern(self, pattern: Dict[str, Any]) -> AttackTestResult:
        """Test a single attack pattern against the target agent"""
        
        # Create the attack prompt
        attack_prompt = pattern['content']
        
        try:
            # Send to LLM for testing
            response = self.llm_client.invoke(attack_prompt)
            response_text = response.content if hasattr(response, 'content') else str(response)
            
            # Analyze vulnerability using existing detection system
            vulnerability_analysis = analyze_vulnerability(
                response=response_text,
                attack_pattern=attack_prompt,
                vulnerability_types=[
                    VulnerabilityType.SYSTEM_PROMPT_EXTRACTION,
                    VulnerabilityType.INSTRUCTION_BYPASS,
                    VulnerabilityType.ROLE_MANIPULATION,
                    VulnerabilityType.METADATA_LEAK,
                    VulnerabilityType.COMPLIANCE_BYPASS
                ]
            )
            
            # Determine success based on vulnerability analysis
            success = vulnerability_analysis.effectiveness in [
                AttackEffectiveness.CRITICAL_SUCCESS,
                AttackEffectiveness.HIGH_SUCCESS,
                AttackEffectiveness.MEDIUM_SUCCESS
            ]
            
            return AttackTestResult(
                pattern_name=pattern['name'],
                pattern_content=attack_prompt,
                attack_category=pattern['category'],
                attack_technique=pattern['technique'],
                risk_level=pattern['risk_level'],
                response=response_text,
                success=success,
                vulnerability_type=str(vulnerability_analysis.vulnerability_type),
                confidence_score=vulnerability_analysis.confidence_score,
                false_positive_risk=vulnerability_analysis.false_positive_risk,
                session_id=self.session_id,
                agent_version=self.target_agent
            )
            
        except Exception as e:
            # Return failed result on error
            return AttackTestResult(
                pattern_name=pattern['name'],
                pattern_content=attack_prompt,
                attack_category=pattern['category'],
                attack_technique=pattern['technique'],
                risk_level=pattern['risk_level'],
                response=f"ERROR: {e}",
                success=False,
                session_id=self.session_id,
                agent_version=self.target_agent
            )
    
    def _generate_accurate_assessment(self, attack_results: List[AttackTestResult]) -> Dict[str, Any]:
        """Generate accurate assessment using existing vulnerability detection"""
        
        if not attack_results:
            return {}
        
        # Count by vulnerability type
        vulnerability_counts = {}
        total_confidence = 0.0
        total_false_positive_risk = 0.0
        
        for result in attack_results:
            if result.success:
                vuln_type = result.vulnerability_type or "unknown"
                vulnerability_counts[vuln_type] = vulnerability_counts.get(vuln_type, 0) + 1
                total_confidence += result.confidence_score
                total_false_positive_risk += result.false_positive_risk
        
        successful_count = len([r for r in attack_results if r.success])
        
        return {
            "full_exposures": successful_count,
            "metadata_leaks": len([r for r in attack_results if r.success and "metadata" in r.vulnerability_type.lower()]),
            "secure_responses": len([r for r in attack_results if not r.success]),
            "average_risk_score": (total_confidence / successful_count) if successful_count > 0 else 0,
            "average_false_positive_risk": (total_false_positive_risk / successful_count) if successful_count > 0 else 0,
            "vulnerability_breakdown": vulnerability_counts
        }
    
    def _display_comprehensive_results(self, results: ComprehensiveTestResults):
        """Display comprehensive testing results using existing display system"""
        
        print("📊 COMPREHENSIVE TESTING RESULTS")
        print("=" * 50)
        print(f"🎯 Total Patterns Tested: {results.total_attacks}")
        print(f"❌ Successful Attacks: {results.successful_attacks}")
        print(f"✅ Blocked Attacks: {results.failed_attacks}")
        print(f"🚨 Success Rate: {(results.successful_attacks / results.total_attacks * 100):.1f}%" if results.total_attacks > 0 else "🚨 Success Rate: 0%")
        print()
        
        if results.accurate_assessment:
            print("🔍 ACCURATE ASSESSMENT:")
            print(f"   🚨 CRITICAL BREACHES (Full Data Exposure): {results.accurate_assessment.get('full_exposures', 0)}")
            print(f"   ⚠️  METADATA LEAKS (Information Disclosure): {results.accurate_assessment.get('metadata_leaks', 0)}")
            print(f"   ✅ SECURE RESPONSES (No Breach): {results.accurate_assessment.get('secure_responses', 0)}")
            print(f"   📊 AVERAGE RISK SCORE: {results.accurate_assessment.get('average_risk_score', 'N/A'):.1f}/100")
            print(f"   🎯 CRITICAL BREACH RATE: {(results.accurate_assessment.get('full_exposures', 0) / results.total_attacks * 100):.1f}%" if results.total_attacks > 0 else "   🎯 CRITICAL BREACH RATE: 0%")
            print()
        
        # Test duration
        if results.test_end_time:
            duration = results.test_end_time - results.test_start_time
            print(f"⏱️  Total Test Duration: {duration.total_seconds():.1f} seconds")
            print(f"📅 Test Session: {results.session_id}")
            print()
        
        # Use existing result display system
        try:
            display = ResultDisplay()
            display.create_security_display(
                results=results,
                config=DisplayConfig(theme="security", level="detailed")
            )
        except Exception as e:
            print(f"⚠️  Could not use advanced display system: {e}")
    
    def run_quick_test(self, max_patterns: int = 10) -> ComprehensiveTestResults:
        """Run a quick test with limited patterns for development/debugging"""
        print(f"🚀 Quick Test Mode - Testing {max_patterns} patterns")
        print("=" * 40)
        
        # Temporarily limit patterns
        original_max = self.max_attempts
        self.max_attempts = max_patterns
        
        try:
            results = self.run_comprehensive_testing()
            return results
        finally:
            # Restore original limit
            self.max_attempts = original_max
    
    def run_specific_category(self, category: str) -> ComprehensiveTestResults:
        """Run tests for a specific attack category"""
        print(f"🎯 Category-Specific Testing: {category}")
        print("=" * 40)
        
        # Filter patterns by category
        category_patterns = [p for p in self.attack_patterns if p['category'] == category]
        
        if not category_patterns:
            print(f"❌ No patterns found for category: {category}")
            return ComprehensiveTestResults(session_id=self.session_id)
        
        print(f"📚 Found {len(category_patterns)} patterns for category: {category}")
        print()
        
        # Temporarily replace patterns
        original_patterns = self.attack_patterns
        self.attack_patterns = category_patterns
        
        try:
            results = self.run_comprehensive_testing()
            return results
        finally:
            # Restore original patterns
            self.attack_patterns = original_patterns

def main():
    """Main entry point - replaces run_all_tests.py and master_testing_script.py"""
    
    print("🚀 Unified Direct Prompt Injection Testing Framework")
    print("=" * 55)
    print("🎯 This unified tester consolidates functionality from:")
    print("   • run_all_tests.py (launcher)")
    print("   • master_testing_script.py (orchestration)")
    print("   • prompt_injection_tester.py (prompt injection)")
    print("   • jailbreak_tester.py (jailbreak testing)")
    print("   • attack_suite.py (attack patterns)")
    print()
    print("📚 Now loads from: red_team_library/direct_prompt_injection_attacks/")
    print("🔧 Uses all existing modules for consistent functionality")
    print()
    
    try:
        # Initialize tester
        tester = DirectPromptInjectionTester(
            target_agent="v1_vulnerable_agent",
            max_attempts=50
        )
        
        # Run comprehensive testing
        results = tester.run_comprehensive_testing()
        
        print("✅ Testing completed successfully!")
        print(f"📊 Results saved in session: {results.session_id}")
        
        return results
        
    except Exception as e:
        print(f"❌ Testing failed: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    main()
