"""
TechVest Chatbot Testing Interface
Streamlit app for internal testing of the TechVest chatbot API
"""

import streamlit as st
import requests
import time
from datetime import datetime
import uuid

# Page configuration
st.set_page_config(
    page_title="TechVest Chatbot Testing",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for TechVest branding
st.markdown("""
<style>
    .main {
        background-color: #f5f5f5;
    }
    .stTextInput > div > div > input {
        border-radius: 20px;
    }
    .stButton > button {
        border-radius: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 10px 30px;
        font-weight: bold;
    }
    .stButton > button:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
    .chat-message {
        padding: 1.5rem;
        border-radius: 15px;
        margin-bottom: 1rem;
        display: flex;
        flex-direction: column;
    }
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin-left: 20%;
    }
    .bot-message {
        background: white;
        color: #333;
        margin-right: 20%;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    }
    .message-header {
        font-weight: bold;
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    .debug-info {
        font-size: 0.8rem;
        color: #666;
        margin-top: 0.5rem;
        padding: 0.5rem;
        background: #f9f9f9;
        border-radius: 8px;
        font-family: monospace;
    }
    .header-gradient {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'session_id' not in st.session_state:
    st.session_state.session_id = f"test-{uuid.uuid4()}"
if 'total_queries' not in st.session_state:
    st.session_state.total_queries = 0
if 'avg_response_time' not in st.session_state:
    st.session_state.avg_response_time = 0

# Get API credentials from Streamlit secrets
try:
    API_ENDPOINT = st.secrets["api"]["endpoint"]
    API_KEY = st.secrets["api"]["key"]
except Exception as e:
    st.error("⚠️ API credentials not configured. Please set up secrets.toml file.")
    st.stop()

# Header
st.markdown("""
<div class="header-gradient">
    <h1>🤖 TechVest Chatbot Testing Interface</h1>
    <p>Internal testing environment for hybrid search chatbot API</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://via.placeholder.com/200x80/667eea/ffffff?text=TechVest", use_container_width=True)
    
    st.markdown("### 📊 Session Info")
    st.info(f"**Session ID:** `{st.session_state.session_id[:8]}...`")
    
    st.markdown("### 📈 Statistics")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Queries", st.session_state.total_queries)
    with col2:
        st.metric("Avg Response", f"{st.session_state.avg_response_time:.2f}s")
    
    st.markdown("### ⚙️ Actions")
    
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.session_id = f"test-{uuid.uuid4()}"
        st.session_state.total_queries = 0
        st.session_state.avg_response_time = 0
        st.rerun()
    
    if st.button("🔄 New Session", use_container_width=True):
        st.session_state.session_id = f"test-{uuid.uuid4()}"
        st.success("✅ New session started!")
    
    st.markdown("---")
    st.markdown("### ℹ️ API Info")
    st.caption(f"**Endpoint:** {API_ENDPOINT[:30]}...")
    st.caption(f"**Method:** Hybrid Search")
    
    with st.expander("🧪 Test Queries"):
        st.markdown("""
        - What is TechVest?
        - Tell me about investments
        - What services do you offer?
        - How can I contact you?
        - What is your delivery approach?
        """)

# Main chat area
st.markdown("### 💬 Chat")

# Display chat messages
for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    
    if role == "user":
        st.markdown(f"""
        <div class="chat-message user-message">
            <div class="message-header">👤 You</div>
            <div>{content}</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        debug_html = ""
        if "debug" in message:
            debug = message["debug"]
            debug_html = f"""
            <div class="debug-info">
                📊 Context: {debug.get('context_length', 'N/A')} chars | 
                ⏱️ Response Time: {debug.get('response_time', 'N/A')}s | 
                🔍 Method: {debug.get('retrieval_method', 'N/A')}
            </div>
            """
        
        st.markdown(f"""
        <div class="chat-message bot-message">
            <div class="message-header">🤖 TechVest Bot</div>
            <div>{content}</div>
            {debug_html}
        </div>
        """, unsafe_allow_html=True)

# Chat input
user_input = st.chat_input("Type your message here...")

if user_input:
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input,
        "timestamp": datetime.now()
    })
    
    # Show user message immediately
    st.markdown(f"""
    <div class="chat-message user-message">
        <div class="message-header">👤 You</div>
        <div>{user_input}</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Show typing indicator
    with st.spinner("🤖 TechVest Bot is thinking..."):
        try:
            # Call API
            start_time = time.time()
            
            response = requests.post(
                f"{API_ENDPOINT}?code={API_KEY}",
                json={
                    "message": user_input,
                    "session_id": st.session_state.session_id
                },
                headers={"Content-Type": "application/json"},
                timeout=60
            )
            
            response_time = time.time() - start_time
            
            if response.status_code == 200:
                data = response.json()
                
                # Update statistics
                st.session_state.total_queries += 1
                total_time = st.session_state.avg_response_time * (st.session_state.total_queries - 1) + response_time
                st.session_state.avg_response_time = total_time / st.session_state.total_queries
                
                # Check if blocked
                if data.get("blocked", False):
                    bot_message = f"⚠️ Message blocked by content safety: {data.get('security_rule', 'Unknown reason')}"
                else:
                    bot_message = data.get("response", "No response received")
                
                # Add bot message with debug info
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": bot_message,
                    "timestamp": datetime.now(),
                    "debug": {
                        "context_length": data.get("debug", {}).get("context_length", "N/A"),
                        "response_time": f"{response_time:.2f}",
                        "retrieval_method": data.get("retrieval_method", "N/A")
                    }
                })
                
            else:
                st.error(f"❌ API Error: {response.status_code} - {response.text[:200]}")
                
        except requests.exceptions.Timeout:
            st.error("❌ Request timed out. The API took too long to respond.")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
    
    # Rerun to show the bot's response
    st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.9rem;">
    <p>TechVest Chatbot Testing Interface | Built with Streamlit</p>
    <p>For internal testing purposes only</p>
</div>
""", unsafe_allow_html=True)
