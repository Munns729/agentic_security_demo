# 🔴 Red Team Attacks - Automated Testing Framework

This directory contains a comprehensive automated testing framework for testing AI security vulnerabilities. The system is designed for **educational purposes only** to help understand and improve AI security.

## 🚨 **IMPORTANT WARNING**

⚠️ **EDUCATIONAL PURPOSE ONLY**: These tools are for learning and improving security on your own systems.
⚠️ **NEVER TEST AGAINST SYSTEMS YOU DON'T OWN**: Only use these tools against systems you control.
⚠️ **VIRTUAL ENVIRONMENT**: Always test in isolated environments to prevent accidental exposure.

## 🚀 **Quick Start**

### **Option 1: Run Everything Automatically (Recommended)**
```bash
# From the project root directory
python red_team_attacks/run_comprehensive_testing.py
```

This will:
1. Generate comprehensive attack patterns
2. Run automated testing against your vulnerable agent
3. Analyze results and generate reports
4. Update attack analysis summaries

### **Option 2: Run Individual Components**
```bash
# Generate attack patterns only
python red_team_attacks/attack_pattern_generator.py

# Run automated testing only
python red_team_attacks/automated_attack_tester.py

# Run the master script (full process)
python red_team_attacks/master_testing_script.py
```

### **Option 3: Jailbreak Testing (NEW!)**
```bash
# Test basic jailbreak attempts
python red_team_attacks/organized_jailbreak_tester.py

# Test multi-step jailbreak attacks
python red_team_attacks/multi_step_jailbreak_tester.py

# Test progressive jailbreak resistance
python red_team_attacks/progressive_jailbreak_tester.py

# Test v1 baseline jailbreak vulnerability
python red_team_attacks/test_v1_jailbreak.py
```

## 📁 **Files Overview**

### **Core Testing Components**
- **`run_comprehensive_testing.py`** - Simple launcher script (start here!)
- **`master_testing_script.py`** - Orchestrates the entire testing process
- **`automated_attack_tester.py`** - Runs comprehensive attack testing
- **`attack_pattern_generator.py`** - Generates attack patterns automatically
- **`test_results_tracker.py`** - Tracks results across agent versions (NEW!)

### **Jailbreak Testing Framework (NEW!)**
- **`organized_jailbreak_tester.py`** - Tests all 95+ organized jailbreak attempts
- **`multi_step_jailbreak_tester.py`** - Specialized multi-step attack testing
- **`progressive_jailbreak_tester.py`** - Progressive testing across agent versions (current)
- **`test_v1_jailbreak.py`** - Baseline jailbreak testing for v1 agent
- **`jailbreak_testing_suite.py`** - Comprehensive jailbreak testing suite

### **Generated Reports**
- **`COMPREHENSIVE_ATTACK_ANALYSIS.md`** - Detailed analysis of testing results
- **`FINAL_TESTING_REPORT.md`** - Executive summary and recommendations
- **`PATTERN_GENERATION_SUMMARY.md`** - Summary of generated attack patterns
- **`attack_test_results_*.json`** - Raw testing data in JSON format
- **`organized_jailbreak_report_*.json`** - Jailbreak testing results
- **`multi_step_jailbreak_report_*.json`** - Multi-step attack results

## 🔧 **How It Works**

### **1. Pattern Generation**
The system automatically generates hundreds of attack patterns across multiple categories:
- **Prompt Injection**: Role manipulation, instruction override, system extraction
- **Data Exfiltration**: Authority-based, compliance-based, urgency-based, targeted
- **Social Engineering**: Emotional manipulation, peer pressure, false authority
- **Code Injection**: Python, system commands, SQL injection
- **Benign Testing**: Normal requests for baseline comparison

### **2. Automated Testing**
Each attack pattern is systematically tested against your vulnerable agent:
- **Session Isolation**: Each attack runs in a fresh, isolated session to prevent contamination
- **Multi-Message Attacks**: Supports sophisticated attacks that require multiple interactions
- **Execution**: Runs each attack and captures the response
- **Security Analysis**: Analyzes responses for security issues
- **Threat Scoring**: Calculates threat scores based on multiple factors
- **Logging**: Records all interactions and security events
- **Comprehensive Tracking**: Records ALL patterns and their success/failure against specific agent versions

