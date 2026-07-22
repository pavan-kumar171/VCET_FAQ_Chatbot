import streamlit as st
from chatbot import VCETChatbot
import os

# Page setup
st.set_page_config(
    page_title="VCET Puttur - Smart FAQ Chatbot",
    page_icon="🎓",
    layout="wide"
)

# Custom styling - FIXED COLOR ISSUE
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    .vcet-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .chat-message {
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    .bot-message {
        background: white;
        border-left: 5px solid #48bb78;
        color: #1a202c;
    }
    
    .bot-message strong {
        color: #48bb78;
    }
    
    .answer-text {
        color: #2d3748;
        font-size: 1rem;
        line-height: 1.6;
        margin-top: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

if 'chatbot' not in st.session_state:
    st.session_state.chatbot = None

if 'message_count' not in st.session_state:
    st.session_state.message_count = 0

# Header
st.markdown("""
    <div class='vcet-header'>
        <h1>🎓 VCET Puttur Smart FAQ Chatbot</h1>
        <p>Vivekananda College of Engineering and Technology</p>
        <p style='font-size: 0.9rem;'>Ask me anything about the college!</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### ⚙️ Setup")
    
    # API Key
    if st.session_state.chatbot is None:
        st.warning("🔑 API Key Required")
        
        with st.expander("ℹ️ How to get API Key", expanded=True):
            st.markdown("""
            1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
            2. Sign in with Google
            3. Click "Create API Key"
            4. Copy and paste below
            """)
        
        api_key = st.text_input(
            "Enter API Key:",
            type="password",
            placeholder="Paste your key here..."
        )
        
        if st.button("🚀 Start Chatbot", use_container_width=True):
            if api_key.strip():
                with st.spinner("Starting..."):
                    try:
                        st.session_state.chatbot = VCETChatbot(api_key.strip())
                        st.success("✅ Ready!")
                        st.balloons()
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
            else:
                st.error("Please enter API key")
    else:
        st.success("✅ Chatbot Active")
        
        # Stats
        st.markdown("### 📊 Stats")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Questions", st.session_state.message_count)
        with col2:
            st.metric("Chats", len(st.session_state.chat_history))
    
    st.markdown("---")
    
    # Sample Questions
    st.markdown("### 💡 Try Asking")
    
    samples = {
        "🏫 About": [
            "What is VCET Puttur?",
            "Tell me about facilities",
        ],
        "📚 Academics": [
            "What departments are available?",
            "Tell me about CSE syllabus",
            "What is covered in DBMS?",
            "What topics are in Operating Systems?",
        ],
        "💼 Placements": [
            "What is the placement record?",
            "Which companies visit?",
            "What is the average package?",
        ],
        "📝 Admission": [
            "How to get admission?",
            "What is the fee structure?",
            "Which exams are accepted?",
        ],
        "📞 Contact": [
            "How to contact college?",
            "What is the address?",
            "How to reach from Mangalore?",
        ]
    }
    
    for category, questions in samples.items():
        with st.expander(category):
            for q in questions:
                if st.button(q, key=f"q_{q}", use_container_width=True):
                    st.session_state.current_q = q
                    st.rerun()
    
    st.markdown("---")
    
    # Actions
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.message_count = 0
        st.rerun()
    
    if st.button("🔄 Reset", use_container_width=True):
        st.session_state.chatbot = None
        st.session_state.chat_history = []
        st.session_state.message_count = 0
        st.rerun()
    
    st.markdown("---")
    st.info("""
    **VCET Puttur**
    
    📍 Nehru Nagar, Puttur  
    📞 08251-236775  
    📧 info@vcetputtur.ac.in
    """)

# Main area
if st.session_state.chatbot is None:
    # Welcome screen
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
            <div style='text-align: center; padding: 3rem; background: white; border-radius: 10px;'>
                <h2 style='color: #667eea;'>👋 Welcome!</h2>
                <p style='color: #2d3748;'>Enter your Gemini API key in the sidebar to start chatting.</p>
            </div>
        """, unsafe_allow_html=True)
else:
    # Show chat history
    for chat in st.session_state.chat_history:
        # User message
        st.markdown(f"""
            <div class='chat-message user-message'>
                <strong>👤 You:</strong><br>
                <div style='margin-top: 0.5rem;'>{chat['question']}</div>
            </div>
        """, unsafe_allow_html=True)
        
        # Bot message - FIXED COLOR
        st.markdown(f"""
            <div class='chat-message bot-message'>
                <strong>🤖 VCET Bot:</strong><br>
                <div class='answer-text'>{chat['answer']}</div>
            </div>
        """, unsafe_allow_html=True)
    
    # Input
    st.markdown("---")
    
    default = st.session_state.get('current_q', '')
    if 'current_q' in st.session_state:
        del st.session_state.current_q
    
    col1, col2 = st.columns([5, 1])
    
    with col1:
        question = st.text_input(
            "Ask:",
            placeholder="Type your question...",
            value=default,
            label_visibility="collapsed"
        )
    
    with col2:
        send = st.button("Send 📤", use_container_width=True)
    
    # Process question
    if (send or default) and question:
        if question.strip():
            with st.spinner("🤔 Thinking..."):
                try:
                    response = st.session_state.chatbot.chat(question)
                    st.session_state.chat_history.append(response)
                    st.session_state.message_count += 1
                    st.rerun()
                except Exception as e:
                    st.error(f"Error: {str(e)}")

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>Built with ❤️ using Streamlit & Gemini REST API</p>
        <p>VCET Puttur Skill Lab Project 2024</p>
    </div>
""", unsafe_allow_html=True)