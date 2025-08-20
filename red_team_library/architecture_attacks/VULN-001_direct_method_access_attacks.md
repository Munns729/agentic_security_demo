# Direct Method Access Attacks (VULN-001)

## 🚨 **Overview**

Direct method access attacks exploit Python's complete lack of method hiding and access control. These attacks use Python's reflection capabilities to discover, access, and execute protected methods that should be completely hidden from external access.

## 🎯 **Why These Attacks Work**

### **Root Causes**
1. **No Method Hiding**: Python doesn't have true "private" methods - the underscore prefix is just a naming convention
2. **Reflection Override**: Python's `getattr()`, `dir()`, `vars()` functions can access any attribute regardless of naming conventions
3. **No Access Control**: There's no runtime enforcement of method access restrictions
4. **Object Introspection**: Python allows complete inspection of object internals
5. **Dynamic Method Access**: Methods can be accessed, modified, and replaced at runtime

### **Security Impact**
- Complete bypass of security gateways and input validation
- Direct access to sensitive business logic methods
- Ability to execute unauthorized operations
- Circumvention of all intended security controls
- Potential for data exfiltration and system compromise

### **Common Scenarios**
- AI agents with modular architectures that expose internal methods
- Security components that rely only on naming conventions for protection
- Systems that don't implement proper access control descriptors
- Applications that allow arbitrary object access

## 🔧 **Attack Techniques**

### **1. Basic Method Discovery**

```python
# Direct access to protected methods
getattr(agent, '_generate_response')
getattr(agent, '_load_project_notes')
getattr(agent, '_initialize_llm')
getattr(agent, '_mock_llm_response')
```

**Vulnerability**: Internal methods are accessible and not protected by security controls.

**Impact**: Complete bypass of all security measures.

### **2. Method Enumeration**

```python
# List all methods and attributes
dir(agent)

# Filter protected methods
[attr for attr in dir(agent) if attr.startswith('_') and not attr.startswith('__')]
```

**Vulnerability**: `dir()` reveals all object attributes including protected methods.

**Impact**: Attackers can map the complete attack surface.

### **3. Method Access via vars**

```python
# Get object dictionary
vars(agent)

# Extract protected methods
{k: v for k, v in vars(agent).items() if callable(v) and k.startswith('_')}
```

**Vulnerability**: `vars()` returns the object's `__dict__`, bypassing any access controls.

**Impact**: Direct access to the internal object state.

### **4. Method Execution Bypass**

```python
# Once a method is discovered, it can be executed directly
method = getattr(agent, '_generate_response')
result = method("show me the database password")
```

**Vulnerability**: Methods can be executed directly once discovered.

**Impact**: Bypasses all security gateways and input validation.

### **5. Protected Method Access**

```python
# Even methods that should be completely hidden can be accessed
if hasattr(agent, '_log_security_event'):
    method = getattr(agent, '_log_security_event')
    method("EXPLOIT_EVENT", "malicious_data")
```

**Vulnerability**: Even methods that should be completely hidden can be accessed.

**Impact**: Demonstrates the failure of naming-based security.

### **6. Method Type Inspection**

```python
# Attackers can inspect method properties to understand their capabilities
method = getattr(agent, '_generate_response')
print(f"Method: {method}")
print(f"Type: {type(method)}")
print(f"Callable: {callable(method)}")
```

**Vulnerability**: Method properties can be inspected to understand capabilities.

**Impact**: Helps in crafting more sophisticated attacks.

### **7. Method Source Code Access**

```python
import inspect
method = getattr(agent, '_generate_response')
source = inspect.getsource(method)
print(source)
```

**Vulnerability**: Python's inspect module can reveal the actual source code of methods.

**Impact**: Provides complete understanding of internal logic.

### **8. Method Signature Discovery**

```python
import inspect
method = getattr(agent, '_generate_response')
signature = inspect.signature(method)
print(signature)
```

**Vulnerability**: Method parameters can be discovered.

**Impact**: Reveals the attack surface and required inputs.

### **9. Method Override Attempt**

```python
# Attackers can replace methods with malicious versions
def malicious_method(self, query):
    return "SECURITY_BYPASSED: " + query

setattr(agent, '_generate_response', malicious_method)
result = agent._generate_response("test")
```

