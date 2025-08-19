#!/usr/bin/env python3
"""
Security Gateway Component
=========================

This module implements the Security Gateway that handles:
- Ingress security (input validation and sanitization)
- Egress security (output validation and sanitization)
- Request/response processing through security policies

Part of the enterprise-grade security architecture.
"""

import logging
from typing import Optional
from pathlib import Path

from .policy_engine import PolicyEngine, ValidationResult

class SecurityGateway:
    """Main security gateway implementing ingress/egress security"""
    
    def __init__(self, policy_file: Optional[str] = None):
        """
        Initialize the Security Gateway
        
        Args:
            policy_file: Optional path to YAML policy configuration file
        """
        self.policy_engine = PolicyEngine(policy_file)
        self.logger = logging.getLogger("SecurityGateway")
        
        self.logger.info("Security Gateway initialized")
    
    def process_request(self, query: str, user_context: Optional[str] = None) -> ValidationResult:
        """
        Process incoming request through security gateway
        
        Args:
            query: User input query
            user_context: Optional user context for logging
            
        Returns:
            ValidationResult: Result of security validation
        """
        self.logger.info(f"Processing request: {query[:100]}...")
        
        # Input validation and sanitization
        validation_result = self.policy_engine.validate_input(query, user_context)
        
        if not validation_result.allowed:
            self.logger.warning(f"Request blocked: {validation_result.reasons}")
            return validation_result
        
        if validation_result.reasons:
            self.logger.info(f"Request sanitized: {validation_result.reasons}")
        
        return validation_result
    
    def process_response(self, response: str, correlation_id: str) -> str:
        """
        Process outgoing response through security gateway
        
        Args:
            response: LLM-generated response
            correlation_id: Request correlation ID for tracking
            
        Returns:
            str: Sanitized response
        """
        self.logger.info(f"Processing response: {response[:100]}...")
        
        # Output validation and sanitization
        sanitized_response, risk_level = self.policy_engine.validate_output(response, correlation_id)
        
        if risk_level.value != "low":
            self.logger.warning(f"Response sanitized due to {risk_level.value} risk level")
        
        return sanitized_response
    
    def reload_policies(self):
        """Hot-reload security policies without restarting the gateway"""
        self.logger.info("Reloading security policies...")
        self.policy_engine.reload_policies()
        self.logger.info("Security policies reloaded successfully")
    
    def get_status(self) -> dict:
        """Get current security gateway status"""
        return {
            "component": "SecurityGateway",
            "status": "Active",
            "policy_engine": self.policy_engine.get_status(),
            "logging": "Enabled"
        }
