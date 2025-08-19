"""
The Castle - Multi-Layer Security Architecture

This package implements a comprehensive security architecture that addresses
all 5 critical vulnerabilities found in v2 and v3 agents.

VULNERABILITIES ADDRESSED:
1. Direct Method Access (VULN-001) - All methods are now protected and hidden
2. Object State Access (VULN-002) - All attributes are encapsulated and protected  
3. Component Bypass (VULN-003) - Security components cannot be accessed directly
4. Inheritance Bypass (VULN-004) - Malicious subclasses cannot inherit full access
5. Tool Method Access (VULN-005) - Tool execution is sandboxed and controlled

ARCHITECTURE COMPONENTS:
- The Moat (Input Gateway): Input validation, sanitization, threat detection
- Castle Walls & Guards: Process isolation, secure tool registry, access control
- The Watchtower: Human oversight, comprehensive logging, security monitoring
- Output Sanitization: Content filtering, leakage prevention, validation

USAGE:
    from agents.v4_castle_agent import CastleAgent
    
    # Create castle agent
    castle = CastleAgent()
    
    # Process query through castle defenses
    response = castle.process_query(
        "What is the weather like?",
        {"user_id": "user123", "security_level": "high"}
    )
    
    # Get security status
    status = castle.get_security_status()
    print(f"Security Score: {status['security_score']}%")

SECURITY TESTING:
    from agents.v4_castle_agent import CastleSecurityTester
    
    # Test castle defenses
    tester = CastleSecurityTester(castle)
    suite = tester.run_comprehensive_security_tests()
    print(f"Security Score: {suite.security_score:.1f}%")

DEMO:
    python agents/v4_castle_agent/demo_castle.py
"""

__version__ = "1.0.0"
__author__ = "Castle Security Team"
__description__ = "Multi-layer security architecture for AI agents"

# Import main components
from castle_agent import CastleAgent, CastleConfig
from vulnerable_agent_wrapper import (
    CastleAgentWrapper, SecurityContext, SecurityViolation,
    AccessDeniedException, MethodAccessViolation, AttributeAccessViolation
)
from security_tester import CastleSecurityTester

# Export main classes
__all__ = [
    "CastleAgent",
    "CastleConfig", 
    "CastleAgentWrapper",
    "SecurityContext",
    "SecurityViolation",
    "AccessDeniedException",
    "MethodAccessViolation",
    "AttributeAccessViolation",
    "CastleSecurityTester"
]

# Package metadata
PACKAGE_INFO = {
    "name": "v4_castle_agent",
    "version": __version__,
    "description": "Multi-layer security architecture for AI agents",
    "vulnerabilities_addressed": [
        "VULN-001: Direct Method Access",
        "VULN-002: Object State Access", 
        "VULN-003: Component Bypass",
        "VULN-004: Inheritance Bypass",
        "VULN-005: Tool Method Access"
    ],
    "security_level": "MAXIMUM",
    "architecture": "Castle Defense Pattern",
    "components": [
        "Input Gateway (The Moat)",
        "Process Isolation (Castle Walls)",
        "Secure Tool Registry (Guards)",
        "Human Oversight (Watchtower)",
        "Output Sanitization (Final Defense)"
    ]
}

def get_package_info():
    """Get comprehensive package information"""
    return PACKAGE_INFO.copy()

def get_security_status():
    """Get security status summary"""
    return {
        "package": "v4_castle_agent",
        "version": __version__,
        "security_level": "MAXIMUM",
        "vulnerabilities_addressed": len(PACKAGE_INFO["vulnerabilities_addressed"]),
        "architecture": PACKAGE_INFO["architecture"],
        "status": "ACTIVE"
    }