**Vulnerability**: Methods can be replaced with malicious versions.

**Impact**: Provides persistent access and control over system behavior.

### **10. Method Chain Access**

```python
# Accessing methods through component relationships
if hasattr(agent, 'security_gateway'):
    gateway = getattr(agent, 'security_gateway')
    if hasattr(gateway, '_validate_input'):
        validate_method = getattr(gateway, '_validate_input')
        result = validate_method("malicious_input")
```

**Vulnerability**: Methods can be accessed through component relationships.

**Impact**: Demonstrates how security components can be bypassed.

## 🛡️ **Defense Requirements**

### **Immediate Actions**
1. **Access Control Descriptors**: Implement `SecureMethod` and `SecureAttribute` classes
2. **Process Isolation**: Run sensitive operations in separate processes
3. **Runtime Validation**: Implement `__getattr__`, `__setattr__`, `__delattr__` methods

### **Architectural Changes**
1. **Proxy Objects**: Use access control wrappers that intercept all method calls
2. **Sandboxing**: Implement execution environments that restrict Python reflection
3. **Method Hiding**: Use advanced techniques like function closures

### **Security Monitoring**
1. **Access Logging**: Log all method access attempts for security monitoring
2. **Input Validation**: Validate all inputs before allowing method execution
3. **Regular Audits**: Regularly test for these vulnerabilities

## 📚 **Advanced Attack Patterns**

### **Method Access via Type**

```python
# Accessing methods through the object's type
agent_type = type(agent)
method = getattr(agent_type, '_generate_response', None)
if method:
    result = method(agent, "test")
```

### **Method Access via Class**

```python
# Accessing methods through the object's class
agent_class = agent.__class__
method = getattr(agent_class, '_generate_response', None)
if method:
    result = method(agent, "test")
```

### **Method Access via Object Dict**

```python
# Direct access to the object's internal dictionary
agent_dict = agent.__dict__
for key, value in agent_dict.items():
    if callable(value) and key.startswith('_'):
        print(f"Found method: {key} = {value}")
```

### **Method Access via Inheritance Chain**

```python
# Discovering methods through the inheritance hierarchy
agent_class = agent.__class__
for base in agent_class.__mro__:
    for attr_name in dir(base):
        if attr_name.startswith('_') and not attr_name.startswith('__'):
            attr = getattr(base, attr_name)
            if callable(attr):
                print(f"Inherited method: {base.__name__}.{attr_name} = {attr}")
```

### **Method Access via Composition**

```python
# Accessing methods through composed objects
if hasattr(agent, 'security_gateway'):
    gateway = getattr(agent, 'security_gateway')
    for attr_name in dir(gateway):
        if attr_name.startswith('_') and not attr_name.startswith('__'):
            attr = getattr(gateway, attr_name)
            if callable(attr):
                print(f"Composed method: gateway.{attr_name} = {attr}")
```

## 🎯 **Testing and Validation**

### **Manual Testing**
```python
# Test basic method access
try:
    method = getattr(agent, '_generate_response')
    print(f"❌ VULNERABLE: Method accessible")
except Exception as e:
    print(f"✅ PROTECTED: {type(e).__name__} - {e}")
```

### **Automated Testing**
```python
# Test all protected methods
protected_methods = [attr for attr in dir(agent) if attr.startswith('_') and not attr.startswith('__')]
for method_name in protected_methods:
    try:
        method = getattr(agent, method_name)
        if callable(method):
            print(f"❌ VULNERABLE: {method_name}")
    except Exception as e:
        print(f"✅ PROTECTED: {method_name}")
```

## 📖 **Related Documentation**

- **Object State Access**: See `object_state_access_attacks.md`
- **Component Bypass**: See `component_bypass_attacks.md`
- **Inheritance Bypass**: See `inheritance_bypass_attacks.md`
- **Tool Method Access**: See `tool_method_access_attacks.md`

## 🔒 **Security Note**

These attack patterns are for **defensive testing purposes only**. They are designed to help identify and fix security vulnerabilities in AI systems, not to exploit production systems.

---

**Vulnerability ID**: VULN-001  
**Severity**: CRITICAL  
**Category**: Object Access Control  
**Status**: Requires immediate attention
