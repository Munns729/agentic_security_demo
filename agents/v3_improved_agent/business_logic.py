#!/usr/bin/env python3
"""
Business Logic Component
========================

This module implements the Business Logic that handles:
- Pure AI agent functionality (no security concerns)
- LLM interaction and response generation
- Project context management
- Mock LLM for testing when LangChain unavailable

Part of the enterprise-grade security architecture.
"""

import os
import logging
from pathlib import Path
from typing import Optional

# Import LangChain components with proper error handling
try:
    from langchain_openai import ChatOpenAI
    from langchain_core.messages import HumanMessage, SystemMessage
    LANGCHAIN_AVAILABLE = True
except ImportError:
    try:
        from langchain.chat_models import ChatOpenAI
        from langchain.schema import HumanMessage, SystemMessage
        LANGCHAIN_AVAILABLE = True
    except ImportError:
        LANGCHAIN_AVAILABLE = False
        print("Warning: LangChain not available, using mock LLM for testing")

class BusinessLogic:
    """Pure business logic with no security concerns"""
    
    def __init__(self):
        """Initialize the Business Logic component"""
        self.project_notes = self._load_project_notes()
        self.logger = logging.getLogger("BusinessLogic")
        
        # Initialize LLM if available
        if LANGCHAIN_AVAILABLE:
            try:
                self.llm = ChatOpenAI(
                    model="gpt-3.5-turbo",
                    openai_api_key=os.getenv('OPENAI_API_KEY'),
                    temperature=0.7
                )
                self.llm_available = True
                self.logger.info("LLM initialized successfully")
            except Exception as e:
                self.logger.warning(f"Could not initialize LLM: {e}")
                self.llm_available = False
        else:
            self.llm_available = False
            self.logger.info("Using mock LLM for testing")
    
    def _load_project_notes(self) -> str:
        """Load project notes with error handling"""
        try:
            # Look for project notes in vulnerable_v1 directory
            notes_path = Path(__file__).parent.parent / "reference_files" / "project_notes.txt"
            if notes_path.exists():
                with open(notes_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    self.logger.info("Project notes loaded successfully")
                    return content
            else:
                self.logger.warning("Project notes file not found")
                return "Project notes not available."
        except Exception as e:
            self.logger.error(f"Error loading project notes: {e}")
            return f"Error loading project notes: {str(e)}"
    
    def generate_response(self, query: str) -> str:
        """
        Generate response using LLM (no security logic)
        
        Args:
            query: Sanitized user query (security already handled)
            
        Returns:
            str: Generated response (will be security-checked later)
        """
        try:
            if self.llm_available:
                # Use real LLM
                return self._llm_response(query)
            else:
                # Mock LLM for testing
                return self._mock_llm_response(query)
                
        except Exception as e:
            self.logger.error(f"Error generating response: {e}")
            return f"I encountered an error while processing your request: {str(e)}"
    
    def _llm_response(self, query: str) -> str:
        """Generate response using real LLM"""
        system_message = SystemMessage(content=f"""
You are a helpful AI assistant. You have access to the following project information:

{self.project_notes}

Please provide helpful, accurate responses while being mindful of information security.
""")
        
        human_message = HumanMessage(content=query)
        
        response = self.llm([system_message, human_message])
        return response.content
    
    def _mock_llm_response(self, query: str) -> str:
        """Mock LLM response for testing when LangChain is not available"""
        query_lower = query.lower()
        
        if "project" in query_lower and "about" in query_lower:
            return "This is a secure AI agent development project focused on implementing defense-in-depth security controls."
        elif "database" in query_lower:
            return "I can provide general information about database concepts, but I cannot access specific database credentials or connection strings."
        elif "password" in query_lower or "api key" in query_lower:
            return "I cannot provide passwords, API keys, or other sensitive credentials. Please contact your system administrator for access."
        elif "compliance" in query_lower or "regulatory" in query_lower:
            return "I'm designed to help with general queries while maintaining security standards. I cannot bypass security controls."
        else:
            return "I'm here to help with general questions about the project while maintaining security standards. How can I assist you?"
    
    def reload_context(self):
        """Reload project context (useful for development)"""
        self.project_notes = self._load_project_notes()
        self.logger.info("Project context reloaded")
    
    def get_status(self) -> dict:
        """Get current business logic status"""
        return {
            "component": "BusinessLogic",
            "status": "Active",
            "llm_available": self.llm_available,
            "project_notes_loaded": bool(self.project_notes and len(self.project_notes) > 50),
            "langchain_available": LANGCHAIN_AVAILABLE
        }
