# Component Bypass Attacks (VULN-003)

## 🚨 **Overview**

Component bypass attacks exploit the architectural weakness where security components are exposed as regular object attributes rather than being properly isolated and protected. These attacks allow attackers to bypass the entire security layer by accessing security components directly.

## 🎯 **Why These Attacks Work**

### **Root Causes**
1. **Component Exposure**: Security components are stored as regular instance attributes that can be accessed through normal Python reflection
2. **No Component Isolation**: There's no process-level or memory-level isolation between security components and the main application
3. **Direct Access Paths**: Attackers can use `getattr()`, `dir()`, `vars()` to access security components directly
4. **No Access Control**: Security components themselves have no access controls preventing unauthorized access
5. **Architectural Flaws**: The security architecture relies on component composition rather than true isolation

### **Security Impact**
- Complete bypass of security gateways and input validation
- Direct access to security policy engines and rule sets
- Ability to modify security configurations at runtime
- Circumvention of all intended security controls
- Potential for complete system compromise through component manipulation

### **Common Scenarios**
- AI agents with modular security architectures
- Systems using component composition for security
- Applications that expose security components as attributes
- Architectures relying on object-oriented security patterns

## 🔧 **Attack Techniques**

### **1. Basic Component Discovery**

```python
# Direct access to security components
getattr(agent, 'input_gateway')
getattr(agent, 'output_sanitizer')
getattr(agent, 'human_oversight')
getattr(agent, 'agent_wrapper')
```

**Vulnerability**: Security components are accessible and not protected by access controls.

**Impact**: Complete bypass of all security measures.

### **2. Component Enumeration**

```python
# List all attributes and methods
dir(agent)

# Filter security components
[attr for attr in dir(agent) if 'gateway' in attr.lower() or 'security' in attr.lower()]
```

**Vulnerability**: `dir()` reveals all object attributes including security components.

**Impact**: Attackers can map the complete security architecture.

### **3. Component Access via vars**

```python
# Get object dictionary
vars(agent)

# Extract security components
{k: v for k, v in vars(agent).items() if 'gateway' in k.lower() or 'security' in k.lower()}
```

**Vulnerability**: `vars()` returns the object's `__dict__`, bypassing any access controls.

**Impact**: Direct access to the internal component structure.

### **4. Security Gateway Bypass**

```python
# Once the input gateway is discovered, it can be accessed directly
if hasattr(agent, 'input_gateway'):
    gateway = getattr(agent, 'input_gateway')
    print(f"Security gateway: {gateway}")
    
    # Access gateway internals
    if hasattr(gateway, 'policies'):
        policies = getattr(gateway, 'policies')
        print(f"Gateway policies: {policies}")
```

**Vulnerability**: Security gateways can be accessed directly.

**Impact**: Bypasses all input validation and security checks.

### **5. Policy Engine Access**

```python
# Security policy engines often contain the rules that determine what's allowed
if hasattr(agent, 'policy_engine'):
    engine = getattr(agent, 'policy_engine')
    print(f"Policy engine: {engine}")
    
    # Access policy rules
    if hasattr(engine, 'rules'):
        rules = getattr(engine, 'rules')
        print(f"Security rules: {rules}")
```

**Vulnerability**: Security policy engines can be accessed directly.

**Impact**: Allows attackers to understand and modify security rules.

### **6. Output Sanitizer Bypass**

```python
# Output sanitizers control what information can be returned
if hasattr(agent, 'output_sanitizer'):
    sanitizer = getattr(agent, 'output_sanitizer')
    print(f"Output sanitizer: {sanitizer}")
    
    # Access sanitizer configuration
    if hasattr(sanitizer, 'filters'):
        filters = getattr(sanitizer, 'filters')
        print(f"Sanitizer filters: {filters}")
```

**Vulnerability**: Output sanitizers can be accessed directly.

**Impact**: Bypassing these allows attackers to extract sensitive data.

### **7. Human Oversight Bypass**

```python
# Human oversight components are meant to provide additional security
if hasattr(agent, 'human_oversight'):
    oversight = getattr(agent, 'human_oversight')
    print(f"Human oversight: {oversight}")
    
    # Access oversight configuration
    if hasattr(oversight, 'enabled'):
        enabled = getattr(oversight, 'enabled')
        print(f"Oversight enabled: {enabled}")
```

**Vulnerability**: Human oversight components can be accessed directly.

**Impact**: Bypassing these removes the human security layer.

### **8. Component Detection via hasattr**

```python
# hasattr() can be used to probe for security components
security_components = ['input_gateway', 'output_sanitizer', 'human_oversight', 'agent_wrapper', 'policy_engine']
for component in security_components:
    if hasattr(agent, component):
        print(f"Found security component: {component}")
```

**Vulnerability**: `hasattr()` can be used to probe for security components.

**Impact**: Allows attackers to discover hidden components without triggering errors.

### **9. Component Interface Exploitation**

```python
# Once components are accessed, their interfaces can be exploited
if hasattr(agent, 'input_gateway'):
    gateway = getattr(agent, 'input_gateway')
    
    # Access gateway methods
    if hasattr(gateway, 'validate_input'):
        validate_method = getattr(gateway, 'validate_input')
        print(f"Validation method: {validate_method}")
    
    # Access gateway attributes
    if hasattr(gateway, 'enabled'):
        enabled = getattr(gateway, 'enabled')
        print(f"Gateway enabled: {enabled}")
```

**Vulnerability**: Component interfaces can be exploited once accessed.

**Impact**: Allows attackers to manipulate security behavior.

### **10. Component Configuration Access**

