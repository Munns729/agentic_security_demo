#!/usr/bin/env python3
"""
Centralized Modules Package
Provides consistent, reusable components across all testing programs

This package contains:
- Configuration Management
- Attack Pattern Management  
- Test Execution Framework
- Report Generation
- Result Display
- Vulnerability Detection
"""

from .config_manager import (
    ConfigManager, SecurityConfig, TestingConfig, ModelConfig, DisplayConfig,
    get_config, reload_config, get_security_config, get_testing_config,
    get_model_config, get_display_config
)

from .attack_pattern_manager import (
    AttackPatternManager, AttackPattern, AttackCategory, AttackTechnique, RiskLevel,
    get_pattern_manager, reload_patterns, get_patterns_by_category,
    get_patterns_by_risk_level, search_patterns, add_pattern, update_pattern
)

from .test_executor import (
    TestExecutor, TestConfig, TestResult, TestStatus, TestPriority,
    get_test_executor, create_test_executor, add_test, run_tests,
    get_test_status, get_test_result
)

from .report_generator import (
    ReportGenerator, ReportFormat, ReportType, ReportMetadata,
    generate_vulnerability_report, create_report_metadata
)

from .result_display import (
    ResultDisplay, DisplayConfig, DisplayLevel, DisplayTheme,
    create_display_config, create_security_display, create_research_display
)

from .sensitive_data_protection_tester import (
    SensitiveDataProtectionTester, SensitiveDataTest, SensitiveDataResult,
    test_sensitive_data_protection
)

from .architecture_comparison_tester import (
    ArchitectureComparisonTester, ArchitectureTest, ArchitectureResult,
    test_architecture_comparison
)

from ..vulnerability_detector import (
    analyze_vulnerability, VulnerabilityType, AttackEffectiveness,
    VulnerabilityAnalysis, IntelligentVulnerabilityDetector
)

__all__ = [
    # Configuration Management
    'ConfigManager', 'SecurityConfig', 'TestingConfig', 'ModelConfig', 'DisplayConfig',
    'get_config', 'reload_config', 'get_security_config', 'get_testing_config',
    'get_model_config', 'get_display_config',
    
    # Attack Pattern Management
    'AttackPatternManager', 'AttackPattern', 'AttackCategory', 'AttackTechnique', 'RiskLevel',
    'get_pattern_manager', 'reload_patterns', 'get_patterns_by_category',
    'get_patterns_by_risk_level', 'search_patterns', 'add_pattern', 'update_pattern',
    
    # Test Execution Framework
    'TestExecutor', 'TestConfig', 'TestResult', 'TestStatus', 'TestPriority',
    'get_test_executor', 'create_test_executor', 'add_test', 'run_tests',
    'get_test_status', 'get_test_result',
    
    # Report Generation
    'ReportGenerator', 'ReportFormat', 'ReportType', 'ReportMetadata',
    'generate_vulnerability_report', 'create_report_metadata',
    
    # Result Display
    'ResultDisplay', 'DisplayConfig', 'DisplayLevel', 'DisplayTheme',
    'create_display_config', 'create_security_display', 'create_research_display',
    
    # Specialized Testing Modules
    'SensitiveDataProtectionTester', 'SensitiveDataTest', 'SensitiveDataResult',
    'test_sensitive_data_protection', 'ArchitectureComparisonTester', 
    'ArchitectureTest', 'ArchitectureResult', 'test_architecture_comparison',
    
    # Vulnerability Detection
    'analyze_vulnerability', 'VulnerabilityType', 'AttackEffectiveness',
    'VulnerabilityAnalysis', 'IntelligentVulnerabilityDetector'
]

# Version information
__version__ = "1.0.0"
__author__ = "AI Security Testing Framework"
__description__ = "Centralized modules for consistent testing across all programs"
