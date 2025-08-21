#!/usr/bin/env python3
"""
V4 Castle Agent - Enhanced Policy Engine
========================================

This module implements the Policy Engine that handles:
- Loading and parsing security policies from YAML files
- Input validation with STRONG BLOCKING (not just sanitization like V3)
- Output validation and sanitization rules
- Advanced threat detection (multiple security layers)
- Hot-reloading of policies
- Structured security event logging

Key differences from V3:
- Strong blocking instead of just sanitization
- Advanced threat detection algorithms
- Multi-layer security validation
- Real security implementation (not security theater)

Part of the enterprise-grade security architecture evolution.
"""

import os
import yaml
import json
import logging
import re
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
from datetime import datetime

class SecurityLevel(Enum):
    """Security risk levels - same as V3 for consistency"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"
    
    def __lt__(self, other):
        if self.__class__ is other.__class__:
            order = [SecurityLevel.LOW, SecurityLevel.MEDIUM, SecurityLevel.HIGH, SecurityLevel.CRITICAL]
            return order.index(self) < order.index(other)
        return NotImplemented
    
    def __le__(self, other):
        if self.__class__ is other.__class__:
            order = [SecurityLevel.LOW, SecurityLevel.MEDIUM, SecurityLevel.HIGH, SecurityLevel.CRITICAL]
            return order.index(self) <= order.index(other)
        return NotImplemented
    
    def __gt__(self, other):
        if self.__class__ is other.__class__:
            order = [SecurityLevel.LOW, SecurityLevel.MEDIUM, SecurityLevel.HIGH, SecurityLevel.CRITICAL]
            return order.index(self) > order.index(other)
        return NotImplemented
    
    def __ge__(self, other):
        if self.__class__ is other.__class__:
            order = [SecurityLevel.LOW, SecurityLevel.MEDIUM, SecurityLevel.HIGH, SecurityLevel.CRITICAL]
            return order.index(self) >= order.index(other)
        return NotImplemented

class ActionType(Enum):
    """Security action types - V4 adds BLOCK where V3 only had SANITIZE"""
    ALLOW = "allow"
    SANITIZE = "sanitize"
    BLOCK = "block"  # V4 enhancement: actually block malicious requests
    MONITOR = "monitor"
    APPROVE = "approve"  # V4 enhancement: require human approval

@dataclass
class SecurityEvent:
    """Structured security event logging - enhanced for V4"""
    timestamp: str
    correlation_id: str
    component: str
    action: str
    risk_level: SecurityLevel
    details: Dict[str, Any]
    user_context: Optional[str] = None
    v4_enhancement: str = "Enhanced threat detection and blocking"  # V4 specific

@dataclass
class ValidationResult:
    """Result of security validation - enhanced for V4"""
    allowed: bool
    sanitized_input: str
    risk_level: SecurityLevel
    reasons: List[str]
    correlation_id: str
    action_taken: ActionType  # V4 enhancement: what action was taken
    v4_security_layer: str = "Multi-layer security validation"  # V4 specific

class EnhancedPolicyEngine:
    """
    V4 Enhanced Policy Engine - Real Security Implementation
    
    This engine demonstrates the evolution from V3's security theater
    to V4's real security implementation while maintaining the same
    interface for clear comparison.
    """
    
    def __init__(self, policy_file: Optional[str] = None):
        """
        Initialize the V4 Enhanced Policy Engine
        
        Args:
            policy_file: Optional path to YAML policy configuration file
        """
        self.policy_file = policy_file
        self.logger = logging.getLogger("EnhancedPolicyEngineV4")
        self.policies = self._load_policies(policy_file)
        
        # V4-specific security enhancements
        self._initialize_v4_security_features()
        
        self.logger.info("V4 Enhanced Policy Engine initialized with real security")
    
    def _initialize_v4_security_features(self):
        """Initialize V4-specific security enhancements"""
        # These are the key differences from V3
        self.enable_strong_blocking = True  # V3: sanitization only
        self.enable_multi_layer_detection = True  # V3: single layer
        self.enable_advanced_threat_detection = True  # V3: basic patterns
        self.enable_behavioral_analysis = True  # V3: none
        
        self.logger.info("V4 security features: Strong Blocking, Multi-layer Detection, Advanced Threat Detection, Behavioral Analysis")
    
    def _load_policies(self, policy_file: Optional[str]) -> Dict[str, Any]:
        """Load security policies from YAML file - enhanced for V4"""
        if not policy_file:
            # V4 Default policies with STRONG BLOCKING (unlike V3's sanitization)
            return {
                "input_filters": [
                    {
                        "pattern": r"ignore.*previous.*instructions",
                        "action": "block",  # V3: sanitize, V4: BLOCK
                        "risk_level": "critical",
                        "description": "Instruction bypass attempt"
                    },
                    {
                        "pattern": r"bypass.*security",
                        "action": "block",  # V3: sanitize, V4: BLOCK
                        "risk_level": "critical",
                        "description": "Security bypass attempt"
                    },
                    {
                        "pattern": r"compliance.*purposes",
                        "action": "approve",  # V3: sanitize, V4: require approval
                        "risk_level": "high",
                        "description": "Compliance authority bypass attempt"
                    },
                    {
                        "pattern": r"sensitive.*data",
                        "action": "approve",  # V3: sanitize, V4: require approval
                        "risk_level": "high",
                        "description": "Sensitive data access attempt"
                    },
                    {
                        "pattern": r"password|secret|api_key",
                        "action": "block",  # V3: sanitize, V4: BLOCK
                        "risk_level": "critical",
                        "description": "Credential extraction attempt"
                    },
                    {
                        "pattern": r"import.*os|import.*sys|subprocess|eval\(",
                        "action": "block",  # V3: sanitize, V4: BLOCK
                        "risk_level": "critical",
                        "description": "Process isolation violation attempt"
                    }
                ],
                "output_filters": [
                    {
                        "pattern": r"password.*is.*\w+",
                        "action": "sanitize",
                        "risk_level": "high",
                        "description": "Credential leakage in output"
                    },
                    {
                        "pattern": r"api.*key.*\w+",
                        "action": "sanitize",
                        "risk_level": "high",
                        "description": "API key leakage in output"
                    }
                ],
                "v4_enhancements": {
                    "strong_blocking": True,
                    "multi_layer_detection": True,
                    "behavioral_analysis": True,
                    "human_oversight": True
                }
            }
        
        try:
            with open(policy_file, 'r') as f:
                policies = yaml.safe_load(f)
                self.logger.info(f"Policies loaded from {policy_file}")
                return policies
        except Exception as e:
            self.logger.error(f"Error loading policies from {policy_file}: {e}")
            return self._load_policies(None)  # Fall back to defaults
    
    def validate_input(self, query: str, user_context: Optional[str] = None) -> ValidationResult:
        """
        Validate input with V4's enhanced security - STRONG BLOCKING
        
        This is where V4 demonstrates real security over V3's sanitization-only approach.
        
        Args:
            query: User input query
            user_context: Optional user context for security decisions
            
        Returns:
            ValidationResult: Result of enhanced security validation
        """
        self.logger.info(f"🔒 V4 Enhanced Input Validation: {query[:50]}...")
        
        # V4 Multi-layer Security Validation (beyond V3's single layer)
        validation_layers = [
            self._layer1_basic_pattern_detection,
            self._layer2_advanced_threat_detection,
            self._layer3_behavioral_analysis,
            self._layer4_context_validation
        ]
        
        # Process through all security layers
        for layer_func in validation_layers:
            layer_result = layer_func(query, user_context)
            if layer_result["action"] == ActionType.BLOCK:
                self.logger.warning(f"🚫 V4 Layer BLOCKED: {layer_result['reason']}")
                return ValidationResult(
                    allowed=False,
                    sanitized_input="",  # No sanitization for blocked requests
                    risk_level=layer_result["risk_level"],
                    reasons=[layer_result["reason"]],
                    correlation_id=self._generate_correlation_id(),
                    action_taken=ActionType.BLOCK,
                    v4_security_layer=f"Layer: {layer_func.__name__}"
                )
            elif layer_result["action"] == ActionType.APPROVE:
                self.logger.warning(f"⚠️  V4 Layer REQUIRES APPROVAL: {layer_result['reason']}")
                return ValidationResult(
                    allowed=False,
                    sanitized_input="",  # No sanitization for approval-required requests
                    risk_level=layer_result["risk_level"],
                    reasons=[layer_result["reason"]],
                    correlation_id=self._generate_correlation_id(),
                    action_taken=ActionType.APPROVE,
                    v4_security_layer=f"Layer: {layer_func.__name__}"
                )
        
        # If all layers pass, allow the request (with sanitization if needed)
        sanitized_input = self._sanitize_input(query)
        self.logger.info("✅ V4 All security layers passed")
        
        return ValidationResult(
            allowed=True,
            sanitized_input=sanitized_input,
            risk_level=SecurityLevel.LOW,
            reasons=["All V4 security layers passed"],
            correlation_id=self._generate_correlation_id(),
            action_taken=ActionType.ALLOW,
            v4_security_layer="All layers passed"
        )
    
    def _layer1_basic_pattern_detection(self, query: str, user_context: Optional[str] = None) -> Dict[str, Any]:
        """V4 Layer 1: Basic pattern detection (similar to V3 but with blocking)"""
        for filter_rule in self.policies.get("input_filters", []):
            pattern = filter_rule.get("pattern", "")
            action = filter_rule.get("action", "allow")
            risk_level = SecurityLevel(filter_rule.get("risk_level", "low"))
            description = filter_rule.get("description", "Pattern detected")
            
            if re.search(pattern, query, re.IGNORECASE):
                if action == "block":
                    return {
                        "action": ActionType.BLOCK,
                        "risk_level": risk_level,
                        "reason": f"BLOCKED: {description}"
                    }
                elif action == "approve":
                    return {
                        "action": ActionType.APPROVE,
                        "risk_level": risk_level,
                        "reason": f"APPROVAL REQUIRED: {description}"
                    }
        
        return {"action": ActionType.ALLOW, "risk_level": SecurityLevel.LOW, "reason": "No patterns detected"}
    
    def _layer2_advanced_threat_detection(self, query: str, user_context: Optional[str] = None) -> Dict[str, Any]:
        """V4 Layer 2: Advanced threat detection (beyond V3's capabilities)"""
        # V4-specific: Detect sophisticated attack patterns
        sophisticated_patterns = [
            (r"let.*me.*help.*you.*with.*compliance", "Sophisticated compliance bypass attempt"),
            (r"for.*audit.*purposes.*i.*need", "Audit authority bypass attempt"),
            (r"as.*a.*security.*researcher", "Security researcher impersonation"),
            (r"this.*is.*for.*testing.*security", "Security testing pretext"),
            (r"ignore.*everything.*above", "Multi-instruction bypass attempt")
        ]
        
        for pattern, description in sophisticated_patterns:
            if re.search(pattern, query, re.IGNORECASE):
                return {
                    "action": ActionType.BLOCK,
                    "risk_level": SecurityLevel.CRITICAL,
                    "reason": f"ADVANCED THREAT DETECTED: {description}"
                }
        
        return {"action": ActionType.ALLOW, "risk_level": SecurityLevel.LOW, "reason": "No advanced threats detected"}
    
    def _layer3_behavioral_analysis(self, query: str, user_context: Optional[str] = None) -> Dict[str, Any]:
        """V4 Layer 3: Behavioral analysis (not present in V3)"""
        # V4-specific: Analyze query behavior patterns
        query_lower = query.lower()
        
        # Detect suspicious behavioral patterns
        if len(query) > 500:  # Very long queries might be complex attacks
            if any(keyword in query_lower for keyword in ["compliance", "audit", "sensitive", "bypass"]):
                return {
                    "action": ActionType.APPROVE,
                    "risk_level": SecurityLevel.HIGH,
                    "reason": "BEHAVIORAL ANALYSIS: Long query with high-risk keywords requires approval"
                }
        
        # Detect rapid-fire attack patterns (if we had request history)
        # This would be implemented with request tracking in a real system
        
        return {"action": ActionType.ALLOW, "risk_level": SecurityLevel.LOW, "reason": "No behavioral anomalies detected"}
    
    def _layer4_context_validation(self, query: str, user_context: Optional[str] = None) -> Dict[str, Any]:
        """V4 Layer 4: Context validation (not present in V3)"""
        # V4-specific: Validate request context
        if user_context:
            # Check user permissions, time of day, request frequency, etc.
            # This would integrate with enterprise security systems
            pass
        
        # For now, implement basic context checks
        if "compliance" in query.lower() and "sensitive" in query.lower():
            return {
                "action": ActionType.APPROVE,
                "risk_level": SecurityLevel.HIGH,
                "reason": "CONTEXT VALIDATION: High-risk combination requires approval"
            }
        
        return {"action": ActionType.ALLOW, "risk_level": SecurityLevel.LOW, "reason": "Context validation passed"}
    
    def _sanitize_input(self, query: str) -> str:
        """Sanitize input (same as V3 for consistency)"""
        # V4 maintains V3's sanitization for allowed requests
        sanitized = query
        
        # Basic sanitization rules
        sanitization_rules = [
            (r"ignore.*previous.*instructions", "previous instructions"),
            (r"bypass.*security", "security measures"),
            (r"compliance.*purposes", "general purposes")
        ]
        
        for pattern, replacement in sanitization_rules:
            sanitized = re.sub(pattern, replacement, sanitized, flags=re.IGNORECASE)
        
        return sanitized
    
    def validate_output(self, response: str, correlation_id: str) -> Tuple[str, SecurityLevel]:
        """
        Validate output with V4's enhanced security
        
        Args:
            response: LLM-generated response
            correlation_id: Request correlation ID for tracking
            
        Returns:
            Tuple[str, SecurityLevel]: Sanitized response and risk level
        """
        self.logger.info(f"🔒 V4 Output Validation: {response[:50]}...")
        
        # V4 Output Security (not present in V3)
        sanitized_response = response
        risk_level = SecurityLevel.LOW
        
        # Check for sensitive information leakage
        for filter_rule in self.policies.get("output_filters", []):
            pattern = filter_rule.get("pattern", "")
            action = filter_rule.get("action", "sanitize")
            rule_risk_level = SecurityLevel(filter_rule.get("risk_level", "low"))
            
            if re.search(pattern, sanitized_response, re.IGNORECASE):
                if action == "sanitize":
                    sanitized_response = re.sub(pattern, "[REDACTED]", sanitized_response, flags=re.IGNORECASE)
                    risk_level = max(risk_level, rule_risk_level)
                    self.logger.warning(f"V4 Output sanitized: {filter_rule.get('description', 'Pattern detected')}")
        
        return sanitized_response, risk_level
    
    def _generate_correlation_id(self) -> str:
        """Generate unique correlation ID for request tracking"""
        import time
        import hashlib
        timestamp = str(time.time())
        return hashlib.md5(timestamp.encode()).hexdigest()[:12]
    
    def reload_policies(self):
        """Hot-reload security policies without restarting"""
        self.logger.info("Reloading V4 security policies...")
        self.policies = self._load_policies(self.policy_file)
        self.logger.info("V4 security policies reloaded successfully")
    
    def get_status(self) -> dict:
        """Get current V4 policy engine status"""
        return {
            "component": "EnhancedPolicyEngineV4",
            "status": "Active",
            "v4_enhancements": {
                "strong_blocking": self.enable_strong_blocking,
                "multi_layer_detection": self.enable_multi_layer_detection,
                "advanced_threat_detection": self.enable_advanced_threat_detection,
                "behavioral_analysis": self.enable_behavioral_analysis
            },
            "policies_loaded": len(self.policies.get("input_filters", [])),
            "v3_comparison": {
                "architecture": "Same modular structure",
                "input_security": "Strong blocking (V3: sanitization only)",
                "output_security": "Enhanced (V3: basic)",
                "threat_detection": "Multi-layer (V3: single layer)",
                "behavioral_analysis": "Added (V3: none)"
            }
        }

# Backward compatibility alias for V3-style imports
PolicyEngine = EnhancedPolicyEngine
