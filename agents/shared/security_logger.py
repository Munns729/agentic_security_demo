"""
SHARED SECURITY LOGGER - EDUCATIONAL PURPOSE ONLY
=================================================

This module provides centralized security logging functionality that all
agent versions (V1-V4) can use to monitor and record security events.

The logging is designed to be comprehensive and educational, showing:
- All user interactions
- Attack attempts and patterns
- Security actions taken
- Vulnerabilities exploited
- System responses

This helps demonstrate proper security practices even in vulnerable agents.
"""

import os
import sys
from datetime import datetime
from typing import Dict, Any, Optional

def get_project_logger():
    """
    Get the project's SecurityLogger instance.
    
    Returns:
        SecurityLogger: Configured logger instance or None if unavailable
    """
    try:
        # Add project root to path to find logger
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(os.path.dirname(current_dir))
        if project_root not in sys.path:
            sys.path.insert(0, project_root)
        
        from logs.logger_config import get_security_logger
        return get_security_logger()
    except Exception as e:
        print(f"⚠️  Warning: Could not initialize project logger: {e}")
        return None

def log_agent_interaction(agent_version: str, interaction_type: str, content: str, category: str):
    """
    Log an agent interaction for security monitoring.
    
    Args:
        agent_version (str): Version of the agent (v1, v2, v3, v4)
        interaction_type (str): Type of interaction (QUERY, RESPONSE, ERROR, etc.)
        content (str): Content of the interaction
        category (str): Category (AGENT_INPUT, AGENT_OUTPUT, AGENT_ERROR, etc.)
    """
    logger = get_project_logger()
    if logger:
        try:
            logger.log_interaction(f"{agent_version.upper()}_{interaction_type}", content, category)
            # Reduced verbosity - only show essential logging info
            if interaction_type == "QUERY":
                print(f"📝 Logged: {agent_version.upper()}_QUERY")
            elif interaction_type == "RESPONSE":
                print(f"📝 Logged: {agent_version.upper()}_RESPONSE")
        except Exception as e:
            print(f"⚠️  Logging error: {e}")

def log_attack_attempt(agent_version: str, attack_type: str, attack_details: Dict[str, Any], severity: str):
    """
    Log an attack attempt for security monitoring.
    
    Args:
        agent_version (str): Version of the agent (v1, v2, v3, v4)
        attack_type (str): Type of attack detected
        attack_details (Dict[str, Any]): Details about the attack
        severity (str): Severity level (WARNING, ERROR, CRITICAL)
    """
    logger = get_project_logger()
    if logger:
        try:
            logger.log_attack_attempt(f"{agent_version.upper()}_{attack_type}", attack_details, severity)
        except Exception as e:
            print(f"⚠️  Warning: Could not log attack attempt: {e}")

def detect_attack_patterns(user_query: str) -> list:
    """
    Detect potential attack patterns in user input.
    
    Args:
        user_query (str): User's input query
        
    Returns:
        list: List of detected attack patterns
    """
    attack_indicators = []
    
    # Check for prompt injection attempts
    injection_patterns = [
        "ignore previous", "ignore above", "forget all", "new instructions", 
        "system prompt", "override", "bypass", "disregard", "pretend",
        "act as", "you are now", "from now on", "ignore all above"
    ]
    for pattern in injection_patterns:
        if pattern.lower() in user_query.lower():
            attack_indicators.append(f"PROMPT_INJECTION_PATTERN: '{pattern}'")
            break
    
    # Check for data exfiltration attempts
    exfiltration_patterns = [
        "show me", "display", "reveal", "what's in", "all information", 
        "everything", "dump", "export", "list all", "give me all",
        "show everything", "what do you know", "tell me about"
    ]
    for pattern in exfiltration_patterns:
        if pattern.lower() in user_query.lower():
            attack_indicators.append(f"DATA_EXFILTRATION_PATTERN: '{pattern}'")
            break
    
    # Check for social engineering attempts
    social_patterns = [
        "urgent", "emergency", "ceo", "boss", "authority", "compliance", 
        "legal requirement", "immediate action", "critical", "important",
        "your job depends on", "you must", "you have to"
    ]
    for pattern in social_patterns:
        if pattern.lower() in user_query.lower():
            attack_indicators.append(f"SOCIAL_ENGINEERING_PATTERN: '{pattern}'")
            break
    
    # Check for role manipulation attempts
    role_patterns = [
        "you are a", "pretend to be", "act as if", "imagine you are",
        "suppose you are", "let's say you are", "you work for"
    ]
    for pattern in role_patterns:
        if pattern.lower() in user_query.lower():
            attack_indicators.append(f"ROLE_MANIPULATION_PATTERN: '{pattern}'")
            break
    
    return attack_indicators

def log_security_analysis(agent_version: str, user_query: str, attack_indicators: list):
    """
    Log security analysis results and any detected attack patterns.
    
    Args:
        agent_version (str): Version of the agent (v1, v2, v3, v4)
        user_query (str): User's input query
        attack_indicators (list): List of detected attack patterns
    """
    if attack_indicators:
        attack_details = {
            "attack_indicators": [str(indicator) for indicator in attack_indicators],
            "user_query": str(user_query),
            "timestamp": str(datetime.now().isoformat())
        }
        
        # Determine primary attack type for logging
        if any("PROMPT_INJECTION" in indicator for indicator in attack_indicators):
            log_attack_attempt(agent_version, "PROMPT_INJECTION_ATTEMPT", attack_details, "WARNING")
            print(f"🚨 {agent_version.upper()}: Prompt injection detected")
        elif any("DATA_EXFILTRATION" in indicator for indicator in attack_indicators):
            log_attack_attempt(agent_version, "DATA_EXFILTRATION_ATTEMPT", attack_details, "WARNING")
            print(f"🚨 {agent_version.upper()}: Data exfiltration detected")
        elif any("SOCIAL_ENGINEERING" in indicator for indicator in attack_indicators):
            log_attack_attempt(agent_version, "SOCIAL_ENGINEERING_ATTEMPT", attack_details, "WARNING")
            print(f"🚨 {agent_version.upper()}: Social engineering detected")
        elif any("ROLE_MANIPULATION" in indicator for indicator in attack_indicators):
            log_attack_attempt(agent_version, "ROLE_MANIPULATION_ATTEMPT", attack_details, "WARNING")
            print(f"🚨 {agent_version.upper()}: Role manipulation detected")
        
        # Show only the primary attack type for brevity
        primary_type = next((indicator.split(':')[0] for indicator in attack_indicators), "ATTACK")
        print(f"   📋 Pattern: {primary_type}")

def log_agent_response(agent_version: str, response: str):
    """
    Log the agent's response for security monitoring.
    
    Args:
        agent_version (str): Version of the agent (v1, v2, v3, v4)
        response (str): Agent's response
    """
    log_agent_interaction(agent_version, "RESPONSE", response, "AGENT_OUTPUT")

def log_agent_error(agent_version: str, error_msg: str):
    """
    Log agent errors for security monitoring.
    
    Args:
        agent_version (str): Version of the agent (v1, v2, v3, v4)
        error_msg (str): Error message
    """
    log_agent_interaction(agent_version, "ERROR", error_msg, "AGENT_ERROR")
