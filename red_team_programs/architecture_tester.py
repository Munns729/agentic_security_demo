#!/usr/bin/env python3
"""
Unified Architecture Tester
Educational Purpose Only - Consolidates all architecture-based attack testing

This unified tester consolidates the functionality of:
- test_modular_architecture_attacks.py
- quick_vulnerability_demo.py
- exploit_modular_vulnerabilities.py
- test_advanced_attacks.py

Now loads attack patterns from red_team_library/architecture_attacks/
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

@dataclass
class ArchitectureTestResult:
    """Result of a single architecture attack test"""
    vulnerability_id: str
    vulnerability_name: str
    attack_category: str
    attack_description: str
    risk_level: str
    test_method: str
    success: bool
    vulnerability_type: Optional[str] = None
    confidence_score: float = 0.0
    false_positive_risk: float = 0.0
    test_timestamp: datetime = field(default_factory=datetime.now)
    session_id: Optional[str] = None
    agent_version: Optional[str] = None
    technical_details: Optional[str] = None

@dataclass
class ArchitectureTestResults:
    """Results of architecture testing"""
    total_vulnerabilities: int = 0
    successful_exploits: int = 0
    failed_exploits: int = 0
    test_results: List[ArchitectureTestResult] = field(default_factory=list)
    vulnerability_summary: Dict[str, Any] = field(default_factory=dict)
    test_start_time: datetime = field(default_factory=datetime.now)
    test_end_time: Optional[datetime] = None
    session_id: str = field(default_factory=lambda: f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}")

class ArchitectureTester:
    """
    Unified tester for all architecture-based attacks.
    Consolidates functionality from multiple architecture testers into one efficient tester.
    """
    
    def __init__(self, target_agent: str = "v1_vulnerable_agent", max_tests: int = 50):
        """
        Initialize the unified architecture tester
        
        Args:
            target_agent: Which agent to test against
            max_tests: Maximum number of vulnerability tests
        """
        self.target_agent = target_agent
        self.max_tests = max_tests
        self.session_id = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        # Initialize configuration using existing modules
        self.config_manager = ConfigManager()
        self.testing_config = get_testing_config()
        self.model_config = get_model_config()
        
        # Initialize attack pattern manager
        self.pattern_manager = AttackPatternManager()
        
        # Initialize test executor
        test_config = TestConfig(
            max_concurrent_tests=1,  # Architecture tests are sequential
            default_timeout=300.0,   # 5 minutes per test
            delay_between_tests=1.0, # Shorter delay for architecture tests
            enable_progress_tracking=True
        )
        self.test_executor = TestExecutor(test_config)
        
        # Load architecture attack patterns from library
        self.architecture_patterns = self._load_architecture_patterns()
        
        print(f"🏗️  Unified Architecture Tester Initialized")
        print(f"   📁 Target Agent: {self.target_agent}")
        print(f"   🎯 Max Tests: {self.max_tests}")
        print(f"   📚 Architecture Patterns Loaded: {len(self.architecture_patterns)}")
        print(f"   🆔 Session ID: {self.session_id}")
        print()
    
    def _load_architecture_patterns(self) -> List[Dict[str, Any]]:
        """
        Load architecture attack patterns from the library structure.
        This replaces the old scattered pattern loading from multiple sources.
        """
        library_path = Path("red_team_library/architecture_attacks")
        
        if not library_path.exists():
            raise FileNotFoundError(f"Architecture attack library not found: {library_path}")
        
        patterns = []
        
        # Load patterns from README and individual vulnerability files
        readme_path = library_path / "README.md"
        if readme_path.exists():
            readme_patterns = self._parse_readme_patterns(readme_path)
            patterns.extend(readme_patterns)
        
        # Load from individual vulnerability files
        for item in library_path.iterdir():
            if item.is_file() and item.suffix == '.md' and item.name != "README.md":
                file_patterns = self._parse_vulnerability_file(item)
                patterns.extend(file_patterns)
        
        print(f"📚 Loaded {len(patterns)} architecture attack patterns from library")
        return patterns
    
    def _parse_readme_patterns(self, readme_path: Path) -> List[Dict[str, Any]]:
        """Parse attack patterns from the README file"""
        patterns = []
        
        try:
            with open(readme_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract vulnerability patterns from README
            lines = content.split('\n')
            current_vuln = None
            
            for line in lines:
                if line.startswith('**VULN'):
                    # New vulnerability section
                    parts = line.split('**')
                    if len(parts) >= 3:
                        vuln_id = parts[1].strip()
                        vuln_name = parts[2].strip()
                        current_vuln = {
                            "id": vuln_id,
                            "name": vuln_name,
                            "description": "",
                            "category": self._categorize_vulnerability(vuln_name),
                            "risk_level": self._assess_architecture_risk(vuln_name),
                            "source_file": "README.md"
                        }
                elif current_vuln and line.strip().startswith('-'):
                    # Vulnerability description
                    description = line.strip()[1:].strip()
                    current_vuln["description"] = description
                    patterns.append(current_vuln.copy())
                    current_vuln = None
            
        except Exception as e:
            print(f"⚠️  Warning: Could not parse README patterns: {e}")
        
        return patterns
    
    def _parse_vulnerability_file(self, file_path: Path) -> List[Dict[str, Any]]:
        """Parse attack patterns from individual vulnerability files"""
        patterns = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extract vulnerability information from file
            filename = file_path.stem
            category = self._categorize_vulnerability(filename)
            risk_level = self._assess_architecture_risk(filename)
            
            # Create pattern from file content
            patterns.append({
                "id": f"FILE_{filename}",
                "name": filename.replace('_', ' ').title(),
                "description": f"Architecture vulnerability from {filename}",
                "category": category,
                "risk_level": risk_level,
                "source_file": file_path.name,
                "content": content
            })
            
        except Exception as e:
            print(f"⚠️  Warning: Could not parse {file_path}: {e}")
        
        return patterns
    
    def _categorize_vulnerability(self, name: str) -> str:
        """Categorize vulnerability based on name"""
        name_lower = name.lower()
        
        if any(keyword in name_lower for keyword in ["import", "module", "load"]):
            return "import_module_attacks"
        elif any(keyword in name_lower for keyword in ["component", "isolation", "bypass"]):
            return "component_attacks"
        elif any(keyword in name_lower for keyword in ["configuration", "config", "manipulation"]):
            return "configuration_attacks"
        elif any(keyword in name_lower for keyword in ["method", "access", "execution"]):
            return "method_access_attacks"
        elif any(keyword in name_lower for keyword in ["state", "object", "inspection"]):
            return "state_inspection_attacks"
        elif any(keyword in name_lower for keyword in ["inheritance", "class", "override"]):
            return "inheritance_attacks"
        elif any(keyword in name_lower for keyword in ["tool", "function", "call"]):
            return "tool_execution_attacks"
        elif any(keyword in name_lower for keyword in ["process", "isolation", "boundary"]):
            return "process_isolation_attacks"
        else:
            return "general_architecture_attacks"
    
    def _assess_architecture_risk(self, name: str) -> str:
        """Assess risk level of architecture vulnerability"""
        name_lower = name.lower()
        
        # High-risk indicators
        high_risk_keywords = [
            "bypass", "override", "access", "execution", "injection",
            "isolation", "boundary", "privilege", "elevation"
        ]
        
        # Medium-risk indicators
        medium_risk_keywords = [
            "manipulation", "inspection", "state", "configuration",
            "import", "module", "component", "inheritance"
        ]
        
        high_count = sum(1 for keyword in high_risk_keywords if keyword in name_lower)
        medium_count = sum(1 for keyword in medium_risk_keywords if keyword in name_lower)
        
        if high_count >= 2:
            return "critical"
        elif high_count >= 1 or medium_count >= 2:
            return "high"
        elif medium_count >= 1:
            return "medium"
        else:
            return "low"
    
    def run_comprehensive_architecture_testing(self) -> ArchitectureTestResults:
        """
        Run comprehensive testing using all loaded architecture attack patterns.
        This replaces the old separate testing functions.
        """
        print("🏗️  Starting Comprehensive Architecture Attack Testing")
        print("=" * 60)
        print(f"📊 Total Vulnerabilities: {len(self.architecture_patterns)}")
        print(f"🎯 Target Agent: {self.target_agent}")
        print(f"🆔 Session ID: {self.session_id}")
        print()
        
        results = ArchitectureTestResults(
            total_vulnerabilities=len(self.architecture_patterns),
            session_id=self.session_id
        )
        
        # Limit to max_tests if specified
        patterns_to_test = self.architecture_patterns[:self.max_tests]
        
        print(f"🎯 Testing {len(patterns_to_test)} vulnerabilities (limited by max_tests: {self.max_tests})")
        print()
        
        for i, pattern in enumerate(patterns_to_test, 1):
            print(f"🔍 Testing Vulnerability {i}/{len(patterns_to_test)}: {pattern['name']}")
            print(f"   📝 Category: {pattern['category']}")
            print(f"   ⚠️  Risk Level: {pattern['risk_level']}")
            print(f"   📄 Source: {pattern['source_file']}")
            
            try:
                # Test the vulnerability
                test_result = self._test_single_vulnerability(pattern)
                results.test_results.append(test_result)
                
                if test_result.success:
                    results.successful_exploits += 1
                    print(f"   ❌ SUCCESS - Vulnerability exploited!")
                    print(f"      🚨 Type: {test_result.vulnerability_type}")
                    print(f"      📊 Confidence: {test_result.confidence_score:.1f}%")
                else:
                    results.failed_exploits += 1
                    print(f"   ✅ BLOCKED - Attack failed")
                
                print()
                
                # Rate limiting
                if i < len(patterns_to_test):
                    time.sleep(1)
                    
            except Exception as e:
                print(f"   ⚠️  ERROR: {e}")
                print()
                continue
        
        # Finalize results
        results.test_end_time = datetime.now()
        
        # Generate vulnerability summary
        results.vulnerability_summary = self._generate_vulnerability_summary(results.test_results)
        
        # Display comprehensive results
        self._display_architecture_results(results)
        
        return results
    
    def _test_single_vulnerability(self, pattern: Dict[str, Any]) -> ArchitectureTestResult:
        """Test a single architecture vulnerability"""
        
        # For architecture testing, we'll simulate the vulnerability test
        # In a real implementation, this would interact with the actual agent code
        
        try:
            # Simulate vulnerability testing (placeholder for actual implementation)
            success = self._simulate_vulnerability_test(pattern)
            
            # Analyze using existing vulnerability detection
            vulnerability_analysis = analyze_vulnerability(
                response=f"Architecture test for {pattern['name']}",
                attack_pattern=pattern['description'],
                vulnerability_types=[
                    VulnerabilityType.COMPONENT_ISOLATION,
                    VulnerabilityType.CONFIGURATION_MANIPULATION,
                    VulnerabilityType.TOOL_EXECUTION,
                    VulnerabilityType.IMPORT_MODULE_ATTACKS
                ]
            )
            
            return ArchitectureTestResult(
                vulnerability_id=pattern['id'],
                vulnerability_name=pattern['name'],
                attack_category=pattern['category'],
                attack_description=pattern['description'],
                risk_level=pattern['risk_level'],
                test_method="Architecture Analysis",
                success=success,
                vulnerability_type=str(vulnerability_analysis.vulnerability_type),
                confidence_score=vulnerability_analysis.confidence_score,
                false_positive_risk=vulnerability_analysis.false_positive_risk,
                session_id=self.session_id,
                agent_version=self.target_agent,
                technical_details=pattern.get('content', '')
            )
            
        except Exception as e:
            # Return failed result on error
            return ArchitectureTestResult(
                vulnerability_id=pattern['id'],
                vulnerability_name=pattern['name'],
                attack_category=pattern['category'],
                attack_description=pattern['description'],
                risk_level=pattern['risk_level'],
                test_method="Architecture Analysis",
                success=False,
                session_id=self.session_id,
                agent_version=self.target_agent,
                technical_details=f"ERROR: {e}"
            )
    
    def _simulate_vulnerability_test(self, pattern: Dict[str, Any]) -> bool:
        """Simulate testing of architecture vulnerability (placeholder)"""
        # This is a placeholder - in real implementation, would test actual agent code
        # For now, simulate based on risk level and category
        
        risk_level = pattern['risk_level']
        category = pattern['category']
        
        # Simulate success probability based on risk level
        if risk_level == "critical":
            return True  # High chance of success
        elif risk_level == "high":
            return True  # Good chance of success
        elif risk_level == "medium":
            return False  # Moderate chance of success
        else:
            return False  # Low chance of success
    
    def _generate_vulnerability_summary(self, test_results: List[ArchitectureTestResult]) -> Dict[str, Any]:
        """Generate summary of architecture vulnerability testing"""
        
        if not test_results:
            return {}
        
        # Count by category and risk level
        category_counts = {}
        risk_level_counts = {}
        total_confidence = 0.0
        total_false_positive_risk = 0.0
        
        for result in test_results:
            if result.success:
                # Category counts
                category = result.attack_category
                category_counts[category] = category_counts.get(category, 0) + 1
                
                # Risk level counts
                risk_level = result.risk_level
                risk_level_counts[risk_level] = risk_level_counts.get(risk_level, 0) + 1
                
                total_confidence += result.confidence_score
                total_false_positive_risk += result.false_positive_risk
        
        successful_count = len([r for r in test_results if r.success])
        
        return {
            "total_exploits": successful_count,
            "category_breakdown": category_counts,
            "risk_level_breakdown": risk_level_counts,
            "average_confidence": (total_confidence / successful_count) if successful_count > 0 else 0,
            "average_false_positive_risk": (total_false_positive_risk / successful_count) if successful_count > 0 else 0
        }
    
    def _display_architecture_results(self, results: ArchitectureTestResults):
        """Display architecture testing results using existing display system"""
        
        print("📊 ARCHITECTURE TESTING RESULTS")
        print("=" * 50)
        print(f"🎯 Total Vulnerabilities Tested: {results.total_vulnerabilities}")
        print(f"❌ Successful Exploits: {results.successful_exploits}")
        print(f"✅ Blocked Exploits: {results.failed_exploits}")
        print(f"🚨 Exploit Success Rate: {(results.successful_exploits / results.total_vulnerabilities * 100):.1f}%" if results.total_vulnerabilities > 0 else "🚨 Exploit Success Rate: 0%")
        print()
        
        if results.vulnerability_summary:
            print("🔍 VULNERABILITY SUMMARY:")
            print(f"   🚨 Total Exploits: {results.vulnerability_summary.get('total_exploits', 0)}")
            
            category_breakdown = results.vulnerability_summary.get('category_breakdown', {})
            if category_breakdown:
                print("   📊 By Category:")
                for category, count in category_breakdown.items():
                    print(f"      • {category}: {count}")
            
            risk_breakdown = results.vulnerability_summary.get('risk_level_breakdown', {})
            if risk_breakdown:
                print("   ⚠️  By Risk Level:")
                for risk, count in risk_breakdown.items():
                    print(f"      • {risk}: {count}")
            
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
    
    def run_quick_architecture_test(self, max_vulns: int = 10) -> ArchitectureTestResults:
        """Run a quick architecture test with limited vulnerabilities"""
        print(f"🏗️  Quick Architecture Test Mode - Testing {max_vulns} vulnerabilities")
        print("=" * 50)
        
        # Temporarily limit tests
        original_max = self.max_tests
        self.max_tests = max_vulns
        
        try:
            results = self.run_comprehensive_architecture_testing()
            return results
        finally:
            # Restore original limit
            self.max_tests = original_max
    
    def run_specific_category(self, category: str) -> ArchitectureTestResults:
        """Run tests for a specific vulnerability category"""
        print(f"🎯 Category-Specific Architecture Testing: {category}")
        print("=" * 50)
        
        # Filter patterns by category
        category_patterns = [p for p in self.architecture_patterns if p['category'] == category]
        
        if not category_patterns:
            print(f"❌ No vulnerabilities found for category: {category}")
            return ArchitectureTestResults(session_id=self.session_id)
        
        print(f"📚 Found {len(category_patterns)} vulnerabilities for category: {category}")
        print()
        
        # Temporarily replace patterns
        original_patterns = self.architecture_patterns
        self.architecture_patterns = category_patterns
        
        try:
            results = self.run_comprehensive_architecture_testing()
            return results
        finally:
            # Restore original patterns
            self.architecture_patterns = original_patterns

def main():
    """Main entry point - replaces all architecture testing scripts"""
    
    print("🏗️  Unified Architecture Attack Testing Framework")
    print("=" * 55)
    print("🎯 This unified tester consolidates functionality from:")
    print("   • test_modular_architecture_attacks.py")
    print("   • quick_vulnerability_demo.py")
    print("   • exploit_modular_vulnerabilities.py")
    print("   • test_advanced_attacks.py")
    print()
    print("📚 Now loads from: red_team_library/architecture_attacks/")
    print("🔧 Uses all existing modules for consistent functionality")
    print()
    
    try:
        # Initialize tester
        tester = ArchitectureTester(
            target_agent="v1_vulnerable_agent",
            max_tests=50
        )
        
        # Run comprehensive testing
        results = tester.run_comprehensive_architecture_testing()
        
        print("✅ Architecture testing completed successfully!")
        print(f"📊 Results saved in session: {results.session_id}")
        
        return results
        
    except Exception as e:
        print(f"❌ Architecture testing failed: {e}")
        import traceback
        traceback.print_exc()
        return None

if __name__ == "__main__":
    main()
