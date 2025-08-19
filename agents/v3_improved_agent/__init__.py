"""
Improved Agent v3 - Enterprise Security Architecture
===================================================

This package implements an enterprise-grade security architecture using the gateway pattern
with clear separation of concerns:

- SecurityGateway: Handles input/output validation and sanitization
- PolicyEngine: Manages configurable security policies  
- SecureAgent: Core business logic with security integration

Key architectural improvements:
- Defense-in-depth security model
- Policy-driven configuration
- Clear separation of security and business concerns
- Maintains compatibility with vulnerable agent for comparison
"""

from .security_gateway import SecurityGateway
from .policy_engine import PolicyEngine, SecurityLevel, ValidationResult
from .secure_agent import SecureAgent, secure_langchain_agent_run

__all__ = [
    'SecurityGateway',
    'PolicyEngine', 
    'SecurityLevel',
    'ValidationResult',
    'SecureAgent',
    'secure_langchain_agent_run'
]

__version__ = "3.0.0"
