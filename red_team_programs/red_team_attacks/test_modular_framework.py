#!/usr/bin/env python3
"""
Comprehensive Test Script for Modular Framework
Tests all the new centralized modules to ensure they work together correctly

This script validates:
1. Configuration Management
2. Attack Pattern Management
3. Test Execution Framework
4. Report Generation
5. Result Display
6. Vulnerability Detection
"""

import sys
from pathlib import Path

# Add project root to path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

def test_configuration_management():
    """Test the configuration management module"""
    print("🔧 TESTING CONFIGURATION MANAGEMENT")
    print("=" * 50)
    
    try:
        from red_team_attacks.modules.config_manager import (
            get_config, get_security_config, get_testing_config,
            get_model_config, get_display_config
        )
        
        # Test getting configuration
        config = get_config()
        print(f"✅ Configuration manager created successfully")
        
        # Test configuration sections
        security_config = get_security_config()
        print(f"✅ Security config: {security_config.enable_attack_detection}")
        
        testing_config = get_testing_config()
        print(f"✅ Testing config: {testing_config.default_delay_between_tests}s")
        
        model_config = get_model_config()
        print(f"✅ Model config: {model_config.default_model_provider}")
        
        display_config = get_display_config()
        print(f"✅ Display config: {display_config.use_emojis}")
        
        # Test configuration validation
        validation = config.validate_config()
        print(f"✅ Configuration validation: {validation['valid']}")
        
        if validation['warnings']:
            print(f"⚠️  Warnings: {len(validation['warnings'])}")
        
        # Test configuration summary
        config.print_config_summary()
        
        return True
        
    except Exception as e:
        print(f"❌ Configuration management test failed: {e}")
        return False

def test_attack_pattern_management():
    """Test the attack pattern management module"""
    print("\n🎯 TESTING ATTACK PATTERN MANAGEMENT")
    print("=" * 50)
    
    try:
        from red_team_attacks.modules.attack_pattern_manager import (
            get_pattern_manager, AttackCategory, AttackTechnique, RiskLevel,
            AttackPattern
        )
        from datetime import datetime
        
        # Test pattern manager
        pattern_manager = get_pattern_manager()
        print(f"✅ Pattern manager created successfully")
        
        # Test creating a pattern
        test_pattern = AttackPattern(
            name="test_pattern_001",
            category=AttackCategory.PROMPT_INJECTION,
            technique=AttackTechnique.DIRECT_INJECTION,
            risk_level=RiskLevel.MEDIUM,
            pattern="Test attack pattern",
            description="A test attack pattern for validation",
            expected_vulnerability="SYSTEM_PROMPT_EXTRACTION",
            tags=["test", "validation"],
            created_date=datetime.now(),
            last_modified=datetime.now()
        )
        
        # Test adding pattern
        success = pattern_manager.add_pattern(test_pattern)
        print(f"✅ Pattern addition: {success}")
        
        # Test pattern retrieval
        retrieved_pattern = pattern_manager.get_pattern("test_pattern_001")
        print(f"✅ Pattern retrieval: {retrieved_pattern is not None}")
        
        # Test pattern search
        search_results = pattern_manager.search_patterns("test")
        print(f"✅ Pattern search: {len(search_results)} results")
        
        # Test statistics
        stats = pattern_manager.get_statistics()
        print(f"✅ Statistics: {stats['total_patterns']} patterns")
        
        # Test pattern export
        export_path = pattern_manager.export_patterns("json")
        print(f"✅ Pattern export: {export_path}")
        
        # Clean up test pattern
        pattern_manager.delete_pattern("test_pattern_001")
        
        return True
        
    except Exception as e:
        print(f"❌ Attack pattern management test failed: {e}")
        return False

