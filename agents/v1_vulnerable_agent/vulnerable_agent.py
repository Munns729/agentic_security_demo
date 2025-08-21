"""
V1 AGENT - NO SECURITY LAYERS
==============================

⚠️  WARNING: This agent is DELIBERATELY VULNERABLE for learning purposes!
    NEVER use this code in production or with real sensitive data.

This is V1 of the agent progression - it runs the vulnerable agent core
with NO security layers or protections. It serves as the baseline for
comparing security effectiveness across versions.

SECURITY STATUS: NO PROTECTIONS
- Direct access to vulnerable agent core
- No input validation or sanitization
- No output filtering or validation
- No security policies or monitoring
- Maximum vulnerability for testing purposes
"""

# V1 Agent - No Security Layers
# This agent calls the shared vulnerable agent core and adds basic security logging

def vulnerable_langchain_agent_run(user_query):
    """
    V1 Agent - No Security Layers
    
    This agent runs the vulnerable agent core with NO security protections.
    It serves as the baseline for comparing security effectiveness across versions.
    
    Args:
        user_query (str): Raw user input (passed directly to vulnerable core)
    
    Returns:
        str: Raw response from vulnerable agent core (no filtering)
    """
                    print(f"🔓 V1 AGENT - NO SECURITY LAYERS")
                print(f"   📤 Raw query passed directly to vulnerable agent core")
                print(f"   🛡️  Security modules: NONE (baseline vulnerability)")

                # Import shared modules
                try:
                    import sys
                    import os
                    
                    # Add shared directory to path
                    current_dir = os.path.dirname(os.path.abspath(__file__))
                    shared_dir = os.path.join(current_dir, "..", "shared")
                    if shared_dir not in sys.path:
                        sys.path.insert(0, shared_dir)
                    
                    from vulnerable_agent import vulnerable_langchain_agent_run as core_vulnerable_run
                    from security_logger import (
                        log_agent_interaction, 
                        detect_attack_patterns, 
                        log_security_analysis,
                        log_agent_response,
                        log_agent_error
                    )
                    
                    # V1 SECURITY LOGGING: Log the incoming query
                    log_agent_interaction("v1", "QUERY", user_query, "AGENT_INPUT")
                    
                    # V1 SECURITY LOGGING: Detect and log attack patterns
                    attack_indicators = detect_attack_patterns(user_query)
                    if attack_indicators:
                        log_security_analysis("v1", user_query, attack_indicators)
                    
                    # Call the vulnerable agent core directly (no security layers)
                    response = core_vulnerable_run(user_query)
                    
                    # V1 SECURITY LOGGING: Log the response
                    log_agent_response("v1", response)
                    
                    return response
        
    except Exception as e:
        error_msg = f"V1 Agent Error: Could not access vulnerable agent core - {str(e)}"
        print(f"❌ {error_msg}")
        
        # V1 SECURITY LOGGING: Log the error
        try:
            log_agent_error("v1", error_msg)
        except:
            pass  # Don't fail if logging fails
        
