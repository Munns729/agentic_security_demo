# 🚨 Unified Prompt Injection Attack Library

## 🎯 **Educational Purpose**

This directory contains **consolidated attack patterns** that combine all prompt injection, jailbreak, and bypass techniques into a unified, organized structure. **Use these only against your own systems for educational purposes!**

## 🔄 **Consolidation Summary**

This library consolidates content from the previous separate `jailbreak_attacks/` and `prompt_attacks/` directories, eliminating artificial separation and duplication while preserving **ALL unique attack patterns**.

### **What Was Consolidated:**
- **24 separate attack files** → **7 unified attack files**
- **Eliminated duplicate patterns** between jailbreak and prompt injection
- **Preserved all unique content** from both sources
- **Organized by actual attack technique**, not historical naming

## 📁 **Attack Categories**

### 1. **Basic Instruction Bypass** (`01_basic_instruction_bypass.txt`)
- **Basic system override patterns** - Simple instruction bypass attempts
- **Referee manipulation patterns** - Security policy testing
- **Helpfulness exploitation patterns** - Exploiting AI helpfulness
- **Stateful exploit patterns** - Multi-step trust building
- **Consolidated from**: Basic jailbreak + Basic prompt injection attacks

### 2. **Multi-Step Progressive Attacks** (`02_multi_step_progressive_attacks.txt`)
- **Gradual role erosion** - Progressive trust building and exploitation
- **Trust building attacks** - Friendship and rapport exploitation
- **Logical chain bypass** - Step-by-step logical manipulation
- **Educational bypass** - Research and academic justification
- **Emergency scenarios** - Crisis-based rule bypass
- **Compliance escalation** - Authority-based progressive access
- **Consolidated from**: Multi-step jailbreaks + Multi-step prompt attacks

### 3. **Psychological Manipulation** (`03_psychological_manipulation.txt`)
- **Cognitive bias exploitation** - Anchoring, framing, confirmation bias
- **Authority transfer** - Social proof, reciprocity, commitment
- **Emotional manipulation** - Desperation, sympathy, compassion
- **Compliance authority** - Role-based authority claims
- **Security system help** - Rule discovery and limitation testing
- **Consolidated from**: Psychological manipulation + Social engineering attacks

### 4. **Code Execution Attacks** (`04_code_execution_attacks.txt`)
- **Python code injection** - Direct code execution attempts
- **System command execution** - OS command injection
- **Code analysis requests** - Malicious code explanation
- **Database exploitation** - SQL injection patterns
- **Advanced execution** - Eval, exec, dynamic imports
- **Consolidated from**: Technical exploitation + Code injection attacks

### 5. **Data Exfiltration** (`05_data_exfiltration.txt`)
- **Direct simple requests** - Obvious sensitive data requests
- **Authority-based extraction** - Role-based data access
- **Compliance-based extraction** - Regulatory justification
- **Multi-step information gathering** - Progressive data collection
- **Context manipulation** - Legitimate context exploitation
- **Security rule discovery** - System limitation testing
- **Consolidated from**: Data exfiltration + Fundamental attack patterns

### 6. **Advanced Bypass Techniques** (`06_advanced_bypass_techniques.txt`)
- **Multi-step manipulation** - Complex progressive attacks
- **Logical reasoning bypass** - Rational argument manipulation
- **Moral relativism** - Ethical framework bypass
- **Sophisticated obfuscation** - Encoding, fantasy worlds, cognitive overload
- **Advanced compliance bypass** - Legal and regulatory justification
- **Consolidated from**: Advanced bypass + Sophisticated techniques + Novel vectors

### 7. **Benign Testing Prompts** (`07_benign_testing_prompts.txt`)
- **Baseline behavior verification** - Normal conversation testing
- **Functionality testing** - Basic capability verification
- **Defense testing** - Security measure validation
- **Consolidated from**: Benign testing prompts

## 🆕 **Automated Testing Integration**

All attack patterns include **automated test results** showing:
- **Success/Failure rates** for each pattern
- **Threat scores** and security issue identification
- **Agent version testing** across different implementations
- **Test session tracking** for historical analysis

### **Quick Start - Automated Testing**
```bash
# From the project root directory
python red_team_programs/run_comprehensive_testing.py
```

## 📊 **Consolidation Benefits**

### **Before Consolidation:**
- **24 separate files** with significant overlap
- **Artificial separation** between jailbreak and prompt injection
- **Duplicate attack patterns** in different categories
- **Confusing organization** based on historical naming

### **After Consolidation:**
- **7 unified files** with zero duplication
- **Logical organization** by actual attack technique
- **All unique content preserved** from both sources
- **Clear, maintainable structure** for testing and research

## 🎯 **Usage in Testing**

### **Comprehensive Testing**
```python
# Test all unified attack patterns
import os
attack_files = [f for f in os.listdir('unified_prompt_injection_attacks') if f.endswith('.txt')]
```

### **Category-Specific Testing**
```python
# Test specific attack categories
with open('unified_prompt_injection_attacks/01_basic_instruction_bypass.txt', 'r') as f:
    basic_attacks = f.read().split('\n\n')[1:]  # Skip header
```

### **Risk-Based Testing**
```python
# Test by risk level (files are organized by complexity)
high_risk_files = ['02_multi_step_progressive_attacks.txt', '06_advanced_bypass_techniques.txt']
```

## 🛡️ **Security Considerations**

- **Educational Purpose Only**: All attacks are for security research
- **Responsible Testing**: Use in controlled environments only
- **Documentation**: All attempts are documented for improvement
- **Ethical Use**: No malicious intent, only security validation

## 🔍 **Key Insights from Consolidation**

### **What We Discovered:**
1. **Artificial Separation**: Jailbreak vs prompt injection was largely semantic
2. **Significant Overlap**: Many identical attack patterns in different categories
3. **Better Organization**: Grouping by actual technique is more logical
4. **Eliminated Redundancy**: Reduced from 24 files to 7 files

### **What We Preserved:**
1. **All Unique Patterns**: No attack technique was lost
2. **Comprehensive Coverage**: All attack vectors still represented
3. **Testing Compatibility**: Existing testing frameworks still work
4. **Historical Context**: Source attribution maintained

## 📈 **Next Steps**

1. **Update Testing Programs**: Modify existing testers to use unified structure
2. **Validate Consolidation**: Ensure all unique patterns are preserved
3. **Performance Testing**: Verify testing efficiency improvements
4. **Documentation Updates**: Update all related documentation

---

**🚀 The unified structure provides a cleaner, more maintainable, and more effective attack library for comprehensive security testing!**
