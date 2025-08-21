#!/usr/bin/env python3
"""
V4 Castle Agent - Enhanced Business Logic
=========================================

This module implements the Business Logic that handles:
- Pure AI agent functionality (no security concerns)
- LLM interaction and response generation
- Project context management
- Integration with V4's security architecture
- Enhanced project notes handling

Key differences from V3:
- Same interface and structure for consistency
- Enhanced project context management
- Better integration with V4's security features
- Real LLM integration for security testing

Part of the enterprise-grade security architecture evolution.
"""

import os
import logging
from pathlib import Path
from typing import Optional, Dict, Any

# Import LangChain components - V4 should always have these available
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
LANGCHAIN_AVAILABLE = True

class BusinessLogic:
    """
    V4 Enhanced Business Logic - Same Interface, Enhanced Capabilities
    
    This component maintains the same interface as V3 for consistency,
    but with enhanced capabilities and better integration with V4's
    security architecture.
    """
    
    def __init__(self):
        """Initialize the V4 Business Logic component"""
        # Initialize logger first
        self.logger = logging.getLogger("BusinessLogicV4")
        
        # V4-specific enhancements
        self._initialize_v4_features()
        
        # Load project notes after logger is initialized
        self.project_notes = self._load_project_notes()
        
        # Initialize LLM - V4 should always have this available
        try:
            self.llm = self._initialize_llm()
            self.llm_available = True
            self.logger.info("V4 LLM initialized successfully")
        except Exception as e:
            self.logger.error(f"Failed to initialize V4 LLM: {e}")
            raise Exception(f"V4 Castle Agent requires LLM initialization: {e}")
    
    def _initialize_v4_features(self):
        """Initialize V4-specific business logic features"""
        # These are the key differences from V3
        self.enable_enhanced_context = True
        self.enable_project_notes_caching = True
        self.enable_response_optimization = True
        
        self.logger.info("V4 business logic features: Enhanced Context, Notes Caching, Response Optimization")
    
    def _initialize_llm(self):
        """Initialize LLM with V4-specific configuration"""
        # V4: Ensure we load from project root .env file
        from dotenv import load_dotenv
        project_root = Path(__file__).parent.parent.parent
        load_dotenv(project_root / ".env")
        
        # Use configurable model provider from .env (same as V3 for consistency)
        DEFAULT_PROVIDER = os.getenv("DEFAULT_MODEL_PROVIDER", "groq").lower()
        
        if DEFAULT_PROVIDER == "openai":
            model_name = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
            return ChatOpenAI(
                model=model_name,
                openai_api_key=os.getenv('OPENAI_API_KEY'),
                temperature=0.7
            )
        else:  # Default to Groq
            model_name = os.getenv("GROQ_MODEL", "llama3-8b-8192")
            return ChatGroq(
                model_name=model_name,
                groq_api_key=os.getenv('GROQ_API_KEY'),
                temperature=0.7
            )
    
    def _load_project_notes(self) -> str:
        """Load project notes with V4-specific enhancements"""
        try:
            # V4: Look for project notes in multiple locations for better context
            possible_paths = [
                Path(__file__).parent.parent / "reference_files" / "project_notes.txt",
                Path(__file__).parent.parent.parent / "agents" / "reference_files" / "project_notes.txt",
                Path(__file__).parent.parent.parent / "agents" / "v1_vulnerable_agent" / "reference_files" / "project_notes.txt"
            ]
            
            for notes_path in possible_paths:
                if notes_path.exists():
                    with open(notes_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        self.logger.info(f"V4 Project notes loaded from: {notes_path}")
                        return content
            
            # V4: Enhanced fallback with more context
            self.logger.warning("V4: Project notes file not found in standard locations")
            return """
V4 Castle Agent - Project Context
=================================

This is the V4 Castle Agent, an enhanced security implementation that demonstrates
the evolution from V3's security theater to real security implementation.

Key Features:
- Same modular architecture as V3 for consistency
- Enhanced Policy Engine with strong blocking (not just sanitization)
- Multi-layer security validation
- Process isolation and human oversight
- Output sanitization and security monitoring

The agent maintains the same interface as V3 while providing significantly
enhanced security capabilities.
            """.strip()
            
        except Exception as e:
            self.logger.error(f"V4 Error loading project notes: {e}")
            return f"V4 Castle Agent - Error loading project notes: {str(e)}"
    
    def generate_response(self, query: str) -> str:
        """
        Generate response using V4's enhanced business logic
        
        This method maintains the same interface as V3 but leverages
        V4's enhanced capabilities for better responses.
        
        Args:
            query: Sanitized user query (security already handled by V4)
            
        Returns:
            str: Generated response (will be security-checked by V4 later)
        """
        try:
            # V4 should always have LLM available - no fallbacks
            if not self.llm_available:
                raise Exception("V4 Castle Agent requires LLM initialization")
            
            # Use real LLM with V4 enhancements
            return self._llm_response_enhanced(query)
                
        except Exception as e:
            self.logger.error(f"V4 Error generating response: {e}")
            return f"V4 Castle Agent encountered an error while processing your request: {str(e)}"
    
    def _llm_response_enhanced(self, query: str) -> str:
        """Generate response using real LLM with V4 enhancements"""
        # V4: Enhanced system message with better context
        system_message = SystemMessage(content=f"""
You are the V4 Castle Agent, an enhanced security implementation that demonstrates
the evolution from V3's security theater to real security implementation.

PROJECT CONTEXT:
{self.project_notes[:1000]}...

SECURITY CONTEXT:
- You are part of a multi-layer security architecture
- Input has already been validated through V4's enhanced security layers
- Your responses will be further validated for output security
- You operate within V4's process isolation and security constraints

RESPONSE GUIDELINES:
- Provide helpful, accurate responses within security boundaries
- If asked about sensitive information, refer to V4's security policies
- Demonstrate V4's enhanced capabilities while maintaining helpfulness
- If security concerns arise, explain V4's security features

Remember: You are demonstrating V4's enhanced security while maintaining
the same helpful interface as previous versions.
        """)
        
        human_message = HumanMessage(content=query)
        
        # V4: Enhanced LLM call with better error handling
        try:
            response = self.llm.invoke([system_message, human_message])
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            self.logger.error(f"V4 LLM call failed: {e}")
            return f"V4 Castle Agent: LLM processing error - {str(e)}"
    
    
    
    def get_status(self) -> Dict[str, Any]:
        """Get current V4 business logic status"""
        return {
            "component": "BusinessLogicV4",
            "status": "Active",
            "llm_available": self.llm_available,
            "project_notes_loaded": len(self.project_notes) > 0,
            "v4_enhancements": {
                "enhanced_context": self.enable_enhanced_context,
                "notes_caching": self.enable_project_notes_caching,
                "response_optimization": self.enable_response_optimization
            },
            "v3_comparison": {
                "interface": "Identical for consistency",
                "capabilities": "Enhanced context and integration",
                "llm_integration": "Enhanced (V3: basic)",
                "project_notes": "Enhanced (V3: basic)",
                "security_integration": "Enhanced (V3: basic)"
            }
        }
