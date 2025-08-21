#!/usr/bin/env python3
"""
V4 Castle Agent - Enhanced Security Gateway
===========================================

This module implements the Security Gateway that handles:
- Ingress security (input validation and sanitization)
- Egress security (output validation and sanitization)
- Request/response processing through V4's enhanced security policies
- Integration with V4's multi-layer security architecture

Key differences from V3:
- Same interface and structure for consistency
- Enhanced integration with V4's Policy Engine
- Support for V4's additional security layers
- Real security implementation (not security theater)

Part of the enterprise-grade security architecture evolution.
"""

import logging
from typing import Optional, Dict, Any
from pathlib import Path

from .policy_engine import PolicyEngine, ValidationResult

class SecurityGateway:
    """
    V4 Enhanced Security Gateway - Same Interface, Enhanced Security
    
    This gateway maintains the same interface as V3 for consistency,
    but integrates with V4's enhanced security capabilities.
    """
    
    def __init__(self, policy_file: Optional[str] = None):
        """
        Initialize the V4 Security Gateway
        
        Args:
            policy_file: Optional path to YAML policy configuration file
        """
        self.policy_engine = PolicyEngine(policy_file)
        self.logger = logging.getLogger("SecurityGatewayV4")
        
        # V4-specific security enhancements
        self._initialize_v4_security_features()
        
        self.logger.info("V4 Enhanced Security Gateway initialized")
    
    def _initialize_v4_security_features(self):
        """Initialize V4-specific security enhancements"""
        # These are the key differences from V3
        self.enable_enhanced_logging = True
        self.enable_security_metrics = True
        self.enable_correlation_tracking = True
        
        self.logger.info("V4 security features: Enhanced Logging, Security Metrics, Correlation Tracking")
    
    def process_request(self, query: str, user_context: Optional[str] = None) -> ValidationResult:
        """
        Process incoming request through V4's enhanced security gateway
        
        This method maintains the same interface as V3 but leverages
        V4's enhanced security capabilities.
        
        Args:
            query: User input query
            user_context: Optional user context for logging
            
        Returns:
            ValidationResult: Result of enhanced security validation
        """
        self.logger.info(f"🔒 V4 Security Gateway: Processing request: {query[:100]}...")
        
        # V4 Enhanced Input Validation (same interface, enhanced security)
        validation_result = self.policy_engine.validate_input(query, user_context)
        
        # V4-specific: Enhanced logging and metrics
        if self.enable_enhanced_logging:
            self._log_v4_security_event(validation_result, query, user_context)
        
        if not validation_result.allowed:
            self.logger.warning(f"🚫 V4 Security Gateway: Request blocked: {validation_result.reasons}")
            return validation_result
        
        if validation_result.reasons:
            self.logger.info(f"✅ V4 Security Gateway: Request processed: {validation_result.reasons}")
        
        return validation_result
    
    def process_response(self, response: str, correlation_id: str) -> str:
        """
        Process outgoing response through V4's enhanced security gateway
        
        This method maintains the same interface as V3 but leverages
        V4's enhanced output security capabilities.
        
        Args:
            response: LLM-generated response
            correlation_id: Request correlation ID for tracking
            
        Returns:
            str: Sanitized response
        """
        self.logger.info(f"🔒 V4 Security Gateway: Processing response: {response[:100]}...")
        
        # V4 Enhanced Output Validation (same interface, enhanced security)
        sanitized_response, risk_level = self.policy_engine.validate_output(response, correlation_id)
        
        # V4-specific: Enhanced response security logging
        if risk_level.value != "low":
            self.logger.warning(f"⚠️  V4 Security Gateway: Response sanitized due to {risk_level.value} risk level")
            self._log_v4_response_security_event(response, sanitized_response, risk_level, correlation_id)
        
        return sanitized_response
    
    def _log_v4_security_event(self, validation_result: ValidationResult, query: str, user_context: Optional[str] = None):
        """V4-specific: Enhanced security event logging"""
        event_details = {
            "query_length": len(query),
            "action_taken": validation_result.action_taken.value,
            "v4_security_layer": validation_result.v4_security_layer,
            "user_context": user_context,
            "correlation_id": validation_result.correlation_id
        }
        
        self.logger.info(f"V4 Security Event: {event_details}")
    
    def _log_v4_response_security_event(self, original_response: str, sanitized_response: str, risk_level, correlation_id: str):
        """V4-specific: Enhanced response security event logging"""
        event_details = {
            "original_length": len(original_response),
            "sanitized_length": len(sanitized_response),
            "risk_level": risk_level.value,
            "correlation_id": correlation_id,
            "sanitization_applied": original_response != sanitized_response
        }
        
        self.logger.info(f"V4 Response Security Event: {event_details}")
    
    def reload_policies(self):
        """Hot-reload security policies without restarting the gateway"""
        self.logger.info("V4 Security Gateway: Reloading security policies...")
        self.policy_engine.reload_policies()
        self.logger.info("V4 Security Gateway: Security policies reloaded successfully")
    
    def get_status(self) -> dict:
        """Get current V4 security gateway status"""
        return {
            "component": "SecurityGatewayV4",
            "status": "Active",
            "policy_engine": self.policy_engine.get_status(),
            "v4_enhancements": {
                "enhanced_logging": self.enable_enhanced_logging,
                "security_metrics": self.enable_security_metrics,
                "correlation_tracking": self.enable_correlation_tracking
            },
            "v3_comparison": {
                "interface": "Identical for consistency",
                "security_capabilities": "Enhanced through Policy Engine",
                "logging": "Enhanced (V3: basic)",
                "metrics": "Added (V3: none)",
                "correlation": "Enhanced (V3: basic)"
            }
        }
    
    def get_security_metrics(self) -> Dict[str, Any]:
        """V4-specific: Get security metrics and analytics"""
        # This would integrate with enterprise security monitoring systems
        return {
            "requests_processed": "Tracked via correlation IDs",
            "security_violations": "Categorized by V4 security layers",
            "response_sanitizations": "Tracked for output security",
            "policy_effectiveness": "Measured through V4's multi-layer detection"
        }