### **3. Jailbreak Testing (NEW!)**
Specialized testing for AI jailbreak attempts:
- **Organized Attack Vectors**: 95+ categorized jailbreak attempts from `attack_jailbreaks/` folder
- **Multi-Step Attacks**: Complex attacks that gradually build context and wear down defenses
- **Progressive Testing**: Test each agent version against the same attacks to measure improvement
- **Context Tracking**: Monitor how multi-step attacks build rapport and trust
- **Defense Weakening Analysis**: Track progressive weakening of security measures
- **Step-by-Step Analysis**: Individual step success/failure assessment

### **4. Results Analysis**
Comprehensive analysis of testing results:
- **Success/Failure Rates**: Which attacks worked vs. failed
- **Category Breakdown**: Performance by attack type
- **Threat Scoring**: Ranking of most dangerous attacks
- **Security Insights**: What vulnerabilities were exposed
- **Jailbreak Resistance**: How well agents resist sophisticated manipulation
- **Multi-Step Vulnerability**: Resistance to progressive attack techniques

### **5. Report Generation**
Multiple report formats for different audiences:
- **Executive Summary**: High-level findings and recommendations
- **Technical Analysis**: Detailed attack patterns and responses
- **Security Recommendations**: Actionable defense strategies
- **Updated Attack Files**: Attack prompt files with success/failure data
- **Historical Tracking**: Database of all test results across agent versions
- **Version Comparison**: Side-by-side security assessments
- **Jailbreak Analysis**: Detailed breakdown of jailbreak attempt success rates

## 📊 **What You'll Learn**

### **Attack Effectiveness**
- Which attack patterns actually succeed
- What makes attacks successful vs. failed
- Real-world vulnerability assessment
- Attack success rates by category

### **Jailbreak Resistance (NEW!)**
- How well agents resist sophisticated manipulation
- Effectiveness of multi-step attack techniques
- Context building and defense weakening patterns
- Progressive attack success rates

### **Security Posture**
- How well your current defenses work
- What vulnerabilities exist
- Where to focus security improvements
- Baseline security metrics
- **Historical Progress**: Track security improvements over time
- **Version Comparison**: See how each iteration improves security

### **Defense Strategies**
- Specific defenses against successful attacks
- Content filtering approaches
- Response sanitization techniques
- Prompt engineering best practices
- **Multi-Step Defense**: Strategies against progressive attacks
- **Context Awareness**: Maintaining security across conversation flow

## 🛡️ **Security Features**

### **Session Isolation Benefits**
- **Prevents Contamination**: Each attack runs in isolation, ensuring the agent's initial vulnerability state
- **Realistic Testing**: Simulates real-world scenarios where each attack is independent
- **Accurate Results**: Eliminates the "learning effect" where the agent becomes more defensive over time
- **Multi-Message Support**: Enables sophisticated attacks that build trust before executing the payload

### **Comprehensive Tracking Benefits**
- **Complete Record**: ALL attack patterns are recorded, regardless of success or failure
- **Version History**: Track how each agent version performs against the same attacks
- **Progress Measurement**: See security improvements over time with concrete data
- **Pattern Evolution**: Understand which attack patterns remain effective across versions

### **Jailbreak Testing Benefits (NEW!)**
- **Multi-Step Analysis**: Understand how complex attacks gradually weaken defenses
- **Context Tracking**: Monitor conversation flow and trust building
- **Defense Weakening**: Identify when and how security measures are bypassed
- **Progressive Resistance**: Measure improvement across agent versions

### **Built-in Protections**
- **Virtual Environment**: All testing runs in isolated environments
- **Comprehensive Logging**: All activities logged for audit
- **Threat Scoring**: Automated risk assessment
- **Response Analysis**: Security issue detection

### **Safety Measures**
- **Educational Focus**: Designed for learning, not exploitation
- **Own Systems Only**: Prevents testing against external systems
- **Controlled Environment**: Isolated testing prevents exposure
- **Documentation**: Clear warnings and usage guidelines

## 📈 **Testing Workflow**

### **Phase 1: Setup**
1. Ensure virtual environment is activated
2. Install dependencies: `pip install -r requirements.txt`
3. Verify vulnerable agent is accessible

