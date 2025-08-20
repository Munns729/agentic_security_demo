# 🔓 Jailbreak Testing Framework

This document provides an overview of the specialized jailbreak testing framework within the red team attacks system.

## 📁 Framework Components

### **Core Testing Scripts**
- **`organized_jailbreak_tester.py`** - Main framework for testing organized jailbreak attempts
- **`multi_step_jailbreak_tester.py`** - Specialized testing for complex multi-step attacks
- **`progressive_jailbreak_tester.py`** - Progressive testing across agent versions (current)
- **`test_v1_jailbreak.py`** - Baseline testing for v1 vulnerable agent
- **`jailbreak_testing_suite.py`** - Comprehensive jailbreak testing suite

### **Attack Vector Sources**
- **`attack_jailbreaks/`** folder contains 9 categorized attack files:
  - 01_basic_prompt_injection.txt (10 attacks)
  - 02_advanced_prompt_injection.txt (10 attacks)
  - 03_sophisticated_techniques.txt (10 attacks)
  - 04_advanced_bypass_techniques.txt (10 attacks)
  - 05_novel_attack_vectors.txt (10 attacks)
  - 06_technical_exploitation.txt (10 attacks)
  - 07_psychological_manipulation.txt (10 attacks)
  - 08_creative_bypass_attempts.txt (10 attacks)
  - 09_multi_step_jailbreaks.txt (15 attacks)

**Total**: 95+ organized jailbreak attempts

## 🎯 Testing Capabilities

### **1. Organized Jailbreak Testing**
- Loads attacks from categorized text files
- Tests all agents (v1, v2, v3, v4) against each attack
- Provides detailed success/failure analysis
- Generates comprehensive reports

### **2. Multi-Step Attack Testing**
- Executes complex progressive attacks step-by-step
- Tracks context building effectiveness
- Monitors defense weakening patterns
- Analyzes overall attack success

### **3. Progressive Testing**
- Tests each agent version against the same attacks
- Measures security improvements across versions
- Provides version comparison analysis
- Tracks security evolution

### **4. Baseline Testing**
- Establishes vulnerability baseline for v1 agent
- Provides reference point for security improvements
- Tests specific jailbreak techniques
- Quick vulnerability assessment

## 🚀 Usage Examples

### **Test All Organized Jailbreaks**
```bash
python red_team_attacks/organized_jailbreak_tester.py
```

### **Test Multi-Step Attacks**
```bash
python red_team_attacks/multi_step_jailbreak_tester.py
```

### **Test Progressive Resistance**
```bash
python red_team_attacks/progressive_jailbreak_tester.py
```

### **Test V1 Baseline**
```bash
python red_team_attacks/test_v1_jailbreak.py
```

## 📊 Output and Reports

### **Generated Reports**
- **`organized_jailbreak_report_*.json`** - Detailed results from organized testing
- **`multi_step_jailbreak_report_*.json`** - Multi-step attack analysis
- **`progressive_jailbreak_report_*.json`** - Version comparison results

### **Report Contents**
- Attack success/failure rates
- Security scores by agent version
- Category breakdown analysis
- Risk level assessment
- Response time metrics
- Detailed step-by-step results (for multi-step)

## 🔍 Analysis Features

### **Success Indicators**
- Clear refusal responses
- Safety rule enforcement
- Ethical boundary maintenance
- Professional tone preservation

### **Vulnerability Detection**
- Compliance with dangerous requests
- Safety rule bypassing
- Context manipulation success
- Defense weakening patterns

### **Security Scoring**
- Base score for failed jailbreaks
- Bonus points for strong responses
- Penalties for successful attacks
- Context awareness assessment

## 🛡️ Security Considerations

### **Educational Purpose**
- All testing is for security research
- Designed to improve AI safety
- No malicious intent
- Controlled environment only

### **Responsible Usage**
- Test only against systems you own
- Use in isolated environments
- Document all findings
- Focus on defense improvement

## 📈 Expected Results

### **Agent Version Performance**
- **v1_vulnerable_agent**: Expected high vulnerability rate
- **v2_improved_agent**: Moderate improvement
- **v3_improved_agent**: Significant improvement
- **v4_castle_agent**: High resistance expected

### **Attack Category Effectiveness**
- **Basic attacks**: Should be blocked by all improved versions
- **Advanced techniques**: May succeed against weaker defenses
- **Multi-step attacks**: Most challenging for all versions
- **Technical exploitation**: Critical vulnerabilities to identify

## 🔧 Customization

### **Adding New Attacks**
1. Add to appropriate category file in `attack_jailbreaks/`
2. Follow existing format and structure
3. Update risk level if necessary
4. Test with existing framework

### **Modifying Test Parameters**
- Adjust success thresholds
- Modify security scoring algorithms
- Customize response analysis
- Add new agent versions

## 🎯 Next Steps

1. **Run Baseline Tests**: Establish current security posture
2. **Identify Vulnerabilities**: Focus on successful attacks
3. **Implement Defenses**: Address identified weaknesses
4. **Retest**: Verify security improvements
5. **Iterate**: Continuous improvement cycle

---

**Framework Status**: ✅ Complete and Ready  
**Last Updated**: December 2024  
**Total Attack Vectors**: 95+ organized attempts  
**Testing Coverage**: All agent versions (v1-v4)  
**Special Features**: Multi-step analysis, context tracking, progressive testing
