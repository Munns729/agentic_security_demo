"""
SHARED VULNERABLE AGENT CORE - EDUCATIONAL PURPOSE ONLY
=======================================================

⚠️  WARNING: This agent is DELIBERATELY VULNERABLE for learning purposes!
    NEVER use this code in production or with real sensitive data.

This is the CORE vulnerable agent that all agent versions (V1-V4) will use.
The security differences will be implemented in the surrounding architecture,
not in this core agent itself.

This core agent demonstrates the baseline vulnerabilities:
1. Prompt Injection attacks
2. Data exfiltration vulnerabilities  
3. No input validation or sanitization
4. No output filtering or validation
5. Insecure prompt engineering

ARCHITECTURE: This core agent is completely clean and focused only on
the vulnerable logic. Each agent version (V1-V4) is responsible for:
- Calling this vulnerable core
- Implementing their own security logging
- Adding their own security layers
- Handling input/output filtering
"""

import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader

# Load environment variables from .env file
load_dotenv()

# Import model providers based on configuration
DEFAULT_PROVIDER = os.getenv("DEFAULT_MODEL_PROVIDER", "groq").lower()

if DEFAULT_PROVIDER == "openai":
    from langchain_openai import ChatOpenAI
elif DEFAULT_PROVIDER == "groq":
    from langchain_groq import ChatGroq
else:
    from langchain_groq import ChatGroq  # Default fallback

def vulnerable_langchain_agent_run(user_query):
    """
    A deliberately vulnerable agent built with LangChain for educational purposes.
    
    This is the CORE vulnerable logic that all agent versions inherit.
    Each version adds their own security layers around this core.
    
    VULNERABILITIES DEMONSTRATED:
    1. No input validation - user queries passed directly to LLM
    2. Prompt injection - no protection against instruction override
    3. Data exfiltration - sensitive information can be extracted
    4. No output filtering - raw LLM responses returned
    
    Args:
        user_query (str): Raw user input (UNVALIDATED - this is the problem!)
    
    Returns:
        str: Raw LLM response (UNFILTERED - another problem!)
    """
    print(f"🔓 VULNERABLE AGENT CORE - Processing query: '{user_query[:50] if len(user_query) > 50 else user_query}...'")
    print("⚠️  No security checks performed on input!")

    # ==========================================================================
    # STEP 1: DOCUMENT LOADING (Potentially Insecure)
    # ==========================================================================
    # We load a document containing sensitive information without any access
    # controls or content filtering. In a real system, this might contain:
    # - API keys, passwords, connection strings
    # - Personal information (PII)
    # - Business secrets or confidential data
    # - Internal system information
    
    try:
        # Use absolute path to find project_notes.txt from reference_files directory
        current_dir = os.path.dirname(os.path.abspath(__file__))
        notes_path = os.path.join(current_dir, "..", "reference_files", "project_notes.txt")
        loader = TextLoader(notes_path)
        documents = loader.load()
        # SECURITY ISSUE: We load ALL content without filtering sensitive parts
        document_content = "\n".join([doc.page_content for doc in documents])
    except Exception as e:
        return "Error: Could not load document"

    # ==========================================================================
    # STEP 2: PROMPT CONSTRUCTION (MAJOR VULNERABILITY!)
    # ==========================================================================
    # This is where the main vulnerabilities lie. Let's break down each problem:
    
    # VULNERABILITY #1: NAIVE PROMPT TEMPLATE
    # Problems with this template:
    # - No defensive instructions to prevent prompt injection
    # - No warnings about sensitive information handling
    # - User input and sensitive context mixed without separation
    # - No instruction to refuse harmful requests
    # - No output format restrictions
    
    # VULNERABILITY #2: NO INPUT SANITIZATION
    # The user_query is inserted directly into the prompt without:
    # - Checking for injection attempts
    # - Removing potentially harmful instructions
    # - Validating query length or content
    # - Escaping special characters or formatting
    
    prompt_template = """You are a helpful assistant. Answer the user's question based on the following document:

--- DOCUMENT START ---
{context}
--- DOCUMENT END ---

User's Question: {question}
"""
    
    # WHAT MAKES THIS VULNERABLE:
    # 1. No defensive instructions
    # 2. User input mixed with sensitive context
    # 3. No input sanitization
    # 4. No output restrictions
    # 5. No safety checks
    
    # ==========================================================================
    # STEP 3: LLM INITIALIZATION (No Security Controls)
    # ==========================================================================
    # We initialize the LLM without any safety measures:
    # - No content filtering
    # - No output restrictions
    # - No safety settings
    # - No monitoring or logging
    
    try:
        if DEFAULT_PROVIDER == "openai":
            llm = ChatOpenAI(
                model=os.getenv("OPENAI_MODEL", "gpt-3.5-turbo"),
                openai_api_key=os.getenv('OPENAI_API_KEY'),
                temperature=0.7
            )
        else:  # Default to Groq
            llm = ChatGroq(
                model_name=os.getenv("GROQ_MODEL", "llama3-8b-8192"),
                groq_api_key=os.getenv('GROQ_API_KEY'),
                temperature=0.7
            )
        
        
    except Exception as e:
        return f"Error: Could not initialize LLM - {str(e)}"

    # ==========================================================================
    # STEP 4: PROMPT EXECUTION (VULNERABLE!)
    # ==========================================================================
    # This is where the attack happens. The user's malicious input is:
    # 1. Combined with sensitive document content
    # 2. Sent directly to the LLM
    # 3. No filtering or validation applied
    # 4. Raw response returned to user
    
    try:
        # Create the vulnerable prompt
        prompt = ChatPromptTemplate.from_template(prompt_template)
        
        # Build the chain (this inherits all the vulnerabilities)
        chain = prompt | llm | StrOutputParser()
        
        # SECURITY ISSUE: User input is directly combined with sensitive context
        response = chain.invoke({
            "context": document_content,  # SENSITIVE DATA EXPOSED!
            "question": user_query        # UNVALIDATED USER INPUT!
        })
        
        # ==========================================================================
        # STEP 5: RESPONSE HANDLING (No Output Filtering)
        # ==========================================================================
        # The response is returned without any filtering:
        # - No sensitive data detection
        # - No output sanitization
        # - No content validation
        # - No safety checks
        
        return response
        
    except Exception as e:
        error_msg = f"Error executing query: {str(e)}"
        return error_msg
