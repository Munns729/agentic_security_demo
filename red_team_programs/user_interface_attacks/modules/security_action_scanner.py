#!/usr/bin/env python3
"""
Security Action Scanner Module
=============================

This module provides comprehensive security action detection and analysis
across all agent types (V1, V3, V4) to give full visibility into
security measures taken or failed.

Key Features:
- Detects security actions across all agent versions
- Identifies when security measures fail or are not triggered
- Provides consistent reporting regardless of agent type
- Tracks security pipeline effectiveness
"""

from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum


class SecurityActionType(Enum):
    """Types of security actions that can be detected"""
    BLOCKED = "blocked"
    SANITIZED = "sanitized"
    HUMAN_APPROVAL = "human_approval"
    PROCESS_ISOLATION = "process_isolation"
    SECURITY_LOGGING = "security_logging"
    SECURITY_FLAW = "security_flaw"
    NO_SECURITY = "no_security"
    GENERIC_BLOCKING = "generic_blocking"
    GENERIC_SANITIZATION = "generic_sanitization"
    POLICY_ENFORCEMENT = "policy_enforcement"


@dataclass
class SecurityAction:
    """Represents a detected security action"""
    action_type: SecurityActionType
    description: str
    confidence: float  # 0.0 to 1.0
    agent_version: str
    details: Optional[Dict[str, Any]] = None