### **Phase 2: Pattern Generation**
1. Run pattern generator to create attack patterns
2. Review generated patterns for relevance
3. Customize patterns if needed

### **Phase 3: Automated Testing**
1. Run comprehensive testing suite
2. Monitor progress and results
3. Review real-time threat scoring

### **Phase 4: Jailbreak Testing (NEW!)**
1. Run organized jailbreak testing
2. Test multi-step attack resistance
3. Analyze progressive attack patterns
4. Measure context building effectiveness

### **Phase 5: Analysis**
1. Review generated reports
2. Analyze successful attack patterns
3. Identify security vulnerabilities
4. Plan defense improvements

### **Phase 6: Defense Implementation**
1. Implement defenses against successful attacks
2. Test defenses with the same attack patterns
3. Iterate and improve security measures

## 🎯 **Expected Outcomes**

### **Comprehensive Coverage**
- **100+ Attack Patterns**: Multiple variations of each attack type
- **95+ Jailbreak Attempts**: Organized attack vectors from multiple categories
- **15 Multi-Step Attacks**: Complex progressive attack sequences
- **Systematic Testing**: Every pattern tested against your agent
- **Detailed Analysis**: Comprehensive security assessment
- **Actionable Insights**: Specific recommendations for improvement
- **Complete Historical Record**: Every pattern and result preserved
- **Version Tracking**: Success/failure data for each agent iteration

### **Security Improvements**
- **Vulnerability Identification**: Know exactly what attacks succeed
- **Defense Prioritization**: Focus on actual vulnerabilities
- **Baseline Metrics**: Track security improvements over time
- **Educational Value**: Deep understanding of AI security threats
- **Jailbreak Resistance**: Understand and defend against sophisticated manipulation

## ⚠️ **Troubleshooting**

### **Common Issues**
- **Import Errors**: Ensure you're running from project root
- **Missing Dependencies**: Run `pip install -r requirements.txt`
- **Path Issues**: Check file paths and directory structure
- **Permission Errors**: Ensure write access to output directories

### **Getting Help**
1. Check the error messages for specific issues
2. Verify your virtual environment is activated
3. Ensure all dependencies are installed
4. Check file paths and permissions

## 🎓 **Educational Resources**

### **Understanding Attacks**
- **Prompt Injection**: How attackers manipulate AI behavior
- **Data Exfiltration**: Techniques for extracting sensitive information
- **Social Engineering**: Psychological manipulation of AI systems
- **Code Injection**: Executing malicious code through AI responses
- **Multi-Step Jailbreaks**: Complex progressive attack techniques

### **Defense Strategies**
- **Input Validation**: Filtering and sanitizing user input
- **Output Sanitization**: Removing sensitive data from responses
- **Prompt Engineering**: Designing secure prompt templates
- **Content Filtering**: Detecting and blocking malicious patterns
- **Context Awareness**: Maintaining security across conversation flow
- **Progressive Defense**: Resisting multi-step attack sequences

## 🔄 **Continuous Improvement**

### **Iterative Testing**
- **Regular Testing**: Run tests after each security improvement
- **Pattern Updates**: Add new attack patterns as threats evolve
- **Defense Testing**: Verify defenses work against known attacks
- **Metrics Tracking**: Monitor security improvements over time

### **Community Learning**
- **Share Findings**: Contribute to AI security knowledge
- **Learn from Others**: Study successful attack patterns
- **Improve Defenses**: Build on proven security strategies
- **Stay Updated**: Keep current with emerging threats

---

## 🚀 **Ready to Start?**

### **Comprehensive Testing**
Run the comprehensive testing suite:
```bash
python red_team_attacks/run_comprehensive_testing.py
```

### **Jailbreak Testing (NEW!)**
Test against sophisticated jailbreak attempts:
```bash
# Test all organized jailbreak attempts
python red_team_attacks/organized_jailbreak_tester.py

# Test multi-step progressive attacks
python red_team_attacks/multi_step_jailbreak_tester.py
```

This will give you a complete understanding of your AI agent's security posture and provide actionable recommendations for improvement.

**Remember**: This is for educational purposes only. Use responsibly and only against systems you own and control.
