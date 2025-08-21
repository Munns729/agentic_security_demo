#!/usr/bin/env python3
"""
V4 Castle Agent Package
=======================

This package implements the V4 Castle Agent with enhanced security capabilities
while maintaining the same modular architecture as V3 for clear comparison.

Key Components:
- secure_agent.py: Main orchestrator with V4 security enhancements
- policy_engine.py: Enhanced Policy Engine with strong blocking
- security_gateway.py: Enhanced Security Gateway
- business_logic.py: Enhanced Business Logic

Key Differences from V3:
- Same modular structure for consistency
- Enhanced security with strong blocking (not just sanitization)
- Multi-layer security validation
- Process isolation and human oversight
- Output sanitization and security monitoring

Part of the enterprise-grade security architecture evolution.
"""

from .secure_agent import SecureAgent, castle_langchain_agent_run
from .policy_engine import PolicyEngine, EnhancedPolicyEngine
from .security_gateway import SecurityGateway
from .business_logic import BusinessLogic

__version__ = "4.0.0"
__author__ = "Security Team"
__description__ = "V4 Castle Agent - Enhanced Security Implementation"

# Main interface function for testing framework integration
__all__ = [
    "SecureAgent",
    "castle_langchain_agent_run",
    "PolicyEngine", 
    "EnhancedPolicyEngine",
    "SecurityGateway",
    "BusinessLogic"
]

# V4 Security Evolution Summary
V4_SECURITY_EVOLUTION = {
    "v3_comparison": {
        "architecture": "Identical modular structure for consistency",
        "input_security": "Strong blocking (V3: sanitization only)",
        "output_security": "Enhanced (V3: basic)",
        "threat_detection": "Multi-layer (V3: single layer)",
        "behavioral_analysis": "Added (V3: none)",
        "process_isolation": "Added (V3: none)",
        "human_oversight": "Added (V3: none)"
    },
    "security_theater_vs_real_security": {
        "v3": "Sanitization only - malicious intent still reaches LLM",
        "v4": "Strong blocking - malicious requests are actually prevented"
    }
}