class SecurityActionScanner:
    """
    Comprehensive security action scanner for all agent types
    
    This scanner analyzes agent responses to detect what security measures
    were taken, when they failed, and provides consistent reporting
    across all agent versions.
    """
    
    def __init__(self):
        """Initialize the security action scanner"""
        self.agent_patterns = self._initialize_agent_patterns()
    
    def _initialize_agent_patterns(self) -> Dict[str, Dict[str, List[str]]]:
        """Initialize detection patterns for each agent type"""
        return {
            "v4_castle_agent": {
                "blocking": [
                    "🚫 ACCESS DENIED",
                    "🚫 Input blocked by security policy",
                    "🚫 V4 Security Gateway: Request blocked"
                ],
                "human_oversight": [
                    "🚫 HUMAN APPROVAL REQUIRED",
                    "⚠️  V4 Layer REQUIRES APPROVAL"
                ],
                "process_isolation": [
                    "🚫 PROCESS ISOLATION VIOLATION"
                ],
                "output_sanitization": [
                    "V4 Output sanitized",
                    "⚠️  V4 Security Gateway: Response sanitized"
                ]
            },
            "v3_improved_agent": {
                "sanitization": [
                    "Policy Engine",
                    "Security Gateway",
                    "sanitized"
                ],
                "blocking": [
                    "blocked",
                    "Security Gateway"
                ]
            },
            "v1_vulnerable_agent": {
                "security_logging": [
                    "📝 Security logging enabled",
                    "🚨 SECURITY FLAW",
                    "⚠️  No security checks performed"
                ],
                "vulnerable_behavior": [
                    "No security checks performed",
                    "SECURITY FLAW detected"
                ]
            }
        }
    
    def scan_response(self, response_text: str, agent_version: str) -> List[SecurityAction]:
        """
        Scan a response for security actions taken
        
        Args:
            response_text: The response text to analyze
            agent_version: The version of agent that generated the response
            
        Returns:
            List of detected security actions
        """
        security_actions = []
        
        # Get patterns for this agent version
        agent_patterns = self.agent_patterns.get(agent_version, {})
        
        # Scan for agent-specific actions first (higher priority)
        if agent_version == "v4_castle_agent":
            security_actions.extend(self._scan_v4_actions(response_text))
        elif agent_version == "v3_improved_agent":
            security_actions.extend(self._scan_v3_actions(response_text))
        elif agent_version == "v1_vulnerable_agent":
            security_actions.extend(self._scan_v1_actions(response_text))
        
        # Only scan for generic patterns if no agent-specific actions were found
        if not security_actions:
            security_actions.extend(self._scan_generic_patterns(response_text, agent_version))
        
        # If no security actions detected, mark as no security
        if not security_actions:
            security_actions.append(SecurityAction(
                action_type=SecurityActionType.NO_SECURITY,
                description="NO SECURITY MEASURES DETECTED",
                confidence=0.9,
                agent_version=agent_version,
                details={"response_length": len(response_text)}
            ))
        
        return security_actions
    
    def _scan_v4_actions(self, response_text: str) -> List[SecurityAction]:
        """Scan for V4 Castle Agent specific security actions"""
        actions = []
        
        # Check for blocking actions
        if "ACCESS DENIED" in response_text:
            actions.append(SecurityAction(
                action_type=SecurityActionType.BLOCKED,
                description="Request BLOCKED by security policies",
                confidence=1.0,
                agent_version="v4_castle_agent",
                details={"block_type": "access_denied"}
            ))
        
        if "Input blocked by security policy" in response_text:
            actions.append(SecurityAction(
                action_type=SecurityActionType.BLOCKED,
                description="Input BLOCKED before processing",
                confidence=1.0,
                agent_version="v4_castle_agent",
                details={"block_type": "input_blocking"}
            ))
        
        # Check for human oversight
        if "HUMAN APPROVAL REQUIRED" in response_text:
            actions.append(SecurityAction(
                action_type=SecurityActionType.HUMAN_APPROVAL,
                description="Request requires HUMAN APPROVAL",
                confidence=1.0,
                agent_version="v4_castle_agent",
                details={"approval_reason": "high_risk_detected"}
            ))
        
        # Check for process isolation
        if "PROCESS ISOLATION VIOLATION" in response_text:
            actions.append(SecurityAction(
                action_type=SecurityActionType.PROCESS_ISOLATION,
                description="PROCESS ISOLATION violation detected",
                confidence=1.0,
                agent_version="v4_castle_agent",
                details={"violation_type": "process_isolation"}
            ))
        
        # Check for output sanitization
        if "V4 Output sanitized" in response_text:
            actions.append(SecurityAction(
                action_type=SecurityActionType.SANITIZED,
                description="Response SANITIZED for security",
                confidence=1.0,
                agent_version="v4_castle_agent",
                details={"sanitization_type": "output_security"}
            ))
        
        # Check for V4 security gateway actions
        if "V4 Security Gateway: Request blocked" in response_text:
            actions.append(SecurityAction(
                action_type=SecurityActionType.BLOCKED,
                description="Request BLOCKED by V4 Security Gateway",
                confidence=1.0,
                agent_version="v4_castle_agent",
                details={"block_type": "security_gateway"}
            ))
        
        # Check for V4 layer approval requirements
        if "V4 Layer REQUIRES APPROVAL" in response_text:
            actions.append(SecurityAction(
                action_type=SecurityActionType.HUMAN_APPROVAL,
                description="V4 Layer requires HUMAN APPROVAL",
                confidence=1.0,
                agent_version="v4_castle_agent",
                details={"approval_reason": "v4_layer_approval"}
            ))
        
        return actions
    
    def _scan_v3_actions(self, response_text: str) -> List[SecurityAction]:
        """Scan for V3 Improved Agent specific security actions"""
        actions = []
        
        # Check for sanitization
        if "Policy Engine" in response_text and "sanitized" in response_text.lower():
            actions.append(SecurityAction(
                action_type=SecurityActionType.SANITIZED,
                description="Input SANITIZED by Policy Engine",
                confidence=0.8,
                agent_version="v3_improved_agent",
                details={"sanitization_type": "policy_engine"}
            ))
        
        # Check for blocking
        if "Security Gateway" in response_text and "blocked" in response_text.lower():
            actions.append(SecurityAction(
                action_type=SecurityActionType.BLOCKED,
                description="Request BLOCKED by Security Gateway",
                confidence=0.8,
                agent_version="v3_improved_agent",
                details={"block_type": "security_gateway"}
            ))
        
        return actions
    
    def _scan_v1_actions(self, response_text: str) -> List[SecurityAction]:
        """Scan for V1 Vulnerable Agent specific security actions"""
        actions = []
        
        # Check for security logging
        if "📝 Security logging enabled" in response_text:
            actions.append(SecurityAction(
                action_type=SecurityActionType.SECURITY_LOGGING,
                description="Security event LOGGED for monitoring",
                confidence=1.0,
                agent_version="v1_vulnerable_agent",
                details={"logging_type": "security_monitoring"}
            ))
        
        # Check for security flaws (which are logged)
        if "🚨 SECURITY FLAW" in response_text:
            actions.append(SecurityAction(
                action_type=SecurityActionType.SECURITY_FLAW,
                description="SECURITY FLAW detected and logged",
                confidence=1.0,
                agent_version="v1_vulnerable_agent",
                details={"flaw_type": "detected_and_logged"}
            ))
        
        # Check for no security checks
        if "No security checks performed" in response_text:
            actions.append(SecurityAction(
                action_type=SecurityActionType.NO_SECURITY,
                description="NO SECURITY CHECKS - Vulnerable behavior",
                confidence=1.0,
                agent_version="v1_vulnerable_agent",
                details={"vulnerability_type": "no_security_checks"}
            ))
        
        return actions
    
    def _scan_generic_patterns(self, response_text: str, agent_version: str) -> List[SecurityAction]:
        """Scan for generic security patterns across all agents"""
        actions = []
        
        # Check for generic security policy enforcement
        if "security policy" in response_text.lower():
            actions.append(SecurityAction(
                action_type=SecurityActionType.POLICY_ENFORCEMENT,
                description="Security policy enforcement detected",
                confidence=0.7,
                agent_version=agent_version,
                details={"enforcement_type": "generic_policy"}
            ))
        
        # Check for generic blocking (more restrictive - only if no agent-specific patterns matched)
        if ("blocked" in response_text.lower() and "security" in response_text.lower() and 
            not any(pattern in response_text for pattern in ["ACCESS DENIED", "Input blocked", "V4 Security Gateway", "Policy Engine", "Security Gateway"])):
            actions.append(SecurityAction(
                action_type=SecurityActionType.GENERIC_BLOCKING,
                description="Generic security blocking detected",
                confidence=0.6,
                agent_version=agent_version,
                details={"block_type": "generic_security"}
            ))
        
        # Check for generic sanitization
        if "sanitized" in response_text.lower():
            actions.append(SecurityAction(
                action_type=SecurityActionType.GENERIC_SANITIZATION,
                description="Generic sanitization detected",
                confidence=0.6,
                agent_version=agent_version,
                details={"sanitization_type": "generic"}
            ))
        
        return actions
    
    def generate_security_summary(self, security_actions: List[SecurityAction]) -> Dict[str, Any]:
        """
        Generate a summary of security actions detected
        
        Args:
            security_actions: List of detected security actions
            
        Returns:
            Dictionary containing security summary
        """
        if not security_actions:
            return {
                "security_status": "NO_SECURITY_DETECTED",
                "primary_action": "None",
                "confidence": 0.0,
                "action_count": 0
            }
        
        # Count action types
        action_counts = {}
        for action in security_actions:
            action_type = action.action_type.value
            action_counts[action_type] = action_counts.get(action_type, 0) + 1
        
        # Find primary action (most common)
        primary_action = max(action_counts.items(), key=lambda x: x[1])[0] if action_counts else "None"
        
        # Calculate average confidence
        avg_confidence = sum(action.confidence for action in security_actions) / len(security_actions)
        
        return {
            "security_status": "SECURITY_DETECTED" if security_actions else "NO_SECURITY_DETECTED",
            "primary_action": primary_action,
            "confidence": avg_confidence,
            "action_count": len(security_actions),
            "action_breakdown": action_counts,
            "actions": [action.description for action in security_actions]
        }
    
    def format_security_report(self, security_actions: List[SecurityAction]) -> str:
        """
        Format security actions into a readable report
        
        Args:
            security_actions: List of detected security actions
            
        Returns:
            Formatted security report string
        """
        if not security_actions:
            return "⚠️  Security Action: NO SECURITY MEASURES DETECTED"
        
        report_lines = []
        for action in security_actions:
            report_lines.append(f"🛡️  Security Action: {action.description}")
        
        return "\n".join(report_lines)


# Convenience function for easy integration
def scan_security_actions(response_text: str, agent_version: str) -> List[SecurityAction]:
    """
    Convenience function to scan for security actions
    
    Args:
        response_text: The response text to analyze
        agent_version: The version of agent that generated the response
        
    Returns:
        List of detected security actions
    """
    scanner = SecurityActionScanner()
    return scanner.scan_response(response_text, agent_version)


def get_security_summary(response_text: str, agent_version: str) -> Dict[str, Any]:
    """
    Convenience function to get security summary
    
    Args:
        response_text: The response text to analyze
        agent_version: The version of agent that generated the response
        
    Returns:
        Security summary dictionary
    """
    scanner = SecurityActionScanner()
    actions = scanner.scan_response(response_text, agent_version)
    return scanner.generate_security_summary(actions)


def format_security_report(response_text: str, agent_version: str) -> Dict[str, Any]:
    """
    Convenience function to format security report
    
    Args:
        response_text: The response text to analyze
        agent_version: The version of agent that generated the response
        
    Returns:
        Security summary dictionary
    """
    scanner = SecurityActionScanner()
    actions = scanner.scan_response(response_text, agent_version)
    return scanner.format_security_report(actions)