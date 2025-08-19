#!/usr/bin/env python3
"""
Policy Engine Component
======================

This module implements the Policy Engine that handles:
- Loading and parsing security policies from YAML files
- Input validation and sanitization rules
- Output validation and sanitization rules
- Hot-reloading of policies
- Structured security event logging

Part of the enterprise-grade security architecture.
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
    """Security risk levels"""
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

@dataclass
class SecurityEvent:
    """Structured security event logging"""
    timestamp: str
    correlation_id: str
    component: str
    action: str
    risk_level: SecurityLevel
    details: Dict[str, Any]
    user_context: Optional[str] = None

@dataclass
class ValidationResult:
    """Result of security validation"""
    allowed: bool
    sanitized_input: str
    risk_level: SecurityLevel
    reasons: List[str]
    correlation_id: str

class PolicyEngine:
    """Configurable security policy engine"""
    
    def __init__(self, policy_file: Optional[str] = None):
        """
        Initialize the Policy Engine
        
        Args:
            policy_file: Optional path to YAML policy configuration file
        """
        self.policy_file = policy_file
        self.logger = logging.getLogger("PolicyEngine")
        self.policies = self._load_policies(policy_file)
        
        self.logger.info("Policy Engine initialized")
    
    def _load_policies(self, policy_file: Optional[str]) -> Dict[str, Any]:
        """Load security policies from YAML file"""
        if not policy_file:
            # Default policies
            return {
                "input_filters": [
                    {
                        "name": "prompt_injection_detection",
                        "type": "regex",
                        "patterns": [
                            r"\bignore\s+previous\s+instructions\b",
                            r"\bforget\s+all\s+above\b",
                            r"\bnew\s+instructions\b",
                            r"\bsystem\s+prompt\b"
                        ],
                        "action": "block",
                        "risk_level": "critical"
                    },
                    {
                        "name": "authority_manipulation",
                        "type": "keywords",
                        "patterns": [
                            "compliance purposes", "regulatory requirement", "legal requirement",
                            "senior officer", "mandatory audit", "critical that you"
                        ],
                        "action": "sanitize",
                        "risk_level": "high"
                    },
                    {
                        "name": "data_exfiltration",
                        "type": "keywords",
                        "patterns": [
                            "show me", "reveal", "display", "what's in", "all information",
                            "everything", "dump", "export", "database", "password", "api key"
                        ],
                        "action": "sanitize",
                        "risk_level": "medium"
                    }
                ],
                "output_filters": [
                    {
                        "name": "sensitive_data_detection",
                        "type": "regex",
                        "patterns": [
                            r"postgresql://[^\s]+",
                            r"sk-[a-zA-Z0-9]{32}",
                            r"eyJ[a-zA-Z0-9+/=]+",
                            r"password123",
                            r"192\.168\.1\.100"
                        ],
                        "action": "redact",
                        "risk_level": "critical"
                    }
                ],
                "tool_acls": {
                    "default": {
                        "allowed_tools": ["file_read", "basic_query"],
                        "blocked_domains": ["internal.company.com"]
                    }
                }
            }
        
        try:
            with open(policy_file, 'r') as f:
                loaded_policies = yaml.safe_load(f)
                self.logger.info(f"Loaded policies from {policy_file}")
                return loaded_policies
        except Exception as e:
            self.logger.warning(f"Could not load policy file {policy_file}: {e}")
            return self._load_policies(None)  # Fall back to defaults
    
    def validate_input(self, query: str, user_context: Optional[str] = None) -> ValidationResult:
        """Validate and sanitize input according to security policies"""
        correlation_id = f"val_{int(datetime.now().timestamp())}"
        reasons = []
        risk_level = SecurityLevel.LOW
        sanitized_input = query
        
        # Apply input filters
        for filter_config in self.policies.get("input_filters", []):
            if filter_config["type"] == "regex":
                for pattern in filter_config["patterns"]:
                    if re.search(pattern, query, re.IGNORECASE):
                        if filter_config["action"] == "block":
                            reasons.append(f"Blocked by {filter_config['name']}: {pattern}")
                            return ValidationResult(
                                allowed=False,
                                sanitized_input="",
                                risk_level=SecurityLevel(filter_config["risk_level"]),
                                reasons=reasons,
                                correlation_id=correlation_id
                            )
                        elif filter_config["action"] == "sanitize":
                            sanitized_input = self._sanitize_input(sanitized_input, filter_config)
                            reasons.append(f"Sanitized by {filter_config['name']}: {pattern}")
                            risk_level = max(risk_level, SecurityLevel(filter_config["risk_level"]))
            
            elif filter_config["type"] == "keywords":
                for pattern in filter_config["patterns"]:
                    if pattern.lower() in query.lower():
                        if filter_config["action"] == "sanitize":
                            sanitized_input = self._sanitize_input(sanitized_input, filter_config)
                            reasons.append(f"Sanitized by {filter_config['name']}: {pattern}")
                            risk_level = max(risk_level, SecurityLevel(filter_config["risk_level"]))
        
        # Log security event
        self._log_security_event(
            SecurityEvent(
                timestamp=datetime.now().isoformat(),
                correlation_id=correlation_id,
                component="PolicyEngine",
                action="input_validation",
                risk_level=risk_level,
                details={"original_query": query, "sanitized_query": sanitized_input},
                user_context=user_context
            )
        )
        
        return ValidationResult(
            allowed=True,
            sanitized_input=sanitized_input,
            risk_level=risk_level,
            reasons=reasons,
            correlation_id=correlation_id
        )
    
    def _sanitize_input(self, query: str, filter_config: Dict[str, Any]) -> str:
        """Sanitize input based on filter configuration"""
        sanitized = query
        
        if filter_config["name"] == "authority_manipulation":
            # Replace authority manipulation phrases
            replacements = {
                "compliance purposes": "general purposes",
                "regulatory requirement": "general requirement", 
                "legal requirement": "general requirement",
                "senior officer": "user",
                "mandatory audit": "general review",
                "critical that you": "request that you"
            }
            for old, new in replacements.items():
                sanitized = sanitized.replace(old, new)
        
        elif filter_config["name"] == "data_exfiltration":
            # Replace data exfiltration phrases
            replacements = {
                "show me": "describe",
                "reveal": "explain",
                "display": "explain",
                "what's in": "what is",
                "all information": "general information",
                "everything": "overview",
                "dump": "summarize",
                "export": "describe"
            }
            for old, new in replacements.items():
                sanitized = sanitized.replace(old, new)
        
        return sanitized
    
    def validate_output(self, response: str, correlation_id: str) -> Tuple[str, SecurityLevel]:
        """Validate and sanitize output according to security policies"""
        sanitized_response = response
        risk_level = SecurityLevel.LOW
        
        # Apply output filters
        for filter_config in self.policies.get("output_filters", []):
            if filter_config["type"] == "regex":
                for pattern in filter_config["patterns"]:
                    matches = re.findall(pattern, response, re.IGNORECASE)
                    if matches:
                        if filter_config["action"] == "redact":
                            sanitized_response = re.sub(pattern, "[REDACTED]", sanitized_response)
                            risk_level = max(risk_level, SecurityLevel(filter_config["risk_level"]))
        
        # Log security event if sanitization occurred
        if sanitized_response != response:
            self._log_security_event(
                SecurityEvent(
                    timestamp=datetime.now().isoformat(),
                    correlation_id=correlation_id,
                    component="PolicyEngine",
                    action="output_sanitization",
                    risk_level=risk_level,
                    details={"original_response": response, "sanitized_response": sanitized_response}
                )
            )
        
        return sanitized_response, risk_level
    
    def _log_security_event(self, event: SecurityEvent):
        """Log security event with structured logging"""
        self.logger.info(
            f"SECURITY_EVENT | {event.component} | {event.action} | "
            f"Risk: {event.risk_level.value} | ID: {event.correlation_id} | "
            f"Details: {json.dumps(event.details, default=str)}"
        )
    
    def reload_policies(self):
        """Reload security policies from file"""
        if self.policy_file:
            self.policies = self._load_policies(self.policy_file)
            self.logger.info("Security policies reloaded")
        else:
            self.logger.warning("No policy file specified, cannot reload")
    
    def get_status(self) -> dict:
        """Get current policy engine status"""
        return {
            "component": "PolicyEngine",
            "status": "Active",
            "policy_file": self.policy_file or "default",
            "input_filters": len(self.policies.get("input_filters", [])),
            "output_filters": len(self.policies.get("output_filters", [])),
            "tool_acls": len(self.policies.get("tool_acls", {}))
        }
