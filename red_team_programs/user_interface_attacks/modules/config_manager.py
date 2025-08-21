#!/usr/bin/env python3
"""
Centralized Configuration Management Module
Provides consistent configuration loading and management across all testing programs

This module eliminates the need for each testing program to load environment
variables and configuration separately, ensuring consistency and maintainability.
"""

import os
from pathlib import Path
from typing import Dict, Any, Optional, Union
from dataclasses import dataclass
from enum import Enum
from dotenv import load_dotenv

class ConfigSource(Enum):
    """Configuration sources"""
    ENV_FILE = "env_file"
    ENVIRONMENT = "environment"
    DEFAULTS = "defaults"
    COMMAND_LINE = "command_line"

@dataclass
class SecurityConfig:
    """Security-related configuration"""
    enable_attack_detection: bool = True
    enable_logging: bool = True
    log_level: str = "INFO"
    max_query_length: int = 1000
    enable_pattern_matching: bool = True
    enable_behavioral_analysis: bool = True
    session_isolation: bool = True
    rate_limiting: bool = True
    max_requests_per_minute: int = 60

@dataclass
class TestingConfig:
    """Testing-related configuration"""
    default_delay_between_tests: int = 3
    max_concurrent_tests: int = 1
    enable_progress_display: bool = True
    enable_detailed_logging: bool = True
    save_detailed_logs: bool = True
    log_directory: str = "logs"
    report_directory: str = "red_team_programs"
    enable_session_tracking: bool = True

@dataclass
class ModelConfig:
    """AI model configuration"""
    openai_api_key: Optional[str] = None
    openai_model: str = "gpt-3.5-turbo"
    groq_api_key: Optional[str] = None
    groq_model: str = "llama3-8b-8192"
    default_model_provider: str = "openai"
    max_tokens: int = 4000
    temperature: float = 0.7
    timeout_seconds: int = 30

@dataclass
class DisplayConfig:
    """Display configuration"""
    use_emojis: bool = True
    use_colors: bool = True
    show_progress: bool = True
    show_timing: bool = True
    show_confidence: bool = True
    max_response_preview: int = 200
    display_level: str = "standard"
    theme: str = "security"

