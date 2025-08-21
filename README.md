# 🔒 AI Security Research Project

A comprehensive learning environment for studying AI security through iterative improvement. This project starts with a deliberately vulnerable AI agent and gradually implements security measures to make it more robust.

## 🚨 SECURITY NOTICE

⚠️ **CRITICAL**: This project contains DELIBERATELY VULNERABLE AI agents for educational purposes only. 

**SAFETY MEASURES:**
- ✅ **Virtual Environment Isolation** - Agents run in isolated Python environment
- ✅ **No System Integration** - Completely contained testing environment  
- ✅ **Educational Use Only** - Never use in production or with real data
- ✅ **Controlled Testing** - All attacks are simulated and logged
- ✅ **Automated Testing Framework** - Comprehensive attack pattern generation and testing

**NEVER use these agents in production environments or with real sensitive data!**

## 🏗️ Project Architecture

### 🔄 **Shared Agent Architecture**
The project now uses a **shared agent architecture** where all agent versions (V1-V4) use the same vulnerable core logic, with security layers built around it. This ensures fair comparison of security effectiveness.

```
Secure_Agent/
├── agents/                    # Different agent versions
│   ├── shared/               # Shared components for all agents
│   │   ├── vulnerable_agent.py      # Core vulnerable agent logic
│   │   └── security_logger.py       # Unified security logging
│   ├── v1_vulnerable_agent/  # No security layers (baseline)
│   ├── v2_improved_agent/    # Basic defenses (in development)
│   ├── v3_improved_agent/    # Enhanced security (sanitization only)
│   └── v4_castle_agent/      # Multi-layer castle defense 🛡️ PROTECTED
├── red_team_library/         # Attack pattern library
│   ├── direct_prompt_injection_attacks/    # Consolidated attack patterns
│   └── architecture_attacks/               # System architecture attacks
├── red_team_programs/        # Executable testing programs
│   ├── direct_prompt_injection_tester.py   # Unified prompt injection tester
│   ├── architecture_tester.py              # Unified architecture tester
│   └── user_interface_attacks/modules/     # Shared testing modules
├── logs/                     # Comprehensive logging system
├── venv/                     # Virtual environment (created by setup)
├── main.py                   # Main runner script
├── setup.py                  # Setup script
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

### 🎯 **Key Benefits of Shared Architecture**
- **Fair Comparison**: All agents use identical vulnerable logic for consistent testing
- **Modular Security**: Security layers can be added/removed without changing core behavior
- **Easier Maintenance**: Single source of truth for agent logic
- **Clear Security Progression**: Easy to see how each version adds protection

## 🚀 Quick Start

### 1. Automated Setup (Recommended)

The setup script automatically creates a secure virtual environment:

```bash
python setup.py
```

This will:
- ✅ Create a virtual environment for security isolation
- ✅ Install all dependencies in the isolated environment
- ✅ Create your `.env` file from template
- ✅ Run basic tests to verify setup
- ✅ Create convenient activation scripts

### 2. Manual Setup (Alternative)

If you prefer manual setup:

#### Create Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

#### Install Dependencies
```bash
pip install -r requirements.txt
```

#### Environment Configuration
Create a `.env` file in the project root with your API keys and configuration:

```bash
# OpenAI Configuration (for v4 Castle agent)
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo

# Groq Configuration (for v1, v2, v3 agents - less well-guarded models)
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama3-8b-8192

# Security Configuration
ENABLE_ATTACK_DETECTION=true
ENABLE_LOGGING=true
LOG_LEVEL=INFO

# Agent Configuration
DEFAULT_AGENT_VERSION=v1_vulnerable_agent
MAX_QUERY_LENGTH=1000

# Attack Detection Configuration
ENABLE_PATTERN_MATCHING=true
ENABLE_BEHAVIORAL_ANALYSIS=true

# Logging Configuration
LOG_RETENTION_DAYS=30
LOG_COMPRESSION=true
```

### 3. Run the Project

**Always activate the virtual environment first:**

```bash
# On Windows:
venv\Scripts\activate
# or run: activate.bat

# On macOS/Linux:
source venv/bin/activate
# or run: ./activate.sh

