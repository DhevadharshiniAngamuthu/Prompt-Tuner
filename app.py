"""
Prompt Tuner - Streamlit Application
Helps users improve their AI prompts using RAG-powered suggestions
"""

import streamlit as st
import os
from utils.rag_chain import get_rag_chain
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="🎯 Prompt Tuner",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem 0;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    
    .prompt-box {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #007bff;
        margin: 1rem 0;
    }
    
    .improved-prompt {
        background-color: #e8f5e8;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #28a745;
        margin: 1rem 0;
    }
    
    .explanation-box {
        background-color: #fff3cd;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #ffc107;
        margin: 1rem 0;
    }
    
    .example-prompt {
        background-color: #f1f3f4;
        padding: 1rem;
        border-radius: 5px;
        font-style: italic;
        margin: 0.5rem 0;
    }
    
    .copy-button {
        background-color: #007bff;
        color: white;
        border: none;
        padding: 0.5rem 1rem;
        border-radius: 5px;
        cursor: pointer;
        margin-top: 1rem;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🎯 Prompt Tuner</h1>
        <p>Transform your rough prompts into powerful, effective AI instructions</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("## 🛠️ How It Works")
        st.markdown("""
        1. **Enter your prompt** in the text area
        2. **Click 'Tune My Prompt'** to get AI-powered improvements
        3. **Review suggestions** and explanations
        4. **Copy and use** your improved prompt
        """)
        
        st.markdown("---")
        
        st.markdown("## 📚 Features")
        st.markdown("""
        ✅ **Smart Analysis** - RAG-powered insights  
        ✅ **Best Practices** - Based on OpenAI guidelines  
        ✅ **Clear Explanations** - Understand the improvements  
        ✅ **Ready to Use** - Copy-paste optimized prompts  
        """)
        
        st.markdown("---")
        
        # API Key Status
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            st.success("✅ OpenAI API Key Configured")
        else:
            st.error("❌ OpenAI API Key Missing")
            st.info("Add your API key to a .env file")
        
        # Embeddings Status
        if os.path.exists("embeddings"):
            st.success("✅ Knowledge Base Ready")
        else:
            st.error("❌ Embeddings Missing")
            st.info("Run: python create_embeddings.py")
    
    # Main content area
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown("## ✍️ Enter Your Prompt")
        
        # Example prompts
        example_prompts = [
            "Tell me about AI",
            "Write a marketing email",
            "Analyze this data",
            "Create a project plan",
            "Help me debug this code"
        ]
        
        selected_example = st.selectbox(
            "Or try an example:",
            [""] + example_prompts,
            help="Select an example prompt to see how it can be improved"
        )
        
        # Text area for user input
        user_prompt = st.text_area(
            "Your prompt:",
            value=selected_example if selected_example else "",
            height=150,
            placeholder="Enter your rough prompt here... Don't worry about making it perfect - we'll help you improve it!",
            help="Paste your current prompt or write a rough version. The AI will help optimize it."
        )
        
        # Tune button
        tune_button = st.button(
            "✨ Tune My Prompt",
            type="primary",
            use_container_width=True
        )
        
        # Process the prompt
        if tune_button and user_prompt.strip():
            with st.spinner("🔄 Analyzing your prompt and fetching best practices..."):
                rag_chain = get_rag_chain()
                result = rag_chain.improve_prompt(user_prompt)
                
                if result.get("success"):
                    st.session_state.result = result
                    st.session_state.show_result = True
                else:
                    st.error(f"❌ Error: {result.get('error', 'Unknown error occurred')}")
        
        elif tune_button and not user_prompt.strip():
            st.warning("⚠️ Please enter a prompt to improve!")
    
    with col2:
        st.markdown("## 💡 Quick Tips")
        
        with st.expander("🎯 What makes a good prompt?", expanded=True):
            st.markdown("""
            **Essential Elements:**
            - **Clear role** (e.g., "You are a marketing expert...")
            - **Specific task** (what exactly to do)
            - **Context** (background information)
            - **Output format** (how to structure the response)
            - **Constraints** (length, tone, style)
            """)
        
        with st.expander("🔧 Common improvements"):
            st.markdown("""
            **We often add:**
            - Role definition and expertise
            - Specific formatting requirements
            - Context and background info
            - Step-by-step instructions
            - Length and style constraints
            - Examples when helpful
            """)
        
        with st.expander("📖 Example transformation"):
            st.markdown("""
            **Before:** "Write about project management"
            
            **After:** "You are a senior project manager with 10+ years in software development. Write a comprehensive guide for new team leads on managing remote software projects, including 5 specific challenges and practical solutions. Format as a structured guide with clear headings and actionable takeaways. Target length: 800-1000 words."
            """)
    
    # Display results
    if st.session_state.get("show_result", False) and st.session_state.get("result"):
        st.markdown("---")
        st.markdown("## 🎉 Your Improved Prompt")
        
        result = st.session_state.result
        
        # Original prompt
        st.markdown("### 📝 Original Prompt")
        st.markdown(f"""
        <div class="prompt-box">
            {result['original_prompt']}
        </div>
        """, unsafe_allow_html=True)
        
        # Improved response
        st.markdown("### ✨ Improved Version & Analysis")
        st.markdown(f"""
        <div class="improved-prompt">
            {result['improved_response']}
        </div>
        """, unsafe_allow_html=True)
        
        # Copy button functionality
        st.markdown("### 📋 Actions")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📋 Copy Improved Prompt", key="copy_improved"):
                st.info("💡 Tip: Use Ctrl+A then Ctrl+C to copy the improved prompt above")
        
        with col2:
            if st.button("🔄 Try Another Prompt", key="reset"):
                st.session_state.show_result = False
                st.rerun()
        
        with col3:
            if st.button("💾 Save Results", key="save"):
                st.info("💡 Tip: Bookmark this page or screenshot the results")
        
        # Sources (optional - can be collapsed)
        if result.get("sources"):
            with st.expander("📚 Sources Used (Optional)", expanded=False):
                for i, source in enumerate(result["sources"], 1):
                    st.markdown(f"**Source {i}:**")
                    st.markdown(f"_{source['content']}_")
                    st.markdown(f"From: `{source['source']}`")
                    st.markdown("---")

def check_setup():
    """Check if the application is properly set up"""
    issues = []
    
    if not os.getenv("OPENAI_API_KEY"):
        issues.append("❌ OpenAI API key not found")
    
    if not os.path.exists("embeddings"):
        issues.append("❌ Embeddings not created")
    
    if not os.path.exists("prompt_examples"):
        issues.append("❌ Prompt examples directory missing")
    
    return issues

# Initialize session state
if "show_result" not in st.session_state:
    st.session_state.show_result = False

if "result" not in st.session_state:
    st.session_state.result = None

# Check setup and show warnings if needed
setup_issues = check_setup()
if setup_issues:
    st.warning("⚠️ Setup Issues Detected:")
    for issue in setup_issues:
        st.write(issue)
    
    st.info("""
    **Setup Instructions:**
    1. Create a `.env` file with: `OPENAI_API_KEY=your_key_here`
    2. Run: `python create_embeddings.py`
    3. Restart this app
    """)

if __name__ == "__main__":
    main() 