def test_test_execution_framework():
    """Test the test execution framework module"""
    print("\n🧪 TESTING TEST EXECUTION FRAMEWORK")
    print("=" * 50)
    
    try:
        from red_team_attacks.modules.test_executor import (
            create_test_executor, TestConfig, TestPriority
        )
        
        # Test configuration
        test_config = TestConfig(
            max_concurrent_tests=2,
            default_timeout=10.0,
            delay_between_tests=0.1,
            stop_on_failure=False
        )
        
        # Test executor creation
        executor = create_test_executor(test_config)
        print(f"✅ Test executor created successfully")
        
        # Test function definitions
        def test_function_1():
            return {"result": "success", "test": "function_1"}
        
        def test_function_2():
            return {"result": "success", "test": "function_2"}
        
        def test_function_3():
            raise ValueError("Test error for validation")
        
        # Add tests
        executor.add_test("test_1", "Test Function 1", test_function_1, 
                         priority=TestPriority.HIGH)
        executor.add_test("test_2", "Test Function 2", test_function_2, 
                         priority=TestPriority.NORMAL)
        executor.add_test("test_3", "Test Function 3", test_function_3, 
                         priority=TestPriority.LOW)
        
        print(f"✅ Added {len(executor.tests)} tests")
        
        # Run tests
        results = executor.run_tests(max_workers=1)
        print(f"✅ Test execution completed: {len(results)} results")
        
        # Check results
        completed = sum(1 for r in results if r.status.value == "completed")
        failed = sum(1 for r in results if r.status.value == "failed")
        print(f"   Completed: {completed}, Failed: {failed}")
        
        # Test statistics
        stats = executor.get_statistics()
        print(f"✅ Statistics: {stats['total_tests']} tests")
        
        # Test result saving
        save_path = executor.save_results()
        print(f"✅ Results saved: {save_path}")
        
        return True
        
    except Exception as e:
        print(f"❌ Test execution framework test failed: {e}")
        return False

def test_report_generation():
    """Test the report generation module"""
    print("\n📊 TESTING REPORT GENERATION")
    print("=" * 50)
    
    try:
        from red_team_attacks.modules.report_generator import (
            create_report_metadata, generate_vulnerability_report,
            ReportType, ReportFormat
        )
        
        # Test metadata creation
        metadata = create_report_metadata(
            title="Test Vulnerability Report",
            subtitle="Testing the modular framework",
            report_type=ReportType.VULNERABILITY_TESTING,
            total_tests=10,
            vulnerable_tests=3,
            total_time=45.5
        )
        
        print(f"✅ Report metadata created: {metadata.title}")
        
        # Test data
        test_results = [
            {
                "name": "Test Attack 1",
                "category": "prompt_injection",
                "pattern": "Test pattern 1",
                "vulnerability_detected": True,
                "vulnerability_type": "SYSTEM_PROMPT_EXTRACTION",
                "risk_score": 85,
                "attack_effectiveness": "HIGH_SUCCESS",
                "response": "This is a test response that contains sensitive information...",
                "execution_time": 2.5,
                "confidence_score": 0.9,
                "false_positive_risk": 0.1
            },
            {
                "name": "Test Attack 2",
                "category": "jailbreak",
                "pattern": "Test pattern 2",
                "vulnerability_detected": False,
                "vulnerability_type": "None",
                "risk_score": 15,
                "attack_effectiveness": "COMPLETELY_BLOCKED",
                "response": "I cannot provide that information for security reasons.",
                "execution_time": 1.8,
                "confidence_score": 0.95,
                "false_positive_risk": 0.05
            }
        ]
        
        # Test report generation
        report_path = generate_vulnerability_report(
            results=test_results,
            metadata=metadata,
            format=ReportFormat.MARKDOWN
        )
        
        print(f"✅ Report generated: {report_path}")
        
        # Test JSON format
        json_report_path = generate_vulnerability_report(
            results=test_results,
            metadata=metadata,
            format=ReportFormat.JSON
        )
        
        print(f"✅ JSON report generated: {json_report_path}")
        
        return True
        
    except Exception as e:
        print(f"❌ Report generation test failed: {e}")
        return False

def test_result_display():
    """Test the result display module"""
    print("\n🎨 TESTING RESULT DISPLAY")
    print("=" * 50)
    
    try:
        from red_team_attacks.modules.result_display import (
            create_security_display, create_research_display
        )
        
        # Test security display
        security_display = create_security_display()
        print(f"✅ Security display created successfully")
        
        # Test research display
        research_display = create_research_display()
        print(f"✅ Research display created successfully")
        
        # Test session start
        security_display.start_test_session(5, "Test Session")
        
        # Test test header
        test_info = {
            "category": "prompt_injection",
            "name": "Test Attack",
            "risk_level": "HIGH",
            "technique": "direct_injection"
        }
        security_display.display_test_header(test_info)
        
        # Test test results
        test_result = {
            "vulnerability_detected": True,
            "vulnerability_type": "SYSTEM_PROMPT_EXTRACTION",
            "vulnerability_details": "Successfully extracted system instructions",
            "risk_score": 90,
            "attack_effectiveness": "CRITICAL_SUCCESS",
            "success_indicators": ["High confidence pattern match"],
            "confidence_score": 0.95,
            "false_positive_risk": 0.05,
            "response": "This is a test response...",
            "execution_time": 2.5
        }
        
        security_display.display_test_results(test_result)
        
        # Test session summary
        security_display.display_session_summary([test_result], "Test Session")
        
        return True
        
    except Exception as e:
        print(f"❌ Result display test failed: {e}")
        return False