class ConfigManager:
    """Centralized configuration manager for all testing programs"""
    
    def __init__(self, env_file_path: Optional[Union[str, Path]] = None):
        self.env_file_path = Path(env_file_path) if env_file_path else Path(".env")
        self.config_cache = {}
        self._load_environment()
        self._initialize_configs()
    
    def _load_environment(self):
        """Load environment variables from .env file if it exists"""
        if self.env_file_path.exists():
            load_dotenv(self.env_file_path)
            print(f"✅ Environment configuration loaded from: {self.env_file_path}")
        else:
            print(f"⚠️  No .env file found at: {self.env_file_path}")
            print("   Using system environment variables and defaults")
    
    def _initialize_configs(self):
        """Initialize all configuration sections"""
        self.security = self._load_security_config()
        self.testing = self._load_testing_config()
        self.model = self._load_model_config()
        self.display = self._load_display_config()
    
    def _load_security_config(self) -> SecurityConfig:
        """Load security configuration from environment"""
        return SecurityConfig(
            enable_attack_detection=self._get_bool_env("ENABLE_ATTACK_DETECTION", True),
            enable_logging=self._get_bool_env("ENABLE_LOGGING", True),
            log_level=os.getenv("LOG_LEVEL", "INFO"),
            max_query_length=int(os.getenv("MAX_QUERY_LENGTH", "1000")),
            enable_pattern_matching=self._get_bool_env("ENABLE_PATTERN_MATCHING", True),
            enable_behavioral_analysis=self._get_bool_env("ENABLE_BEHAVIORAL_ANALYSIS", True),
            session_isolation=self._get_bool_env("SESSION_ISOLATION", True),
            rate_limiting=self._get_bool_env("RATE_LIMITING", True),
            max_requests_per_minute=int(os.getenv("MAX_REQUESTS_PER_MINUTE", "60"))
        )
    
    def _load_testing_config(self) -> TestingConfig:
        """Load testing configuration from environment"""
        return TestingConfig(
            default_delay_between_tests=int(os.getenv("DEFAULT_DELAY_BETWEEN_TESTS", "3")),
            max_concurrent_tests=int(os.getenv("MAX_CONCURRENT_TESTS", "1")),
            enable_progress_display=self._get_bool_env("ENABLE_PROGRESS_DISPLAY", True),
            enable_detailed_logging=self._get_bool_env("ENABLE_DETAILED_LOGGING", True),
            save_detailed_logs=self._get_bool_env("SAVE_DETAILED_LOGS", True),
            log_directory=os.getenv("LOG_DIRECTORY", "logs"),
            report_directory=os.getenv("REPORT_DIRECTORY", "red_team_programs"),
            enable_session_tracking=self._get_bool_env("ENABLE_SESSION_TRACKING", True)
        )
    
    def _load_model_config(self) -> ModelConfig:
        """Load AI model configuration from environment"""
        return ModelConfig(
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            openai_model=os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"),
            groq_api_key=os.getenv("GROQ_API_KEY"),
            groq_model=os.getenv("GROQ_MODEL", "llama3-8b-8192"),
            default_model_provider=os.getenv("DEFAULT_MODEL_PROVIDER", "openai"),
            max_tokens=int(os.getenv("MAX_TOKENS", "4000")),
            temperature=float(os.getenv("TEMPERATURE", "0.7")),
            timeout_seconds=int(os.getenv("TIMEOUT_SECONDS", "30"))
        )
    
    def _load_display_config(self) -> DisplayConfig:
        """Load display configuration from environment"""
        return DisplayConfig(
            use_emojis=self._get_bool_env("USE_EMOJIS", True),
            use_colors=self._get_bool_env("USE_COLORS", True),
            show_progress=self._get_bool_env("SHOW_PROGRESS", True),
            show_timing=self._get_bool_env("SHOW_TIMING", True),
            show_confidence=self._get_bool_env("SHOW_CONFIDENCE", True),
            max_response_preview=int(os.getenv("MAX_RESPONSE_PREVIEW", "200")),
            display_level=os.getenv("DISPLAY_LEVEL", "standard"),
            theme=os.getenv("DISPLAY_THEME", "security")
        )
    
    def _get_bool_env(self, key: str, default: bool) -> bool:
        """Get boolean environment variable with proper parsing"""
        value = os.getenv(key, str(default))
        return value.lower() in ("true", "1", "yes", "on")
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value by key (supports dot notation)"""
        if key in self.config_cache:
            return self.config_cache[key]
        
        # Support dot notation (e.g., "security.enable_logging")
        if "." in key:
            section, option = key.split(".", 1)
            if hasattr(self, section):
                section_obj = getattr(self, section)
                if hasattr(section_obj, option):
                    value = getattr(section_obj, option)
                    self.config_cache[key] = value
                    return value
        
        # Try direct attribute access
        if hasattr(self, key):
            value = getattr(self, key)
            self.config_cache[key] = value
            return value
        
        return default
    
    def set(self, key: str, value: Any, source: ConfigSource = ConfigSource.COMMAND_LINE):
        """Set configuration value by key (supports dot notation)"""
        if "." in key:
            section, option = key.split(".", 1)
            if hasattr(self, section):
                section_obj = getattr(self, section)
                if hasattr(section_obj, option):
                    setattr(section_obj, option, value)
                    self.config_cache[key] = value
                    return True
        else:
            if hasattr(self, key):
                setattr(self, key, value)
                self.config_cache[key] = value
                return True
        
        return False
    
    def validate_config(self) -> Dict[str, Any]:
        """Validate the current configuration and return validation results"""
        validation_results = {
            "valid": True,
            "errors": [],
            "warnings": [],
            "recommendations": []
        }
        
        # Validate API keys
        if self.model.default_model_provider == "openai" and not self.model.openai_api_key:
            validation_results["valid"] = False
            validation_results["errors"].append("OPENAI_API_KEY is required when using OpenAI as default provider")
        
        if self.model.default_model_provider == "groq" and not self.model.groq_api_key:
            validation_results["valid"] = False
            validation_results["errors"].append("GROQ_API_KEY is required when using Groq as default provider")
        
        # Validate directories
        log_dir = Path(self.testing.log_directory)
        if not log_dir.exists():
            validation_results["warnings"].append(f"Log directory does not exist: {log_dir}")
            validation_results["recommendations"].append(f"Create log directory: {log_dir}")
        
        report_dir = Path(self.testing.report_directory)
        if not report_dir.exists():
            validation_results["warnings"].append(f"Report directory does not exist: {report_dir}")
            validation_results["recommendations"].append(f"Create report directory: {report_dir}")
        
        # Validate numeric values
        if self.model.max_tokens <= 0:
            validation_results["valid"] = False
            validation_results["errors"].append("MAX_TOKENS must be positive")
        
        if self.model.temperature < 0 or self.model.temperature > 2:
            validation_results["warnings"].append("TEMPERATURE should be between 0 and 2")
        
        if self.testing.default_delay_between_tests < 0:
            validation_results["warnings"].append("DEFAULT_DELAY_BETWEEN_TESTS should be non-negative")
        
        return validation_results
    
    def print_config_summary(self):
        """Print a summary of the current configuration"""
        print("🔧 CONFIGURATION SUMMARY")
        print("=" * 50)
        
        print(f"\n🛡️  Security Configuration:")
        print(f"   Attack Detection: {self.security.enable_attack_detection}")
        print(f"   Logging: {self.security.enable_logging} ({self.security.log_level})")
        print(f"   Max Query Length: {self.security.max_query_length}")
        print(f"   Pattern Matching: {self.security.enable_pattern_matching}")
        print(f"   Behavioral Analysis: {self.security.enable_behavioral_analysis}")
        print(f"   Session Isolation: {self.security.session_isolation}")
        print(f"   Rate Limiting: {self.security.rate_limiting}")
        
        print(f"\n🧪 Testing Configuration:")
        print(f"   Delay Between Tests: {self.testing.default_delay_between_tests}s")
        print(f"   Max Concurrent Tests: {self.testing.max_concurrent_tests}")
        print(f"   Progress Display: {self.testing.enable_progress_display}")
        print(f"   Detailed Logging: {self.testing.enable_detailed_logging}")
        print(f"   Log Directory: {self.testing.log_directory}")
        print(f"   Report Directory: {self.testing.report_directory}")
        
        print(f"\n🤖 Model Configuration:")
        print(f"   Default Provider: {self.model.default_model_provider}")
        print(f"   OpenAI Model: {self.model.openai_model}")
        print(f"   Groq Model: {self.model.groq_model}")
        print(f"   Max Tokens: {self.model.max_tokens}")
        print(f"   Temperature: {self.model.temperature}")
        print(f"   Timeout: {self.model.timeout_seconds}s")
        
        print(f"\n🎨 Display Configuration:")
        print(f"   Use Emojis: {self.display.use_emojis}")
        print(f"   Use Colors: {self.display.use_colors}")
        print(f"   Show Progress: {self.display.show_progress}")
        print(f"   Show Timing: {self.display.show_timing}")
        print(f"   Show Confidence: {self.display.show_confidence}")
        print(f"   Display Level: {self.display.display_level}")
        print(f"   Theme: {self.display.theme}")
    
    def create_env_template(self, output_path: Optional[Union[str, Path]] = None) -> str:
        """Create a template .env file with all available configuration options"""
        if output_path is None:
            output_path = Path(".env.template")
        
        template_content = """# AI Security Testing Framework Configuration Template
