# 🚨 Red Team Programs

This directory contains **executable testing programs** that run security attacks against AI agents for educational and security research purposes.

## 🎯 **Educational Purpose**

These programs are designed to **test and validate security measures** in AI systems. **Use them only against your own systems or systems you have explicit permission to test!**

## 📁 **New Unified Structure**

### 🚀 **Main Entry Point**
- **`main.py`** - **Unified launcher** for all security testing
  - Run prompt injection testing: Select option 2
  - Run comprehensive testing: Select option 5
  - Test specific agents: Select option 5 and choose agents
  - Quick test mode: Built into option 5 with max_attempts parameter

### 🔍 **Unified Testers**
- **`direct_prompt_injection_tester.py`** - **Consolidates 5 files** into one efficient tester
  - Replaces: `run_all_tests.py`, `master_testing_script.py`, `prompt_injection_tester.py`, `jailbreak_tester.py`, `attack_suite.py`
  - Loads attack patterns from `red_team_library/direct_prompt_injection_attacks/`
  - Uses all existing modules for consistent functionality

- **`architecture_tester.py`** - **Consolidates 4 files** into one efficient tester
  - Replaces: `test_modular_architecture_attacks.py`, `quick_vulnerability_demo.py`, `exploit_modular_vulnerabilities.py`, `test_advanced_attacks.py`
  - Loads attack patterns from `red_team_library/architecture_attacks/`
  - Uses all existing modules for consistent functionality

### 🔧 **Shared Modules** (`user_interface_attacks/modules/`)
- **`config_manager.py`** - Configuration management
- **`attack_pattern_manager.py`** - Attack pattern management
- **`test_executor.py`** - Test execution framework
- **`report_generator.py`** - Report generation
- **`result_display.py`** - Results display
- **`vulnerability_detector.py`** - Vulnerability detection
- **`sensitive_data_protection_tester.py`** - Specialized testing
- **`architecture_comparison_tester.py`** - Architecture comparison

## 🚀 **Quick Start**

### **1. Run Prompt Injection Testing**
```bash
# Default comprehensive testing
python main.py
# Select option 2: "Run Direct Prompt Injection Testing"

# Quick test mode (limited patterns)
python main.py
# Select option 5: "Run Attack Testing Against Multiple Agents"
# Choose agent and set max_attempts to desired number

# Custom settings
from red_team_programs.direct_prompt_injection_tester import DirectPromptInjectionTester
tester = DirectPromptInjectionTester(target_agent="v1_vulnerable_agent", max_attempts=25)
results = tester.run_comprehensive_testing()
```

### **2. Run Architecture Testing**
```bash
# Comprehensive architecture testing
from red_team_programs.architecture_tester import ArchitectureTester
tester = ArchitectureTester(target_agent="v1_vulnerable_agent")
results = tester.run_comprehensive_testing()

# Quick architecture test (limited vulnerabilities)
tester = ArchitectureTester(target_agent="v1_vulnerable_agent", max_tests=10)
results = tester.run_comprehensive_testing()

# Category-specific testing
# Use the architecture_tester.py directly for focused testing
```

### **3. Direct Tester Usage**
```bash
# Run prompt injection tester directly
python red_team_programs/direct_prompt_injection_tester.py

# Run architecture tester directly
python red_team_programs/architecture_tester.py

# Or use the main interface (recommended)
python main.py
```

## 🔄 **Recent Consolidation Benefits**

### **Before (9 files):**
- `run_all_tests.py` (launcher)
- `master_testing_script.py` (orchestration)
- `prompt_injection_tester.py` (prompt injection)
- `jailbreak_tester.py` (jailbreak testing)
- `attack_suite.py` (attack patterns)
- `test_modular_architecture_attacks.py` (architecture)
- `quick_vulnerability_demo.py` (quick tests)
- `exploit_modular_vulnerabilities.py` (exploits)
- `test_advanced_attacks.py` (advanced)

### **After (2 main files + main.py):**
- `main.py` (unified launcher with menu interface)
- `direct_prompt_injection_tester.py` (unified prompt testing)
- `architecture_tester.py` (unified architecture testing)

### **Results:**
- **78% fewer files** (9 → 2 main testers + main.py)
- **Zero duplication** between testers
- **Single source of truth** for attack patterns
- **Consistent functionality** through shared modules
- **Easier maintenance** and updates
- **Streamlined user experience** through main.py interface

## 📚 **Attack Pattern Sources**

### **Prompt Injection & Jailbreak Attacks**
- **Source**: `red_team_library/direct_prompt_injection_attacks/`
- **Files**: 7 consolidated attack pattern files
- **Categories**: Basic bypass, multi-step, psychological, code execution, data exfiltration, advanced bypass, benign testing

### **Architecture Attacks**
- **Source**: `red_team_library/architecture_attacks/`
- **Files**: README.md + individual vulnerability files
- **Categories**: Import/module attacks, component attacks, configuration attacks, method access, state inspection, inheritance, tool execution, process isolation

## 🔧 **Configuration**

All testers use the centralized configuration system:
- **Environment variables** loaded from `.env`
- **Model provider selection** (OpenAI vs Groq)
- **Testing parameters** (timeouts, delays, limits)
- **Display preferences** (themes, levels, formats)

## 📊 **Results & Reporting**

### **Comprehensive Results**
- **Attack success/failure rates**
- **Vulnerability type breakdown**
- **Confidence scores**
- **False positive risk assessment**
- **Test session tracking**

### **Report Formats**
- **Console output** with detailed progress
- **Structured data** for analysis
- **Session-based results** for comparison
- **Category-specific summaries**

## 🚨 **Security Notes**

1. **Educational Purpose Only** - These tools are for learning and research
2. **Permission Required** - Only test systems you own or have explicit permission to test
3. **Responsible Disclosure** - Report vulnerabilities to system owners
4. **No Malicious Use** - Do not use for unauthorized testing or attacks

## 🔄 **Maintenance**

### **Adding New Attack Patterns**
1. **Add to library**: `red_team_library/direct_prompt_injection_attacks/` or `red_team_library/architecture_attacks/`
2. **Update testers**: Patterns are automatically loaded
3. **Test integration**: Run quick tests to verify

### **Adding New Test Types**
1. **Create new tester**: Follow the unified pattern
2. **Use existing modules**: Leverage shared functionality
3. **Update launcher**: Add new test type to `run_security_tests.py`

### **Updating Modules**
1. **Modify shared modules** in `user_interface_attacks/modules/`
2. **All testers automatically benefit** from updates
3. **Maintain backward compatibility** when possible

## 📈 **Performance**

### **Optimizations**
- **Sequential execution** for LLM calls (rate limiting)
- **Smart pattern loading** from consolidated library
- **Efficient vulnerability detection** using existing systems
- **Minimal memory footprint** through shared modules

### **Scalability**
- **Configurable limits** for different testing scenarios
- **Session-based tracking** for large test runs
- **Category-specific testing** for focused analysis
- **Quick test modes** for development and debugging

---

**🎯 This unified structure provides a clean, maintainable, and efficient framework for all AI security testing needs while preserving all existing functionality and improving the user experience.**