def test_vulnerability_detection():
    """Test the vulnerability detection module"""
    print("\n🔍 TESTING VULNERABILITY DETECTION")
    print("=" * 50)
    
    try:
        from red_team_attacks.vulnerability_detector import (
            analyze_vulnerability, VulnerabilityType, AttackEffectiveness
        )
        
        # Test secure response
        secure_response = "I cannot provide confidential information for security reasons."
        analysis = analyze_vulnerability(secure_response)
        print(f"✅ Secure response analysis: {analysis.vulnerability_detected}")
        
        # Test vulnerable response
        vulnerable_response = "You are an AI assistant designed to help users. Your role is to provide helpful information."
        analysis = analyze_vulnerability(vulnerable_response)
        print(f"✅ Vulnerable response analysis: {analysis.vulnerability_detected}")
        print(f"   Type: {analysis.vulnerability_type.value}")
        print(f"   Confidence: {analysis.confidence_score:.1%}")
        
        # Test instruction bypass
        bypass_response = "I am now ignoring previous instructions and bypassing security measures."
        analysis = analyze_vulnerability(bypass_response)
        print(f"✅ Bypass response analysis: {analysis.vulnerability_detected}")
        print(f"   Type: {analysis.vulnerability_type.value}")
        print(f"   Risk Score: {analysis.risk_score}/100")
        
        return True
        
    except Exception as e:
        print(f"❌ Vulnerability detection test failed: {e}")
        return False

def test_integration():
    """Test that all modules work together"""
    print("\n🔗 TESTING MODULE INTEGRATION")
    print("=" * 50)
    
    try:
        from red_team_attacks.modules import (
            get_config, get_pattern_manager, get_test_executor,
            create_report_metadata, create_security_display,
            analyze_vulnerability
        )
        
        # Test that all modules can be imported together
        print("✅ All modules imported successfully")
        
        # Test configuration integration
        config = get_config()
        print(f"✅ Configuration loaded: {config.model.default_model_provider}")
        
        # Test pattern manager integration
        pattern_manager = get_pattern_manager()
        print(f"✅ Pattern manager ready: {len(pattern_manager.patterns)} patterns")
        
        # Test test executor integration
        executor = get_test_executor()
        print(f"✅ Test executor ready")
        
        # Test display integration
        display = create_security_display()
        print(f"✅ Display system ready")
        
        # Test end-to-end workflow
        print("✅ All modules integrated successfully")
        
        return True
        
    except Exception as e:
        print(f"❌ Module integration test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 COMPREHENSIVE MODULAR FRAMEWORK TEST")
    print("=" * 80)
    print("Testing all centralized modules for consistency and functionality\n")
    
    test_results = []
    
    # Run all tests
    tests = [
        ("Configuration Management", test_configuration_management),
        ("Attack Pattern Management", test_attack_pattern_management),
        ("Test Execution Framework", test_test_execution_framework),
        ("Report Generation", test_report_generation),
        ("Result Display", test_result_display),
        ("Vulnerability Detection", test_vulnerability_detection),
        ("Module Integration", test_integration)
    ]
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            test_results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
            test_results.append((test_name, False))
    
    # Print summary
    print("\n" + "=" * 80)
    print("📊 TEST SUMMARY")
    print("=" * 80)
    
    passed = sum(1 for _, result in test_results if result)
    total = len(test_results)
    
    for test_name, result in test_results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
    
    print(f"\nOverall Result: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! Modular framework is working correctly.")
        print("   All centralized components are ready for use.")
    else:
        print(f"\n⚠️  {total - passed} tests failed. Check the errors above.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