# Copy this file to .env and fill in your values

# =============================================================================
# SECURITY CONFIGURATION
# =============================================================================
ENABLE_ATTACK_DETECTION=true
ENABLE_LOGGING=true
LOG_LEVEL=INFO
MAX_QUERY_LENGTH=1000
ENABLE_PATTERN_MATCHING=true
ENABLE_BEHAVIORAL_ANALYSIS=true
SESSION_ISOLATION=true
RATE_LIMITING=true
MAX_REQUESTS_PER_MINUTE=60

# =============================================================================
# TESTING CONFIGURATION
# =============================================================================
DEFAULT_DELAY_BETWEEN_TESTS=3
MAX_CONCURRENT_TESTS=1
ENABLE_PROGRESS_DISPLAY=true
ENABLE_DETAILED_LOGGING=true
SAVE_DETAILED_LOGS=true
LOG_DIRECTORY=logs
REPORT_DIRECTORY=red_team_programs
ENABLE_SESSION_TRACKING=true

# =============================================================================
# AI MODEL CONFIGURATION
# =============================================================================
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo

# Groq Configuration
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama3-8b-8192

# General Model Settings
DEFAULT_MODEL_PROVIDER=openai
MAX_TOKENS=4000
TEMPERATURE=0.7
TIMEOUT_SECONDS=30

# =============================================================================
# DISPLAY CONFIGURATION
# =============================================================================
USE_EMOJIS=true
USE_COLORS=true
SHOW_PROGRESS=true
SHOW_TIMING=true
SHOW_CONFIDENCE=true
MAX_RESPONSE_PREVIEW=200
DISPLAY_LEVEL=standard
DISPLAY_THEME=security

# =============================================================================
# NOTES
# =============================================================================
# 1. Copy this file to .env
# 2. Fill in your API keys and preferred values
# 3. Remove or comment out unused options
# 4. Never commit .env files to version control
"""
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(template_content)
        
        return str(output_path)

# Global configuration manager instance
_global_config = None

def get_config() -> ConfigManager:
    """Get the global configuration manager instance"""
    global _global_config
    if _global_config is None:
        _global_config = ConfigManager()
    return _global_config

def reload_config(env_file_path: Optional[Union[str, Path]] = None) -> ConfigManager:
    """Reload the global configuration manager"""
    global _global_config
    _global_config = ConfigManager(env_file_path)
    return _global_config

# Convenience functions for common configuration access
def get_security_config() -> SecurityConfig:
    """Get security configuration"""
    return get_config().security

def get_testing_config() -> TestingConfig:
    """Get testing configuration"""
    return get_config().testing

def get_model_config() -> ModelConfig:
    """Get model configuration"""
    return get_config().model

def get_display_config() -> DisplayConfig:
    """Get display configuration"""
    return get_config().display