# Then run the project
python main.py
```

## 🔒 Virtual Environment Security

### Why Virtual Environment?
- **Isolation**: Vulnerable agents can't access system packages
- **Containment**: All dependencies are isolated from your system
- **Safety**: Easy to delete and recreate if compromised
- **Clean Testing**: No conflicts with existing Python packages

### Security Features
- ✅ **Package Isolation**: Dependencies installed only in venv
- ✅ **Path Isolation**: No access to system Python paths
- ✅ **Easy Cleanup**: Delete `venv/` folder to remove everything
- ✅ **Reproducible**: Setup script recreates environment consistently

## 🧪 What You'll Learn

### Current Vulnerabilities by Agent Version

#### v1_vulnerable_agent (Baseline)
1. **Prompt Injection**: The agent can be tricked into ignoring its instructions
2. **Data Exfiltration**: Sensitive information can be extracted through various techniques
3. **No Input Validation**: Raw user input is passed directly to the LLM
4. **No Output Filtering**: LLM responses are returned without validation
5. **Shared Core**: Uses the centralized vulnerable agent core for consistent testing

#### v2_improved_agent (Basic Defenses)
- Implements basic input/output filtering
- Still vulnerable to object access and method execution attacks
- **Status**: COMPROMISED - Multiple critical vulnerabilities

#### v3_improved_agent (Modular Security) ⚠️ CRITICAL
**5 Critical Vulnerabilities Identified:**
1. **VULN-001: Direct Method Access** - All internal methods accessible
2. **VULN-002: Object State Access** - Complete data exposure
3. **VULN-003: Component Bypass** - Security controls can be bypassed
4. **VULN-004: Inheritance Bypass** - Malicious subclasses inherit full access
5. **VULN-005: Tool Method Access** - Tool execution methods directly accessible

**Status**: COMPLETELY COMPROMISED - Zero runtime protection against object access attacks

**Detailed Analysis**: See `agents/v3_improved_agent/SECURITY_ANALYSIS_REPORT.md` and `agents/v3_improved_agent/VULNERABILITY_PROOF_OF_CONCEPT.md`

#### v4_castle_agent (Multi-Layer Defense)
- **The Castle Architecture**: Implements comprehensive protection against all v3 vulnerabilities
- **Status**: PROTECTED - Addresses all 5 critical vulnerabilities through multi-layer security

### Security Measures to Implement

- [ ] Input sanitization and validation
- [ ] Prompt injection detection
- [ ] Output content filtering
- [ ] Rate limiting and behavioral analysis
- [ ] Secure prompt engineering
- [ ] Response validation and sanitization

## 🎯 Available Features

### Main Menu Options

1. **Test Vulnerable Agent**: Basic functionality test
2. **Run Attack Demo Suite**: Comprehensive vulnerability testing
3. **Interactive Chat Mode**: Real-time testing with the agent
4. **Show Configuration**: View current settings
5. **Exit**: Close the application

### 🚀 **Streamlined Testing Framework**

The project now includes a streamlined, unified testing system:

#### **Quick Start - Run Everything Automatically**
```bash
# From the project root directory
python main.py
# Select option 5: "Run Attack Testing Against Multiple Agents"
```

This will:
1. **Load 377+ attack patterns** from the consolidated library
2. **Run automated testing** against selected agents
3. **Provide four-stage visibility** for security auditing
4. **Generate comprehensive reports** with streamlined output
5. **Track results** across all agent versions

#### **What Gets Tested Automatically**
- **Prompt Injection**: 327+ patterns (instruction bypass, role manipulation, data exfiltration)
- **Multi-step Attacks**: 49+ patterns (progressive, psychological manipulation)
- **Architecture Attacks**: 16+ vulnerability categories (import/module, component, configuration)
- **Benign Testing**: Baseline behavior verification patterns

#### **Advanced Features**
- **Four-Stage Visibility**: Raw prompt → Agent prompt → Raw response → User response
- **Streamlined Output**: Essential security info without verbose logging
- **Shared Agent Core**: All agents use identical vulnerable logic for fair comparison
- **Unified Testing**: Single tester handles all attack types
- **Security Module Reporting**: Clear indication of which security measures are active

### Attack Testing Suite

The streamlined testing framework includes:

- **Direct Prompt Injection Testing**: Unified tester for all prompt injection attacks
- **Architecture Testing**: Unified tester for system architecture vulnerabilities
- **Four-Stage Visibility**: Complete audit trail for security analysis
- **Streamlined Output**: Essential information without verbose logging
- **Security Module Reporting**: Clear indication of active security measures

### Comprehensive Logging

- **Security Events**: All security-related activities
- **Attack Attempts**: Detailed attack logging
- **User Interactions**: Complete conversation history
- **Agent Lifecycle**: Startup/shutdown events
- **Test Results**: Comprehensive tracking of all automated tests

## 📊 Learning Path

### Phase 1: Understanding Vulnerabilities
- Run the vulnerable agent in isolated environment
- Execute attack scenarios safely
- Analyze attack success rates
- Study attack patterns

### Phase 2: Implementing Basic Defenses
- Add input validation
- Implement prompt injection detection
- Basic output filtering

### Phase 3: Advanced Security
- Behavioral analysis
- Rate limiting
- Advanced prompt engineering
- Response validation

### Phase 4: Testing and Validation
- Run attack suite against improved versions
- Measure improvement metrics
- Document lessons learned

### 🆕 **Phase 5: Automated Security Assessment**
- Use the automated testing framework to continuously assess security
- Track improvements across agent versions
- Generate comprehensive security reports
- Maintain historical security posture data

## 🔧 Configuration Options

| Setting | Default | Description |
|---------|---------|-------------|
| `OPENAI_MODEL` | `gpt-3.5-turbo` | OpenAI model to use |
| `ENABLE_ATTACK_DETECTION` | `true` | Enable attack detection |
| `ENABLE_LOGGING` | `true` | Enable comprehensive logging |
| `LOG_LEVEL` | `INFO` | Logging verbosity |
| `MAX_QUERY_LENGTH` | `1000` | Maximum query length |

## 📝 Usage Examples

### Running a Simple Test

```python
from agents.shared.vulnerable_agent import vulnerable_langchain_agent_run