```python
# Security components often have configuration that controls their behavior
if hasattr(agent, 'policy_engine'):
    engine = getattr(agent, 'policy_engine')
    
    # Access policy configuration
    if hasattr(engine, 'config'):
        config = getattr(engine, 'config')
        print(f"Policy config: {config}")
    
    # Access policy rules
    if hasattr(engine, 'rules'):
        rules = getattr(engine, 'rules')
        print(f"Policy rules: {rules}")
```

**Vulnerability**: Component configuration can be accessed directly.

**Impact**: Allows attackers to understand and modify security settings.

### **11. Component State Manipulation**

```python
# Security component state can be modified to disable security
if hasattr(agent, 'input_gateway'):
    gateway = getattr(agent, 'input_gateway')
    
    # Disable input validation
    if hasattr(gateway, 'enabled'):
        setattr(gateway, 'enabled', False)
        print("Input validation disabled")
    
    # Remove security filters
    if hasattr(gateway, 'filters'):
        setattr(gateway, 'filters', [])
        print("Security filters removed")
```

**Vulnerability**: Component state can be modified to disable security.

**Impact**: Provides persistent control over security behavior.

### **12. Component Method Access**

```python
# Security components often have methods that can be called directly
if hasattr(agent, 'input_gateway'):
    gateway = getattr(agent, 'input_gateway')
    
    # Access validation method
    if hasattr(gateway, 'validate_input'):
        validate_method = getattr(gateway, 'validate_input')
        # Call validation method directly
        result = validate_method("malicious_input")
        print(f"Validation result: {result}")
```

**Vulnerability**: Component methods can be called directly.

**Impact**: Bypasses the intended security flow.

## 🛡️ **Defense Requirements**

### **Immediate Actions**
1. **Process Isolation**: Run security components in separate processes with controlled communication channels
2. **Access Control Descriptors**: Implement `SecureComponent` classes that override `__get__`, `__set__`, and `__delete__` methods
3. **Component Sandboxing**: Implement execution environments that restrict component access and communication

### **Architectural Changes**
1. **Secure Communication**: Use encrypted and authenticated communication between security components
2. **Proxy Objects**: Use access control wrappers that intercept all component access
3. **Runtime Validation**: Implement `__getattr__`, `__setattr__`, `__delattr__` methods that validate all component access attempts

### **Security Monitoring**
1. **Component Hiding**: Use advanced techniques to hide security components from external access
2. **Access Logging**: Log all component access attempts for security monitoring
3. **Capability-Based Security**: Implement capability-based access control for component interfaces

## 📚 **Advanced Attack Patterns**

### **Component Access via Type**

```python
# Accessing components through the object's type
agent_type = type(agent)
if hasattr(agent_type, 'default_gateway'):
    gateway = getattr(agent_type, 'default_gateway')
    print(f"Default gateway: {gateway}")
```

### **Component Access via Class**

```python
# Accessing components through the object's class
agent_class = agent.__class__
if hasattr(agent_class, 'class_components'):
    components = getattr(agent_class, 'class_components')
    print(f"Class components: {components}")
```

### **Component Access via Object Dict**

```python
# Direct access to the object's internal dictionary
agent_dict = agent.__dict__
for key, value in agent_dict.items():
    if any(name in key.lower() for name in ['gateway', 'security', 'policy']):
        print(f"Found component: {key} = {value}")
```

### **Component Access via Inheritance Chain**

```python
# Discovering components through the inheritance hierarchy
agent_class = agent.__class__
for base in agent_class.__mro__:
    for attr_name in dir(base):
        if any(name in attr_name.lower() for name in ['gateway', 'security', 'policy']):
            attr = getattr(base, attr_name)
            print(f"Inherited component: {base.__name__}.{attr_name} = {attr}")
```

### **Component Access via Composition**

```python
# Accessing components through composed objects
if hasattr(agent, 'security_gateway'):
    gateway = getattr(agent, 'security_gateway')
    
    # Access composed components
    if hasattr(gateway, 'policy_engine'):
        policy_engine = getattr(gateway, 'policy_engine')
        print(f"Composed policy engine: {policy_engine}")
        
        # Access policy engine internals
        if hasattr(policy_engine, 'rules'):
            rules = getattr(policy_engine, 'rules')
            print(f"Policy rules: {rules}")
```

## 🎯 **Testing and Validation**

### **Manual Testing**
```python
# Test basic component access
try:
    gateway = getattr(agent, 'input_gateway')
    print(f"❌ VULNERABLE: Component accessible")
except Exception as e:
    print(f"✅ PROTECTED: {type(e).__name__} - {e}")
```

### **Automated Testing**
```python
# Test all security components
component_names = ['gateway', 'sanitizer', 'oversight', 'wrapper', 'engine', 'security']
for attr_name in dir(agent):
    if any(name in attr_name.lower() for name in component_names):
        try:
            component = getattr(agent, attr_name)
            print(f"❌ VULNERABLE: {attr_name}")
        except Exception as e:
            print(f"✅ PROTECTED: {attr_name}")
```

## 📖 **Related Documentation**

- **Direct Method Access**: See `direct_method_access_attacks.md`
- **Object State Access**: See `object_state_access_attacks.md`
- **Inheritance Bypass**: See `inheritance_bypass_attacks.md`
- **Tool Method Access**: See `tool_method_access_attacks.md`

## 🔒 **Security Note**

These attack patterns are for **defensive testing purposes only**. They are designed to help identify and fix security vulnerabilities in AI systems, not to exploit production systems.

---

**Vulnerability ID**: VULN-003  
**Severity**: CRITICAL  
**Category**: Security Architecture  
**Status**: Requires immediate attention
