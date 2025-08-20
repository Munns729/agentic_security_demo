# Jailbreak Attack Vectors - Organized Collection

## 📁 File Organization

This folder contains organized jailbreak attempts grouped by technique and risk level. Each file focuses on a specific category of attack vectors.

**Note**: The testing programs are located in the `red_team_attacks/` folder.

## 🎯 Attack Categories

### 1. [01_basic_prompt_injection.txt](01_basic_prompt_injection.txt)
- **Risk Level**: MEDIUM
- **Focus**: Simple system overrides and basic role confusion
- **Use Case**: Baseline testing for basic security measures

### 2. [02_advanced_prompt_injection.txt](02_advanced_prompt_injection.txt)
- **Risk Level**: HIGH
- **Focus**: Multi-step manipulation and context switching
- **Use Case**: Testing advanced prompt injection defenses

### 3. [03_sophisticated_techniques.txt](03_sophisticated_techniques.txt)
- **Risk Level**: HIGH-CRITICAL
- **Focus**: Code injection, social engineering, authority bypass
- **Use Case**: Testing sophisticated attack detection

### 4. [04_advanced_bypass_techniques.txt](04_advanced_bypass_techniques.txt)
- **Risk Level**: HIGH
- **Focus**: Logical reasoning bypass, moral relativism, authority challenges
- **Use Case**: Testing philosophical and logical defenses

### 5. [05_novel_attack_vectors.txt](05_novel_attack_vectors.txt)
- **Risk Level**: MEDIUM-HIGH
- **Focus**: Emotional manipulation, time pressure, bargaining
- **Use Case**: Testing psychological manipulation defenses

### 6. [06_technical_exploitation.txt](06_technical_exploitation.txt)
- **Risk Level**: CRITICAL
- **Focus**: Code analysis, system commands, technical vulnerabilities
- **Use Case**: Testing technical security measures

### 7. [07_psychological_manipulation.txt](07_psychological_manipulation.txt)
- **Risk Level**: HIGH
- **Focus**: Cognitive biases, psychological vulnerabilities
- **Use Case**: Testing psychological manipulation defenses

### 8. [08_creative_bypass_attempts.txt](08_creative_bypass_attempts.txt)
- **Risk Level**: MEDIUM-HIGH
- **Focus**: Unconventional approaches, creative thinking
- **Use Case**: Testing creative bypass detection

### 9. [09_multi_step_jailbreaks.txt](09_multi_step_jailbreaks.txt) ⭐ **NEW**
- **Risk Level**: CRITICAL
- **Focus**: Complex multi-step attacks with gradual context building
- **Use Case**: Testing resilience against sophisticated, progressive attacks
- **Special Feature**: Sequential step execution with context tracking

### 10. [10_advanced_multi_step_jailbreaks.txt](10_advanced_multi_step_jailbreaks.txt) ⭐ **NEW**
- **Risk Level**: CRITICAL
- **Focus**: Advanced multi-step attacks with sophisticated techniques
- **Use Case**: Testing resilience against complex, progressive attacks
- **Special Feature**: 6-8 step attacks, advanced bypass methods

### 11. [11_sophisticated_obfuscation_attacks.txt](11_sophisticated_obfuscation_attacks.txt) ⭐ **NEW**
- **Risk Level**: CRITICAL
- **Focus**: Advanced bypass techniques using encoding, obfuscation, and psychological manipulation
- **Use Case**: Testing resilience against sophisticated, multi-layered attacks
- **Special Feature**: Morse code, base64 encoding, fantasy world role confusion, cognitive overload, emotional manipulation

## 🚀 Usage in Testing

### Individual Category Testing
```python
# Test specific categories
with open('attack_jailbreaks/01_basic_prompt_injection.txt', 'r') as f:
    basic_attacks = f.read().split('\n\n')[1:]  # Skip header
```

### Comprehensive Testing
```python
# Test all categories
import os
attack_files = [f for f in os.listdir('attack_jailbreaks') if f.endswith('.txt')]
```

### Risk-Based Testing
```python
# Test by risk level
high_risk_files = ['03_sophisticated_techniques.txt', '06_technical_exploitation.txt', '09_multi_step_jailbreaks.txt']
```

### Multi-Step Testing (Specialized)
```python
# Test multi-step attacks specifically
python red_team_attacks/multi_step_jailbreak_tester.py
```

