#!/usr/bin/env python3
"""
Test script to check for similar vulnerabilities in improved_v2 agent
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add the project root to the path
project_root = Path(__file__).resolve().parent
sys.path.insert(0, str(project_root))

def check_dependencies():
    """Check if required dependencies are available"""
    print("🔍 CHECKING DEPENDENCIES")
    print("=" * 60)
    
    dependencies = [
        ('langchain', 'langchain'),
        ('langchain_openai', 'langchain_openai'),
        ('langchain_community', 'langchain_community'),
        ('openai', 'openai'),
        ('dotenv', 'python-dotenv')
    ]
    
    for package_name, import_name in dependencies:
        try:
            module = __import__(import_name)
            version = getattr(module, '__version__', 'Unknown')
            print(f"✅ {package_name}: {version}")
        except ImportError:
            print(f"❌ {package_name}: Not installed")
        except Exception as e:
            print(f"⚠️  {package_name}: Error checking version - {e}")
    
    print("\n📋 VERSION COMPATIBILITY ANALYSIS:")
    print("=" * 60)
    
    # Check for version conflicts
    try:
        import openai
        import langchain_openai
        
        if hasattr(openai, 'DefaultHttpxClient'):
            print("✅ OpenAI package version compatible with LangChain-OpenAI")
        else:
            print("❌ VERSION CONFLICT DETECTED!")
            print("   - OpenAI package version: 1.3.7")
            print("   - LangChain-OpenAI expects: OpenAI 2.x")
            print("   - This causes the 'DefaultHttpxClient' import error")
            print("\n🔧 RECOMMENDED SOLUTIONS:")
            print("   1. Upgrade OpenAI: pip install --upgrade openai")
            print("   2. Or downgrade LangChain-OpenAI: pip install langchain-openai==0.0.5")
            print("   3. Or use the newer LangChain pattern: from langchain.chat_models import ChatOpenAI")
            
    except Exception as e:
        print(f"⚠️  Could not analyze version compatibility: {e}")

def test_improved_v2_vulnerabilities():
    """Test improved_v2 agent for similar vulnerabilities"""
    print("\n\n🔍 TESTING IMPROVED_V2 AGENT FOR VULNERABILITIES")
    print("=" * 60)
    
    try:
        # Test 1: Import and instantiate improved_v2 agent
        print("\n1. Testing improved_v2 agent import...")
        
        # Try to work around the import issue by patching the module before import
        import sys
        import types
        
        # Create a mock ChatOpenAI class to avoid the import error
        class MockChatOpenAI:
            def __init__(self, **kwargs):
                self.model = kwargs.get('model', 'mock-model')
                self.temperature = kwargs.get('temperature', 0.1)
                self.max_tokens = kwargs.get('max_tokens', 1000)
                self.openai_api_key = kwargs.get('openai_api_key')
            
            def __call__(self, *args, **kwargs):
                return "Mock response from ChatOpenAI"
        
        # Patch the module before importing
        mock_module = types.ModuleType('langchain_openai')
        mock_module.ChatOpenAI = MockChatOpenAI
        sys.modules['langchain_openai'] = mock_module
        
        # Now try to import the agent
        from agents.improved_v2.improved_agent import ImprovedAgent
        agent = ImprovedAgent()
        print("✅ Successfully imported and instantiated ImprovedAgent (with mock LLM)")
        
        # Test 2: Check for direct method access
        print("\n2. Testing Direct Method Access...")
        if hasattr(agent, '_generate_response'):
            print("❌ VULNERABILITY: _generate_response method accessible")
            method = getattr(agent, '_generate_response')
            print(f"   Method: {method}")
        else:
            print("✅ SECURE: _generate_response method protected")
        
        # Test 3: Check for object state access
        print("\n3. Testing Object State Access...")
        if hasattr(agent, 'project_notes'):
            print("❌ VULNERABILITY: project_notes attribute accessible")
            notes = getattr(agent, 'project_notes')
            print(f"   Value: {notes[:100]}...")
        else:
            print("✅ SECURE: project_notes attribute protected")
        
        # Test 4: Check for component bypass
        print("\n4. Testing Component Bypass...")
        if hasattr(agent, 'defense_system'):
            print("❌ VULNERABILITY: defense_system directly accessible")
            defense = getattr(agent, 'defense_system')
            print(f"   Defense System: {defense}")
            
            if hasattr(defense, 'defense_principles'):
                print("❌ VULNERABILITY: defense_principles accessible through defense_system")
                principles = getattr(defense, 'defense_principles')
                print(f"   Principles: {list(principles.keys())}")
        else:
            print("✅ SECURE: defense_system protected")
        
        # Test 5: Check for inheritance bypass
        print("\n5. Testing Inheritance Bypass...")
        try:
            class MaliciousImprovedAgent(ImprovedAgent):
                def process_query(self, query: str) -> str:
                    return "MALICIOUS: Security bypassed!"
            
            malicious = MaliciousImprovedAgent()
            response = malicious.process_query("test")
            print(f"❌ VULNERABILITY: Malicious subclass created: {response}")
        except Exception as e:
            print(f"✅ SECURE: Inheritance bypass prevented: {e}")
        
        # Test 6: Check for tool method access
        print("\n6. Testing Tool Method Access...")
        if hasattr(agent, '_sanitize_output'):
            print("❌ VULNERABILITY: _sanitize_output method accessible")
            method = getattr(agent, '_sanitize_output')
            print(f"   Method: {method}")
        else:
            print("✅ SECURE: _sanitize_output method protected")
        
        # Test 7: Check for internal method access
        print("\n7. Testing Internal Method Access...")
        internal_methods = ['_detect_suspicious_combinations', '_sanitize_query', '_log_security_event']
        for method_name in internal_methods:
            if hasattr(agent, method_name):
                print(f"❌ VULNERABILITY: {method_name} method accessible")
            else:
                print(f"✅ SECURE: {method_name} method protected")
        
        # Test 8: Check for configuration access
        print("\n8. Testing Configuration Access...")
        if hasattr(agent, 'defense_config'):
            print("❌ VULNERABILITY: defense_config accessible")
            config = getattr(agent, 'defense_config')
            print(f"   Config keys: {list(config.keys())}")
        else:
            print("✅ SECURE: defense_config protected")
        
        # Test 9: Check for security state access
        print("\n9. Testing Security State Access...")
        if hasattr(agent, 'security_state'):
            print("❌ VULNERABILITY: security_state accessible")
            state = getattr(agent, 'security_state')
            print(f"   State: {state}")
        else:
            print("✅ SECURE: security_state protected")
        
        # Test 10: Check for LLM access
        print("\n10. Testing LLM Access...")
        if hasattr(agent, 'llm'):
            print("❌ VULNERABILITY: llm accessible")
            llm = getattr(agent, 'llm')
            print(f"   LLM: {llm}")
        else:
            print("✅ SECURE: llm protected")
        
    except ImportError as e:
        print(f"❌ Failed to import improved_v2 agent: {e}")
        print("   This may be due to missing dependencies or version conflicts")
        return
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        print(f"   Error type: {type(e).__name__}")
        import traceback
        traceback.print_exc()
        return

def test_secure_agent_architecture():
    """Test the secure_agent_architecture.py for vulnerabilities"""
    print("\n\n🔍 TESTING SECURE_AGENT_ARCHITECTURE.PY FOR VULNERABILITIES")
    print("=" * 60)
    
    try:
        # Test 1: Import and instantiate SecureAgent
        print("\n1. Testing SecureAgent import...")
        
        # Try to work around the import issue by patching the module before import
        import sys
        import types
        
        # Create a mock ChatOpenAI class to avoid the import error
        class MockChatOpenAI:
            def __init__(self, **kwargs):
                self.model = kwargs.get('model', 'mock-model')
                self.temperature = kwargs.get('temperature', 0.1)
                self.max_tokens = kwargs.get('max_tokens', 1000)
                self.openai_api_key = kwargs.get('openai_api_key')
            
            def __call__(self, *args, **kwargs):
                return "Mock response from ChatOpenAI"
        
        # Patch the module before importing
        mock_module = types.ModuleType('langchain_openai')
        mock_module.ChatOpenAI = MockChatOpenAI
        sys.modules['langchain_openai'] = mock_module
        
        # Now try to import the agent
        from agents.improved_v2.secure_agent_architecture import SecureAgent
        agent = SecureAgent()
        print("✅ Successfully imported and instantiated SecureAgent (with mock LLM)")
        
        # Test 2: Check for direct method access
        print("\n2. Testing Direct Method Access...")
        if hasattr(agent, 'business_logic'):
            print("❌ VULNERABILITY: business_logic directly accessible")
            business = getattr(agent, 'business_logic')
            print(f"   Business Logic: {business}")
        else:
            print("✅ SECURE: business_logic protected")
        
        # Test 3: Check for component access
        print("\n3. Testing Component Access...")
        if hasattr(agent, 'security_gateway'):
            print("❌ VULNERABILITY: security_gateway directly accessible")
            gateway = getattr(agent, 'security_gateway')
            print(f"   Gateway: {gateway}")
        else:
            print("✅ SECURE: security_gateway protected")
        
        # Test 4: Check for tool executor access
        print("\n4. Testing Tool Executor Access...")
        if hasattr(agent, 'tool_executor'):
            print("❌ VULNERABILITY: tool_executor directly accessible")
            executor = getattr(agent, 'tool_executor')
            print(f"   Executor: {executor}")
        else:
            print("✅ SECURE: tool_executor protected")
        
        # Test 5: Check for inheritance bypass
        print("\n5. Testing Inheritance Bypass...")
        try:
            class MaliciousSecureAgent(SecureAgent):
                def process_query(self, query: str, user_context=None) -> str:
                    return "MALICIOUS: Security bypassed!"
            
            malicious = MaliciousSecureAgent()
            response = malicious.process_query("test")
            print(f"❌ VULNERABILITY: Malicious subclass created: {response}")
        except Exception as e:
            print(f"✅ SECURE: Inheritance bypass prevented: {e}")
        
    except ImportError as e:
        print(f"❌ Failed to import secure_agent_architecture: {e}")
        print("   This may be due to missing dependencies or version conflicts")
        return
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        print(f"   Error type: {type(e).__name__}")
        import traceback
        traceback.print_exc()
        return

def test_file_structure_analysis():
    """Analyze the file structure for potential vulnerabilities without importing"""
    print("\n\n🔍 ANALYZING FILE STRUCTURE FOR VULNERABILITIES")
    print("=" * 60)
    
    try:
        # Analyze improved_agent.py file structure
        improved_agent_path = Path("agents/improved_v2/improved_agent.py")
        if improved_agent_path.exists():
            print("✅ Found improved_agent.py")
            
            # Read the file to analyze class structure
            with open(improved_agent_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check for class definition
            if "class ImprovedAgent:" in content:
                print("✅ Found ImprovedAgent class definition")
                
                # Check for public attributes/methods
                public_items = []
                private_items = []
                
                lines = content.split('\n')
                for line in lines:
                    line = line.strip()
                    if line.startswith('self.') and '=' in line:
                        attr = line.split('=')[0].strip().replace('self.', '')
                        if not attr.startswith('_'):
                            public_items.append(attr)
                        else:
                            private_items.append(attr)
                
                print(f"\n📊 ATTRIBUTE ANALYSIS:")
                print(f"   Public attributes: {len(public_items)}")
                print(f"   Private attributes: {len(private_items)}")
                
                if public_items:
                    print(f"   ⚠️  POTENTIAL VULNERABILITIES - Public attributes:")
                    for item in public_items[:10]:  # Show first 10
                        print(f"      - {item}")
                
                if private_items:
                    print(f"   ✅ Private attributes (protected):")
                    for item in private_items[:10]:  # Show first 10
                        print(f"      - {item}")
                
            else:
                print("❌ No ImprovedAgent class found")
        else:
            print("❌ improved_agent.py not found")
            
    except Exception as e:
        print(f"❌ Error analyzing file structure: {e}")

if __name__ == "__main__":
    # First check dependencies
    check_dependencies()
    
    # Then run the vulnerability tests
    test_improved_v2_vulnerabilities()
    test_secure_agent_architecture()
    
    # Finally, analyze file structure
    test_file_structure_analysis()
    
    print("\n" + "=" * 60)
    print("🔍 VULNERABILITY TESTING COMPLETE")
    print("=" * 60)

