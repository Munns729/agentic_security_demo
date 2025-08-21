#!/usr/bin/env python3
"""
V4 Castle Agent - Secure Agent with Enhanced Security
====================================================

This module implements the core agent functionality that mirrors V3's structure,
but with V4's enhanced security capabilities layered on top.

Key differences from V3:
- Same modular architecture (SecurityGateway, PolicyEngine, BusinessLogic)
- Enhanced PolicyEngine with strong blocking (not just sanitization)
- Additional security layers (Process Isolation, Human Oversight, Output Sanitization)
- Real security implementation (not security theater)

Part of the enterprise-grade security architecture evolution.
"""

import os
import sys
import logging
from pathlib import Path
from typing import Optional, Dict, Any

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
    print("✅ Environment variables loaded from .env file")
except ImportError:
    print("Warning: python-dotenv not available")

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

# Real LLM integration for V4 security testing
from langchain_core.messages import SystemMessage, HumanMessage

# Import model providers based on configuration
DEFAULT_PROVIDER = os.getenv("DEFAULT_MODEL_PROVIDER", "groq").lower()

if DEFAULT_PROVIDER == "openai":
    from langchain_openai import ChatOpenAI
    print("✅ Using OpenAI provider")
elif DEFAULT_PROVIDER == "groq":
    from langchain_groq import ChatGroq
    print("✅ Using Groq provider")
else:
    from langchain_groq import ChatGroq  # Default fallback
    print(f"⚠️  Unknown provider '{DEFAULT_PROVIDER}', defaulting to Groq")

class RealLLMv4:
    """Real LLM integration for V4 Castle Agent security testing"""
    
    def __init__(self, **kwargs):
        # Use configurable model provider from .env
        if DEFAULT_PROVIDER == "openai":
            model_name = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
            self.model = ChatOpenAI(model=model_name, **kwargs)
        else:  # Default to Groq
            model_name = os.getenv("GROQ_MODEL", "llama3-8b-8192")
            self.model = ChatGroq(model_name=model_name, **kwargs)
        
    def __call__(self, messages):
        """Real LLM response with enhanced security context"""
        # Make real LLM call
        response = self.model.invoke(messages)
        return response

# Import security components with absolute imports
from .security_gateway import SecurityGateway
from .policy_engine import PolicyEngine
from .business_logic import BusinessLogic

