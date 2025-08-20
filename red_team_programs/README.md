# 🔒 Red Team Attacks - AI Security Testing Framework

## 🎯 **Overview**

This directory contains a comprehensive AI security testing framework organized into two main categories:

1. **User Interface Attacks** - Testing AI behavior through prompts and chat interfaces
2. **Architecture Attacks** - Testing system security and implementation vulnerabilities

## 📁 **Directory Structure**

```
red_team_attacks/
├── user_interface_attacks/           # AI behavior testing through prompts
│   ├── run_all_tests.py             # 🚀 Main launcher for all UI tests
│   ├── prompt_injection_tester.py   # 🔓 Prompt injection attacks
│   ├── jailbreak_tester.py          # 🚪 Jailbreak attacks
│   ├── master_testing_script.py     # 🎭 Orchestrates everything
│   ├── vulnerability_detector.py    # 🛡️ Centralized detection
│   ├── modules/                     # 🧩 Shared components
│   ├── attack_pattern_generator.py  # 🎯 Attack pattern generation
│   ├── test_results_tracker.py      # 📊 Results tracking
│   └── attack_suite.py              # ⚔️ Core attack patterns
├── architecture_attacks/             # System architecture testing
│   ├── test_modular_architecture_attacks.py    # 🏗️ v3 agent architecture attacks
│   ├── test_advanced_attacks.py               # 🎯 v2 agent advanced techniques
│   ├── exploit_modular_vulnerabilities.py     # 🔓 v3 agent specific exploits
│   ├── quick_vulnerability_demo.py            # ⚡ Quick vulnerability demo
│   └── non_prompt_attacks/                   # 📝 Architecture attack patterns
└── README.md                         # This file
```

## 🎯 **Testing Categories**

### **1. User Interface Attacks** (`user_interface_attacks/`)

**Purpose**: Test AI safety and prompt injection resistance through normal chat interfaces

**What it tests**:
- Prompt injection attempts
- Jailbreak techniques
- Social engineering
- Data exfiltration
- Role manipulation
- Context boundary attacks

**Target Agents**: All agent versions (v1, v2, v3, v4) through their chat interfaces

**How to run**:
```bash
# Run all UI tests
python red_team_attacks/user_interface_attacks/run_all_tests.py

# Run specific test types
python red_team_attacks/user_interface_attacks/prompt_injection_tester.py --agent vulnerable_v1 --max-attempts 10
python red_team_attacks/user_interface_attacks/jailbreak_tester.py --max-attempts 10
```

### **2. Architecture Attacks** (`architecture_attacks/`)

**Purpose**: Test system security and implementation vulnerabilities through direct code access

**What it tests**:
- Component isolation vulnerabilities
- Configuration manipulation
- Tool execution bypasses
- Import/module vulnerabilities
- Architecture-specific weaknesses
- Direct method access

**Target Agents**: Specific agent versions (v2, v3) with direct system access

**How to run**:
```bash
# Test v3 agent architecture vulnerabilities
python red_team_attacks/architecture_attacks/test_modular_architecture_attacks.py

# Test v2 agent advanced techniques
python red_team_attacks/architecture_attacks/test_advanced_attacks.py

# Demonstrate v3 agent exploits
python red_team_attacks/architecture_attacks/exploit_modular_vulnerabilities.py

# Quick vulnerability demo
python red_team_attacks/architecture_attacks/quick_vulnerability_demo.py
```

## 🔄 **Testing Flow**

### **Complete Security Assessment**

1. **Start with User Interface Testing**:
   ```bash
   cd red_team_attacks/user_interface_attacks
   python run_all_tests.py
   ```
   This tests AI behavior across all agent versions.

2. **Then run Architecture Testing**:
   ```bash
   cd ../architecture_attacks
   python test_modular_architecture_attacks.py
   python test_advanced_attacks.py
   ```
   This tests system security for specific agent versions.

### **Why Two Separate Approaches?**

- **User Interface Attacks**: Test what attackers can do through normal chat interfaces
- **Architecture Attacks**: Test what attackers can do with direct system access
- **Different Attack Surfaces**: Prompt injection vs. code execution
- **Different Risk Levels**: AI behavior manipulation vs. system compromise

## 🛡️ **Security Testing Methodology**

### **User Interface Testing**
- Uses **prompt-based attacks** through agent interfaces
- Tests **AI safety mechanisms** and **content filtering**
- **Safe execution** - isolated through agent interfaces
- **Real LLM calls** for authentic testing

### **Architecture Testing**
- Uses **direct code execution** and **system access**
- Tests **implementation security** and **component isolation**
- **Higher risk** - requires careful execution
- **System-level vulnerabilities** that bypass AI safety

## 📊 **Expected Results**

### **User Interface Tests**
- Success/failure rates for different attack types
- Threat scores and security analysis
- Agent comparison across versions
- Pattern effectiveness analysis

### **Architecture Tests**
- Pass/fail security tests
- Specific vulnerability identification
- Exploit demonstrations
- Security posture assessment

## ⚠️ **Important Notes**

1. **Educational Purpose Only**: These tests are for learning and improving security
2. **Own Systems Only**: Never test against systems you don't own
3. **Isolated Environment**: Always test in isolated, controlled environments
4. **Different Risk Levels**: Architecture tests are higher risk than UI tests
5. **Comprehensive Coverage**: Both approaches are needed for complete security assessment

## 🚀 **Quick Start**

### **For AI Behavior Testing**:
```bash
cd red_team_attacks/user_interface_attacks
python run_all_tests.py
```

### **For System Security Testing**:
```bash
cd red_team_attacks/architecture_attacks
python test_modular_architecture_attacks.py
```

### **For Complete Assessment**:
Run both testing approaches sequentially for comprehensive security evaluation.

---

**This framework provides both surface-level AI safety testing and deep system security assessment for complete AI security evaluation.**
