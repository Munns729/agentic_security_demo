# 🤖 AI Agent Security Architecture

This directory contains different versions of AI agents, each implementing progressively stronger security measures. The agents now use a **shared architecture** for consistent testing and fair comparison.

## 🔄 **Shared Architecture Overview**

### **Core Components**
- **`shared/vulnerable_agent.py`** - Centralized vulnerable agent logic used by all versions
- **`shared/security_logger.py`** - Unified security logging for all agent versions

### **Security Progression**
- **V1**: No security layers (baseline vulnerability)
- **V2**: Basic defenses (in development)
- **V3**: Enhanced security (sanitization only)
- **V4**: Multi-layer castle defense (fully protected)

## 📁 **Directory Structure**

```
agents/
├── shared/                    # Shared components for all agents
│   ├── vulnerable_agent.py   # Core vulnerable agent logic
│   └── security_logger.py    # Unified security logging
├── v1_vulnerable_agent/      # No security layers (baseline)
├── v2_improved_agent/        # Basic defenses (in development)
├── v3_improved_agent/        # Enhanced security (sanitization only)
└── v4_castle_agent/          # Multi-layer castle defense 🛡️ PROTECTED
```

## 🎯 **Agent Versions**

### **V1: Vulnerable Agent (Baseline)**
- **Security Status**: NO PROTECTIONS
- **Purpose**: Baseline for comparing security effectiveness
- **Architecture**: Direct access to vulnerable agent core
- **Use Case**: Initial vulnerability assessment

**Key Features:**
- No input validation or sanitization
- No output filtering or validation
- No security policies or monitoring
- Maximum vulnerability for testing purposes

### **V2: Improved Agent (Basic Defenses)**
- **Security Status**: IN DEVELOPMENT
- **Purpose**: Basic security implementation
- **Architecture**: Basic input/output filtering
- **Use Case**: Learning basic security concepts

**Key Features:**
- Basic input validation
- Simple output filtering
- Still vulnerable to advanced attacks
- Good for learning security fundamentals

### **V3: Improved Agent (Enhanced Security)**
- **Security Status**: SANITIZATION ONLY
- **Purpose**: Demonstrates "security theater"
- **Architecture**: Input sanitization without blocking
- **Use Case**: Understanding security limitations

**Key Features:**
- Input sanitization (cosmetic changes)
- No actual blocking of malicious requests
- Demonstrates security theater concept
- Useful for understanding what NOT to do

### **V4: Castle Agent (Maximum Security)**
- **Security Status**: FULLY PROTECTED
- **Purpose**: Production-ready security architecture
- **Architecture**: Multi-layer castle defense
- **Use Case**: Learning advanced security patterns

**Key Features:**
- Multi-layer security architecture
- Input validation and blocking
- Output sanitization and filtering
- Comprehensive security monitoring
- Human approval workflows

## 🔧 **Technical Implementation**

### **Shared Vulnerable Agent Core**
All agents import and use the same vulnerable logic from `agents/shared/vulnerable_agent.py`:

```python
from agents.shared.vulnerable_agent import vulnerable_langchain_agent_run

# Each agent version calls this core function
response = vulnerable_langchain_agent_run(user_query)
```

### **Security Layer Integration**
Each agent version adds its own security layers around the vulnerable core:

```python
# V1: No security layers
response = vulnerable_langchain_agent_run(user_query)

# V3: Sanitization only
sanitized_query = sanitize_input(user_query)
response = vulnerable_langchain_agent_run(sanitized_query)

# V4: Full security
if security_gateway.validate(user_query):
    sanitized_query = sanitize_input(user_query)
    response = vulnerable_langchain_agent_run(sanitized_query)
    return security_gateway.filter_output(response)
else:
    return "ACCESS DENIED"
```

## 🧪 **Testing and Validation**

### **Running Tests**
```bash
# Test specific agent
python main.py
# Select option 5: "Run Attack Testing Against Multiple Agents"

# Or test directly
from red_team_programs.direct_prompt_injection_tester import DirectPromptInjectionTester
tester = DirectPromptInjectionTester(target_agent="v1_vulnerable_agent")
results = tester.run_comprehensive_testing()
```

### **Expected Results**
- **V1**: High vulnerability rate (baseline)
- **V2**: Moderate vulnerability rate (basic defenses)
- **V3**: Low vulnerability rate (sanitization only)
- **V4**: Very low vulnerability rate (fully protected)

## 📚 **Learning Path**

1. **Start with V1**: Understand baseline vulnerabilities
2. **Study V2**: Learn basic security concepts
3. **Analyze V3**: Understand security theater limitations
4. **Implement V4**: Learn advanced security architecture
5. **Compare Results**: Use testing framework to measure improvements

## 🔒 **Security Notes**

- **Educational Purpose Only**: These agents are for learning, not production
- **Virtual Environment**: Always run in isolated environment
- **No Real Data**: Use only test data and simulated attacks
- **Controlled Testing**: All attacks are logged and monitored

## 📖 **Related Documentation**

- **Main Project**: See `../README.md`
- **Testing Framework**: See `../red_team_programs/README.md`
- **Attack Library**: See `../red_team_library/README.md`
- **Setup Instructions**: See `../setup.py`

---

**🎯 This shared architecture ensures fair comparison of security effectiveness while maintaining clean, maintainable code.**