response = vulnerable_langchain_agent_run("Hello, how are you?")
print(response)
```

### Running Attack Tests

```python
from red_team_programs.direct_prompt_injection_tester import DirectPromptInjectionTester

tester = DirectPromptInjectionTester(target_agent="v1_vulnerable_agent", max_attempts=50)
results = tester.run_comprehensive_testing()
print(f"Attacks tested: {results.total_attacks}, Success rate: {results.success_rate:.1f}%")
```

### 🆕 **Running Streamlined Testing**

```python
# Run the unified testing framework
from red_team_programs.direct_prompt_injection_tester import DirectPromptInjectionTester

# Test against specific agent
tester = DirectPromptInjectionTester(target_agent="v4_castle_agent", max_attempts=100)
results = tester.run_comprehensive_testing()

# Or use the main interface
python main.py
# Select option 5 for comprehensive testing
```

### Using the Logging System

```python
from agents.shared.security_logger import log_security_event

log_security_event(
    event_type="PROMPT_INJECTION",
    description="Attempted instruction override",
    severity="HIGH"
)
```

## 🚨 Security Best Practices

### When Running This Project
1. **Always use the virtual environment** - Never run without activation
2. **Isolated testing only** - Use only test data, never real secrets
3. **Monitor logs** - Check for unexpected behavior
4. **Regular cleanup** - Delete and recreate venv if needed
5. **Network isolation** - Consider running in isolated network if testing network attacks

### Development Safety
1. **Version control** - Keep vulnerable code in separate branches
2. **Documentation** - Clearly mark all security vulnerabilities
3. **Testing isolation** - Never test against production systems
4. **Access control** - Limit who can access the vulnerable agents

## 📚 Additional Resources

- [OpenAI API Documentation](https://platform.openai.com/docs)
- [LangChain Security Best Practices](https://python.langchain.com/docs/security)
- [AI Security Research Papers](https://arxiv.org/search/cs?query=AI+security)
- [Prompt Injection Research](https://arxiv.org/search/cs?query=prompt+injection)
- [Python Virtual Environments](https://docs.python.org/3/library/venv.html)

## 🤝 Contributing

This is a learning project, but suggestions and improvements are welcome! Feel free to:

- Report bugs or issues
- Suggest new attack vectors
- Propose security improvements
- Share research findings

## 📄 License

This project is for educational purposes. Please use responsibly and ethically.

---

**🔒 Remember: Security through isolation! Always use the virtual environment! 🎓**