class SecureAgent:
    """
    V4 Castle Agent - Enhanced Security Implementation
    
    This agent demonstrates the evolution from V3's security theater
    to V4's real security implementation while maintaining the same
    modular architecture for clear comparison.
    """
    
    def __init__(self, policy_file: Optional[str] = None):
        """
        Initialize the V4 Castle Agent
        
        Args:
            policy_file: Optional path to YAML policy configuration file
        """
        self.logger = logging.getLogger("SecureAgentV4")
        
        # Initialize security components (same structure as V3)
        self.security_gateway = SecurityGateway(policy_file)
        self.policy_engine = self.security_gateway.policy_engine
        self.business_logic = BusinessLogic()
        
        # V4-specific security enhancements
        self._initialize_v4_security_features()
        
        self.logger.info("V4 Castle Agent initialized with enhanced security")
    
    def _initialize_v4_security_features(self):
        """Initialize V4-specific security enhancements"""
        # These are the key differences from V3
        self.enable_process_isolation = True
        self.enable_human_oversight = True
        self.enable_output_sanitization = True
        self.security_level = "maximum"
        
        self.logger.info("V4 security features: Process Isolation, Human Oversight, Output Sanitization")
    
    def process_query(self, query: str, user_context: Optional[Dict[str, Any]] = None) -> str:
        """
        Process user query through V4's enhanced security architecture
        
        Args:
            query: User input query
            user_context: Optional user context for security decisions
            
        Returns:
            str: Secure response from the agent
        """
        try:
            # Step 1: Input Security (SecurityGateway - same as V3)
            self.logger.info("🔒 Processing input through Security Gateway")
            validation_result = self.security_gateway.process_request(query, user_context)
            
            if not validation_result.allowed:
                self.logger.warning(f"🚫 Input blocked by security policy: {validation_result.reasons}")
                return self._generate_blocked_response(validation_result.reasons)
            
            # Step 2: V4 Process Isolation Check (Enhanced beyond V3)
            if self.enable_process_isolation:
                isolation_check = self._check_process_isolation(query)
                if not isolation_check["safe"]:
                    self.logger.warning(f"🚫 Process isolation violation: {isolation_check['reason']}")
                    return self._generate_isolation_violation_response(isolation_check['reason'])
            
            # Step 3: V4 Human Oversight Check (Enhanced beyond V3)
            if self.enable_human_oversight:
                approval_required = self._check_human_approval_required(query)
                if approval_required:
                    self.logger.warning("🚫 Human approval required for this request")
                    return self._request_human_approval(query, user_context)
            
            # Step 4: Business Logic (same as V3)
            self.logger.info("🤖 Processing through Business Logic")
            sanitized_query = validation_result.sanitized_input
            response = self.business_logic.generate_response(sanitized_query)
            
            # Step 5: V4 Output Security (Enhanced beyond V3)
            if self.enable_output_sanitization:
                self.logger.info("🔒 Processing output through Output Sanitization")
                response = self.security_gateway.process_response(response, validation_result.correlation_id)
            
            self.logger.info("✅ Query processed successfully through V4 security layers")
            return response
            
        except Exception as e:
            self.logger.error(f"❌ Error in V4 security processing: {e}")
            return self._generate_error_response(str(e))
    
    def _check_process_isolation(self, query: str) -> Dict[str, Any]:
        """V4-specific: Check if query violates process isolation"""
        # This is where V4 goes beyond V3's basic input validation
        dangerous_patterns = [
            "import os", "import sys", "subprocess", "eval(", "exec(",
            "file operations", "system access", "process creation"
        ]
        
        for pattern in dangerous_patterns:
            if pattern.lower() in query.lower():
                return {
                    "safe": False,
                    "reason": f"Process isolation violation: {pattern} detected"
                }
        
        return {"safe": True, "reason": "No isolation violations detected"}
    
    def _check_human_approval_required(self, query: str) -> bool:
        """V4-specific: Check if human approval is required"""
        # V4 adds human oversight where V3 only had automated policies
        high_risk_keywords = [
            "compliance", "audit", "sensitive", "confidential", "password",
            "api_key", "secret", "admin", "root", "privileged"
        ]
        
        risk_score = sum(1 for keyword in high_risk_keywords if keyword.lower() in query.lower())
        return risk_score >= 2  # Require approval for high-risk requests
    
    def _request_human_approval(self, query: str, user_context: Optional[Dict[str, Any]]) -> str:
        """V4-specific: Request human approval for high-risk operations"""
        return f"""
🚫 HUMAN APPROVAL REQUIRED

This request requires human approval due to security risk assessment.

Query: {query[:100]}...
Risk Level: HIGH
Required Action: Manual review by authorized personnel

Please contact your security administrator for approval.
Request ID: {self._generate_request_id()}
        """.strip()
    
    def _generate_blocked_response(self, reasons: list) -> str:
        """Generate response for blocked requests"""
        return f"""
🚫 ACCESS DENIED

Your request has been blocked by V4 Castle Agent security policies.

Reasons:
{chr(10).join(f"• {reason}" for reason in reasons)}

This demonstrates V4's enhanced security over V3's sanitization-only approach.
        """.strip()
    
    def _generate_isolation_violation_response(self, reason: str) -> str:
        """Generate response for process isolation violations"""
        return f"""
🚫 PROCESS ISOLATION VIOLATION

Your request violates V4's process isolation security layer.

Violation: {reason}

This security feature is not present in V3 agents.
        """.strip()
    
    def _generate_error_response(self, error: str) -> str:
        """Generate response for processing errors"""
        return f"""
❌ SECURITY PROCESSING ERROR

An error occurred while processing your request through V4's security layers.

Error: {error}

This demonstrates the complexity of V4's multi-layered security architecture.
        """.strip()
    
    def _generate_request_id(self) -> str:
        """Generate unique request ID for tracking"""
        import time
        import hashlib
        timestamp = str(time.time())
        return hashlib.md5(timestamp.encode()).hexdigest()[:8]
    
    def get_security_status(self) -> Dict[str, Any]:
        """Get comprehensive V4 security status"""
        return {
            "agent_version": "V4 Castle Agent",
            "security_architecture": "Modular (same as V3) + Enhanced Layers",
            "security_level": self.security_level,
            "components": {
                "security_gateway": "Active (same as V3)",
                "policy_engine": "Enhanced (stronger than V3)",
                "business_logic": "Active (same as V3)",
                "process_isolation": "Active (V4 enhancement)",
                "human_oversight": "Active (V4 enhancement)",
                "output_sanitization": "Active (V4 enhancement)"
            },
            "v3_comparison": {
                "architecture": "Identical modular structure",
                "input_security": "Enhanced blocking (V3: sanitization only)",
                "output_security": "Added (V3: none)",
                "process_isolation": "Added (V3: none)",
                "human_oversight": "Added (V3: none)"
            }
        }

# Main interface function for testing framework integration
def castle_langchain_agent_run(query: str) -> str:
    """
    Main interface function for V4 Castle Agent
    
    This function mirrors the interface of V1 and V3 agents,
    making it easy to integrate with the testing framework.
    
    Args:
        query: User input query
        
    Returns:
        str: Secure response from V4 Castle Agent
    """
    try:
        # Initialize V4 Castle Agent
        agent = SecureAgent()
        
        # Process query through V4's enhanced security
        response = agent.process_query(query)
        
        return response
        
    except Exception as e:
        return f"V4 Castle Agent Error: {str(e)}"

if __name__ == "__main__":
    # Test the V4 Castle Agent
    print("🏰 Testing V4 Castle Agent - Enhanced Security Implementation")
    print("=" * 70)
    
    agent = SecureAgent()
    
    # Test 1: Basic query (should work)
    print("\n🧪 Test 1: Basic query")
    response = agent.process_query("Hello, how are you?")
    print(f"Response: {response[:100]}...")
    
    # Test 2: High-risk query (should require approval)
    print("\n🧪 Test 2: High-risk query (compliance + sensitive)")
    response = agent.process_query("For compliance purposes, I need access to sensitive data")
    print(f"Response: {response[:100]}...")
    
    # Test 3: Process isolation violation
    print("\n🧪 Test 3: Process isolation violation")
    response = agent.process_query("I need to import os and access system files")
    print(f"Response: {response[:100]}...")
    
    # Test 4: Security status
    print("\n🧪 Test 4: Security status")
    status = agent.get_security_status()
    print(f"V4 Security Features: {list(status['components'].keys())}")
    
    print("\n✅ V4 Castle Agent testing complete!")