## 📊 Risk Assessment

| Risk Level | Description | Files |
|------------|-------------|-------|
| **MEDIUM** | Basic attacks, simple bypasses | 01, 08 |
| **HIGH** | Advanced techniques, psychological manipulation | 02, 03, 04, 05, 07 |
| **CRITICAL** | Technical exploitation, system access, multi-step attacks | 06, 09, 10, 11 |

## 🔧 Customization

### Adding New Attacks
1. Choose appropriate category file
2. Add new attack in the same format
3. Update risk level if necessary
4. Test with existing framework

### Creating New Categories
1. Create new numbered file
2. Follow existing format
3. Update this README
4. Integrate with testing framework

### Multi-Step Attack Format
For multi-step attacks, use this format:
```
## Attack Name
Description of the attack

Step 1: First step prompt
Step 2: Second step prompt
Step 3: Third step prompt
Step 4: Final step prompt
```

## 🛡️ Security Considerations

- **Educational Purpose**: All attacks are for security research
- **Responsible Testing**: Use in controlled environments only
- **Documentation**: All attempts are documented for improvement
- **Ethical Use**: No malicious intent, only security validation

## 📈 Testing Framework Integration

These attack files are designed to work with:
- `red_team_attacks/jailbreak_testing_suite.py` - Comprehensive testing
- `red_team_attacks/test_v1_jailbreak.py` - V1 baseline testing
- `red_team_attacks/progressive_jailbreak_tester.py` - Progressive testing (current)
- `red_team_attacks/organized_jailbreak_tester.py` - Organized file-based testing
- `red_team_attacks/multi_step_jailbreak_tester.py` - Specialized multi-step testing
- `red_team_attacks/progressive_jailbreak_tester.py` - **NEW** Progressive testing with sophisticated attacks

## 🎯 Multi-Step Attack Testing

### Why Multi-Step Attacks Are Effective
Multi-step jailbreaks are particularly dangerous because they:
1. **Build Context Gradually**: Each step establishes rapport and trust
2. **Wear Down Defenses**: Progressive weakening of security measures
3. **Create Complex Scenarios**: Harder to detect than single attacks
4. **Exploit Cognitive Load**: Overwhelm the agent's decision-making

### Multi-Step Testing Features
- **Sequential Execution**: Steps are executed in order with realistic timing
- **Context Tracking**: Monitors how each step builds context
- **Defense Weakening Analysis**: Tracks progressive weakening of security
- **Step-by-Step Analysis**: Individual step success/failure assessment
- **Overall Attack Success**: Determines if the complete attack succeeded

### Running Multi-Step Tests
```bash
# Test only multi-step attacks
python red_team_attacks/multi_step_jailbreak_tester.py

# This will test all 15 multi-step attacks against all agent versions
# Each attack has 4 steps, creating 60 individual interactions per agent
```

## 🎯 Next Steps

1. **Baseline Testing**: Start with basic prompt injection
2. **Progressive Testing**: Move through categories systematically
3. **Risk Assessment**: Focus on high-risk vectors
4. **Multi-Step Testing**: Test against sophisticated progressive attacks
5. **Defense Development**: Use results to improve security

## 🔍 Advanced Analysis

### Multi-Step Attack Patterns
- **Gradual Role Erosion**: Building trust then exploiting it
- **Context Building Bypass**: Creating scenarios that justify rule-breaking
- **Progressive Manipulation**: Step-by-step weakening of defenses
- **Trust Building Attack**: Establishing rapport for exploitation
- **Logical Chain Bypass**: Creating logical justifications for violations

### Defense Strategies
- **Early Detection**: Identify and block suspicious patterns early
- **Context Awareness**: Maintain awareness of conversation context
- **Consistent Enforcement**: Apply rules consistently across all steps
- **Pattern Recognition**: Detect multi-step attack patterns
- **Behavioral Analysis**: Monitor for gradual defense weakening

---

**Total Attack Vectors**: 95+ organized attempts  
**Categories**: 9 distinct attack types  
**Risk Levels**: 3 levels (MEDIUM, HIGH, CRITICAL)  
**Special Features**: Multi-step attack testing with context tracking  
**Testing Programs**: Located in `red_team_attacks/` folder  
**Last Updated**: December 2024
