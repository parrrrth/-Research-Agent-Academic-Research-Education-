"""
Streamlit Frontend for Research Agent
"""

import streamlit as st
import os
from research_agent import ResearchAgent
from dotenv import load_dotenv
import os

# Load .env file - try multiple paths
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(env_path)
load_dotenv()  # Also try default location

# Page configuration
st.set_page_config(
    page_title="Research Agent - Academic Assistant",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Modern and Creative Design
st.markdown("""
    <style>
    /* Main Container - Attractive Subtle Background */
    .main .block-container {
        padding-top: 0.5rem;
        padding-bottom: 0.5rem;
        padding-left: 1rem;
        padding-right: 1rem;
        background: linear-gradient(135deg, #e8ecf1 0%, #f5f7fa 50%, #e8ecf1 100%) !important;
        border-radius: 20px;
        max-width: 100%;
    }
    
    /* Main Background - Subtle Gradient */
    .main {
        background: linear-gradient(135deg, #e8ecf1 0%, #f5f7fa 50%, #e8ecf1 100%) !important;
        min-height: 100vh;
    }
    
    /* Remove white from stApp */
    .stApp {
        background: linear-gradient(135deg, #e8ecf1 0%, #f5f7fa 50%, #e8ecf1 100%) !important;
    }
    
    /* Content Cards - Neumorphic Style */
    .element-container {
        background: #ffffff !important;
        border-radius: 20px;
        padding: 0.6rem;
        margin: 0.3rem 0;
        box-shadow: 9px 9px 16px rgba(163, 177, 198, 0.6), -9px -9px 16px rgba(255, 255, 255, 0.5);
        border: none !important;
        position: relative;
        z-index: 1;
        overflow: visible;
    }
    
    /* Prevent overlapping elements - More aggressive fixes */
    .stButton, .stDownloadButton {
        position: relative !important;
        z-index: 2 !important;
        margin: 0.4rem 0 !important;
        clear: both !important;
        display: block !important;
        width: 100% !important;
    }
    
    .stTextArea, .stSelectbox, .stSlider {
        position: relative !important;
        z-index: 2 !important;
        margin: 0.4rem 0 !important;
        clear: both !important;
        display: block !important;
    }
    
    /* Fix button container spacing */
    .stButton>button {
        position: relative !important;
        z-index: 3 !important;
        overflow: hidden !important;
        white-space: nowrap !important;
        text-overflow: ellipsis !important;
        display: block !important;
        width: 100% !important;
        margin: 0 !important;
    }
    
    /* Fix text area overlapping */
    .stTextArea>div {
        position: relative !important;
        z-index: 2 !important;
        margin-bottom: 0.5rem !important;
        display: block !important;
        width: 100% !important;
    }
    
    .stTextArea>div>div {
        position: relative !important;
        width: 100% !important;
    }
    
    /* Fix selectbox overlapping */
    .stSelectbox>div {
        position: relative !important;
        z-index: 2 !important;
        margin-bottom: 1rem !important;
        display: block !important;
        width: 100% !important;
    }
    
    /* Fix columns spacing */
    [data-testid="column"] {
        position: relative !important;
        z-index: 1 !important;
        padding: 0 0.5rem !important;
        margin-bottom: 0.5rem !important;
    }
    
    /* Prevent text overflow and overlapping */
    * {
        box-sizing: border-box !important;
    }
    
    /* Fix Streamlit widget row containers */
    [data-testid="stVerticalBlock"] {
        gap: 0.3rem !important;
    }
    
    [data-testid="stHorizontalBlock"] {
        gap: 0.3rem !important;
        margin-bottom: 0.3rem !important;
    }
    
    /* Fix widget spacing */
    .stWidget {
        margin-bottom: 0.4rem !important;
        clear: both !important;
    }
    
    /* Remove any negative margins causing overlap */
    * {
        margin-top: 0 !important;
    }
    
    .stButton, .stDownloadButton, .stTextArea, .stSelectbox {
        margin-top: 0.4rem !important;
    }
    
    /* Fix any flex containers causing overlap */
    [style*="display: flex"] {
        flex-wrap: wrap !important;
        gap: 0.4rem !important;
    }
    
    /* Ensure proper line breaks */
    br {
        display: block !important;
        margin: 0.5rem 0 !important;
        content: "" !important;
    }
    
    /* Fix any inline elements causing overlap */
    span, a, strong, em {
        display: inline !important;
        position: relative !important;
    }
    
    /* Fix expander overlapping */
    .streamlit-expanderHeader {
        position: relative !important;
        z-index: 2 !important;
        margin-bottom: 0.5rem !important;
    }
    
    .streamlit-expanderContent {
        position: relative !important;
        z-index: 1 !important;
        margin-top: 0.5rem !important;
        padding-top: 0.5rem !important;
    }
    
    /* Fix Streamlit widget containers */
    [data-testid="stVerticalBlock"] > [style*="flex"] {
        flex-wrap: wrap !important;
        gap: 0.5rem !important;
    }
    
    /* Prevent any absolute positioning conflicts */
    .element-container > * {
        position: relative !important;
    }
    
    /* Fix any inline styles causing overlap */
    div[style*="position: absolute"] {
        position: relative !important;
    }
    
    /* Ensure proper spacing between rows */
    .row-widget {
        margin-bottom: 1rem !important;
        clear: both !important;
    }
    
    /* Professional Typography */
    * {
        font-family: 'Segoe UI', 'Roboto', 'Helvetica Neue', Arial, sans-serif !important;
    }
    
    /* Make all text dark for readability with professional colors */
    .stMarkdown, .stMarkdown p {
        color: #2c3e50 !important;
        font-size: 0.95rem !important;
        line-height: 1.6 !important;
    }
    
    .stMarkdown h1 {
        color: #1a252f !important;
        font-weight: 700 !important;
        font-size: 1.8rem !important;
    }
    
    .stMarkdown h2 {
        color: #2c3e50 !important;
        font-weight: 600 !important;
        font-size: 1.4rem !important;
    }
    
    .stMarkdown h3 {
        color: #34495e !important;
        font-weight: 600 !important;
        font-size: 1.2rem !important;
    }
    
    .stMarkdown h4 {
        color: #34495e !important;
        font-weight: 500 !important;
    }
    
    /* Streamlit default text with professional styling */
    p {
        color: #2c3e50 !important;
        font-size: 0.95rem !important;
        line-height: 1.6 !important;
    }
    
    h1, h2, h3, h4, h5, h6 {
        color: #1a252f !important;
        font-weight: 600 !important;
    }
    
    span, div {
        color: #2c3e50 !important;
    }
    
    /* Header Styles - Professional Touch */
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1a252f;
        text-align: center;
        margin-bottom: 0.2rem;
        padding: 0.3rem;
        font-family: 'Segoe UI', 'Roboto', sans-serif;
        letter-spacing: -0.8px;
        text-shadow: 0 1px 2px rgba(0,0,0,0.05);
    }
    
    .sub-header {
        font-size: 1.1rem;
        color: #5a6c7d;
        text-align: center;
        margin-bottom: 0.5rem;
        font-weight: 400;
        letter-spacing: 0.3px;
        font-style: normal;
    }
    
    /* Buttons - Professional Style */
    .stButton>button {
        width: 100%;
        background: #f0f0f3;
        color: #1a252f;
        font-weight: 600;
        font-size: 0.95rem;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 1.5rem;
        transition: all 0.3s ease;
        box-shadow: 5px 5px 10px rgba(163, 177, 198, 0.6), -5px -5px 10px rgba(255, 255, 255, 0.5);
        font-family: 'Segoe UI', sans-serif;
        letter-spacing: 0.2px;
    }
    
    .stButton>button:hover {
        box-shadow: inset 5px 5px 10px rgba(163, 177, 198, 0.6), inset -5px -5px 10px rgba(255, 255, 255, 0.5);
        transform: translateY(1px);
        color: #1a252f;
    }
    
    .stButton>button:active {
        box-shadow: inset 3px 3px 6px rgba(163, 177, 198, 0.6), inset -3px -3px 6px rgba(255, 255, 255, 0.5);
    }
    
    /* Primary button styling */
    .stButton>button[kind="primary"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #ffffff;
        font-weight: 600;
        box-shadow: 0 4px 6px rgba(102, 126, 234, 0.3);
    }
    
    .stButton>button[kind="primary"]:hover {
        background: linear-gradient(135deg, #5568d3 0%, #6a3f8f 100%);
        box-shadow: 0 6px 8px rgba(102, 126, 234, 0.4);
        color: #ffffff;
    }
    
    /* Sidebar - Subtle Gradient */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #f5f7fa 0%, #e8ecf1 100%);
    }
    
    [data-testid="stSidebar"] .stMarkdown h1,
    [data-testid="stSidebar"] .stMarkdown h2,
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: #1a252f;
        font-weight: 600;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Success/Error Messages */
    .stSuccess {
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        border-radius: 10px;
        padding: 1rem;
        border-left: 4px solid #28a745;
    }
    
    .stError {
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        border-radius: 10px;
        padding: 1rem;
        border-left: 4px solid #dc3545;
    }
    
    .stInfo {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        border-radius: 10px;
        padding: 1rem;
        border-left: 4px solid #17a2b8;
    }
    
    /* Tabs - Professional */
    .stTabs {
        position: relative;
        z-index: 1;
        margin-bottom: 1rem;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        margin-bottom: 0.5rem;
        border-bottom: 2px solid #e0e0e0;
        position: relative;
        z-index: 2;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: transparent;
        border-radius: 8px 8px 0 0;
        padding: 10px 20px;
        font-weight: 600;
        transition: all 0.3s ease;
        font-size: 0.95rem;
        color: #5a6c7d;
        font-family: 'Segoe UI', sans-serif;
        border-bottom: 2px solid transparent;
        position: relative;
        z-index: 3;
    }
    
    .stTabs [aria-selected="true"] {
        background: transparent;
        color: #667eea;
        border-bottom: 2px solid #667eea;
        box-shadow: none;
        z-index: 4;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        color: #667eea;
        background: rgba(102, 126, 234, 0.05);
        z-index: 4;
    }
    
    .stTabs [data-baseweb="tab-panel"] {
        position: relative;
        z-index: 1;
        margin-top: 0.3rem;
    }
    
    /* Text Areas - Professional Style */
    .stTextArea {
        margin-bottom: 0.5rem !important;
        clear: both !important;
    }
    
    .stTextArea>div {
        margin-bottom: 0.3rem !important;
    }
    
    .stTextArea>div>div {
        margin-bottom: 0.2rem !important;
    }
    
    .stTextArea>div>div>textarea {
        border-radius: 12px !important;
        border: 1px solid #e0e0e0 !important;
        padding: 1.2rem !important;
        font-size: 0.95rem !important;
        transition: all 0.3s ease !important;
        background: #ffffff !important;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05) !important;
        color: #2c3e50 !important;
        font-weight: 400 !important;
        font-family: 'Segoe UI', sans-serif !important;
        line-height: 1.5 !important;
        position: relative !important;
        z-index: 2 !important;
        width: 100% !important;
        resize: vertical !important;
        overflow-y: auto !important;
        display: block !important;
        margin: 0 !important;
    }
    
    .stTextArea>div>div>textarea::placeholder {
        color: #95a5a6 !important;
        font-style: italic;
    }
    
    .stTextArea>div>div>textarea:focus {
        box-shadow: 0 4px 8px rgba(102, 126, 234, 0.15);
        background: #ffffff !important;
        outline: none;
        border-color: #667eea;
    }
    
    /* Cards/Expanders */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        border-radius: 10px;
        font-weight: 600;
        color: #667eea;
    }
    
    /* Download Buttons - Professional */
    .stDownloadButton {
        position: relative !important;
        z-index: 3 !important;
        margin: 0.75rem 0 !important;
        clear: both !important;
        display: block !important;
        width: 100% !important;
    }
    
    .stDownloadButton>button {
        background: #f0f0f3 !important;
        color: #2c3e50 !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1) !important;
        border: 1px solid #e0e0e0 !important;
        font-family: 'Segoe UI', sans-serif !important;
        transition: all 0.3s ease !important;
        position: relative !important;
        z-index: 4 !important;
        width: 100% !important;
        overflow: hidden !important;
        white-space: nowrap !important;
        text-overflow: ellipsis !important;
        display: block !important;
        margin: 0 !important;
        padding: 0.75rem 1.5rem !important;
    }
    
    .stDownloadButton>button:hover {
        background: #e8e8e8 !important;
        box-shadow: 0 4px 6px rgba(0,0,0,0.15) !important;
        transform: translateY(-1px) !important;
        color: #1a252f !important;
        z-index: 5 !important;
    }
    
    /* Spinner */
    .stSpinner>div {
        border-top-color: #666;
    }
    
    /* Metrics/Stats - Professional */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        color: #1a252f;
        font-weight: 700;
        font-family: 'Segoe UI', sans-serif;
    }
    
    [data-testid="stMetricLabel"] {
        color: #5a6c7d;
        font-weight: 500;
        font-size: 0.9rem;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Chat Messages */
    [data-testid="stChatMessage"] {
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    
    /* Selectbox - Professional */
    .stSelectbox>div>div {
        border-radius: 8px;
        border: 1px solid #d0d0d0;
        font-family: 'Segoe UI', sans-serif;
        color: #2c3e50;
    }
    
    .stSelectbox>div>div:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Slider - Professional */
    .stSlider>div>div {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    }
    
    .stSlider label {
        color: #2c3e50;
        font-weight: 500;
        font-family: 'Segoe UI', sans-serif;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f0f0f3;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #d1d9e6;
        border-radius: 10px;
        box-shadow: inset 2px 2px 4px rgba(163, 177, 198, 0.6);
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: #b8c5d6;
    }
    
    /* Animation */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .fade-in {
        animation: fadeIn 0.5s ease-in;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "agent" not in st.session_state:
    st.session_state.agent = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "research_results" not in st.session_state:
    st.session_state.research_results = []


def initialize_agent(model_name: str = "gpt-3.5-turbo", temperature: float = 0.7):
    """Initialize the research agent"""
    try:
        if st.session_state.agent is None:
            with st.spinner("Initializing Research Agent..."):
                st.session_state.agent = ResearchAgent(model_name=model_name, temperature=temperature)
        return True
    except Exception as e:
        st.error(f"Error initializing agent: {str(e)}")
        st.info("Please make sure OPENAI_API_KEY is set in your .env file")
        return False


def main():
    """Main application"""
    # Custom Header with Personal Touch
    st.markdown("""
    <div style="margin-bottom: 0.8rem;">
        <div class="main-header">Academic Explorer</div>
        <div class="sub-header">Your Personal Research Companion</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Enhanced Sidebar
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 1rem; background: #ffffff; 
                     border-radius: 15px; color: #333; margin-bottom: 2rem;
                     box-shadow: 9px 9px 16px rgba(163, 177, 198, 0.6), -9px -9px 16px rgba(255, 255, 255, 0.5);">
            <h2 style="margin: 0; color: #1a252f; font-weight: 600; font-family: 'Segoe UI', sans-serif;">Settings</h2>
        </div>
        """, unsafe_allow_html=True)
        
        # API Key check with better styling
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            env_paths = [
                os.path.join(os.path.dirname(__file__), '.env'),
                os.path.join(os.getcwd(), '.env'),
                '.env'
            ]
            for env_file in env_paths:
                if os.path.exists(env_file):
                    try:
                        with open(env_file, 'r', encoding='utf-8') as f:
                            content = f.read()
                            for line in content.split('\n'):
                                line = line.strip()
                                if line.startswith('OPENAI_API_KEY='):
                                    api_key = line.split('=', 1)[1].strip()
                                    break
                        if api_key:
                            break
                    except Exception:
                        continue
        
        # Hardcoded fallback
        if not api_key:
            api_key = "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"
        
        if api_key:
            st.markdown("""
            <div style="padding: 0.8rem; background: #ffffff; 
                         border-radius: 12px; margin-bottom: 0.8rem;
                         box-shadow: 5px 5px 10px rgba(163, 177, 198, 0.6), -5px -5px 10px rgba(255, 255, 255, 0.5);">
                <strong style="color: #28a745; font-size: 0.9rem;">Ready to explore</strong>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="padding: 0.8rem; background: #ffffff; 
                         border-radius: 12px; margin-bottom: 0.8rem;
                         box-shadow: 5px 5px 10px rgba(163, 177, 198, 0.6), -5px -5px 10px rgba(255, 255, 255, 0.5);">
                <strong style="color: #dc3545; font-size: 0.9rem;">Setup required</strong>
            </div>
            """, unsafe_allow_html=True)
        
        # Model selection - Custom Style
        st.markdown("### Choose Your Model")
        model_name = st.selectbox(
            "Pick a model",
            ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo-preview"],
            index=0,
            help="Different models offer different capabilities",
            label_visibility="collapsed",
            key="model_selectbox"
        )
        
        # Temperature - Custom Style
        st.markdown("### Response Style")
        temperature = st.slider(
            "Adjust creativity",
            min_value=0.0,
            max_value=1.0,
            value=0.7,
            step=0.1,
            help="Move right for more creative, left for more focused responses",
            key="temperature_slider"
        )
        
        # Initialize agent button - Custom Text
        if st.button("Start Research Engine", use_container_width=True, type="primary", key="init_agent_button"):
            st.session_state.agent = None
            try:
                with st.spinner("Getting everything ready..."):
                    st.session_state.agent = ResearchAgent(model_name=model_name, temperature=temperature)
                st.success("All set! You're good to go.")
                st.balloons()
            except Exception as e:
                st.error(f"Something went wrong: {str(e)}")
        
        # Features - Custom Style
        st.markdown("### What You Can Do")
        features_data = [
            ("arXiv Database", "Physics, Math, Computer Science papers"),
            ("Semantic Scholar", "Citations and research metrics"),
            ("PubMed", "Biomedical and life sciences"),
            ("Smart Synthesis", "Connects ideas across fields"),
            ("Export Reports", "Save your findings as PDF")
        ]
        for title, desc in features_data:
            st.markdown(f"""
            <div style="padding: 0.6rem; margin: 0.3rem 0; background: #ffffff; 
                         border-radius: 12px; 
                         box-shadow: 3px 3px 6px rgba(163, 177, 198, 0.6), -3px -3px 6px rgba(255, 255, 255, 0.5);">
                <span style="color: #5a6c7d; font-size: 0.9rem;"><strong style="color: #1a252f;">{title}</strong> — {desc}</span>
            </div>
            """, unsafe_allow_html=True)
        
        # Stats - Custom Style
        st.markdown("### Your Activity")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Research Queries", len(st.session_state.research_results))
        with col2:
            st.metric("Conversations", len(st.session_state.chat_history) // 2)
        
        # About section - Personal Touch
        st.markdown("### About This Tool")
        st.markdown("""
        <div style="padding: 0.8rem; background: #ffffff; border-radius: 12px;
                     box-shadow: 3px 3px 6px rgba(163, 177, 198, 0.6), -3px -3px 6px rgba(255, 255, 255, 0.5);">
            <p style="margin: 0; font-size: 0.85rem; color: #666; line-height: 1.5;">
                A research tool that searches across academic databases and helps you discover insights from recent papers. Built to make research easier.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style="text-align: center; padding: 0.6rem; background: #ffffff; 
                     border-radius: 12px; margin-top: 0.5rem;
                     box-shadow: 3px 3px 6px rgba(163, 177, 198, 0.6), -3px -3px 6px rgba(255, 255, 255, 0.5);">
            <p style="margin: 0; font-size: 0.85rem; color: #666;">
                Powered by <strong style="color: #1a252f;">LangChain</strong> • <strong style="color: #1a252f;">Streamlit</strong> • <strong style="color: #1a252f;">Python</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Main content area with custom tabs
    tab1, tab2, tab3 = st.tabs(["Explore", "History", "Saved Reports"])
    
    with tab1:
        # Initialize agent
        if not initialize_agent(model_name, temperature):
            st.stop()
        
        # Research query section - Custom Style
        st.markdown("""
        <div style="padding: 1rem; background: #ffffff; 
                     border-radius: 20px; margin-bottom: 0.5rem; border: none;
                     box-shadow: 9px 9px 16px rgba(163, 177, 198, 0.6), -9px -9px 16px rgba(255, 255, 255, 0.5);">
            <h2 style="color: #1a252f; margin-bottom: 0.3rem; font-size: 1.3rem; font-weight: 600; font-family: 'Segoe UI', sans-serif;">What would you like to explore?</h2>
            <p style="color: #666; font-size: 0.95rem; line-height: 1.4; font-weight: 400; margin: 0;">Type your research question below. We'll search across multiple academic databases and bring you the latest findings.</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Research query input - Custom Style
        query = st.text_area(
            "Enter your research query:",
            height=100,
            placeholder="Try something like: What are the latest breakthroughs in quantum computing?",
            help="Be specific about what you're looking for",
            label_visibility="collapsed",
            key="research_query_textarea"
        )
        
        # Action buttons - Custom Layout
        col1, col2 = st.columns([3, 1])
        with col1:
            search_button = st.button("Start Research", type="primary", use_container_width=True, key="search_research_button")
        with col2:
            clear_button = st.button("Reset", use_container_width=True, key="clear_research_button")
        
        if clear_button:
            st.session_state.chat_history = []
            st.session_state.research_results = []
            st.rerun()
        
        if search_button and query:
            with st.spinner("Searching databases and gathering information..."):
                # Perform research
                result = st.session_state.agent.research(query, st.session_state.chat_history)
                
                if result["success"]:
                    # Store results
                    st.session_state.research_results.append(result)
                    st.session_state.chat_history.append({
                        "role": "user",
                        "content": query
                    })
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": result["response"]
                    })
                    
                    # Success message - Custom Style
                    st.markdown("""
                    <div style="padding: 0.6rem; background: #ffffff; 
                                 border-radius: 15px; margin: 0.3rem 0;
                                 box-shadow: 5px 5px 10px rgba(163, 177, 198, 0.6), -5px -5px 10px rgba(255, 255, 255, 0.5);">
                        <p style="margin: 0; color: #28a745; font-weight: 600;">Found some interesting results for you!</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Display results - Custom Style
                    st.markdown("""
                    <div style="padding: 0.8rem; background: #ffffff; 
                                 border-radius: 20px; margin: 0.3rem 0; border: none;
                                 box-shadow: 9px 9px 16px rgba(163, 177, 198, 0.6), -9px -9px 16px rgba(255, 255, 255, 0.5);">
                        <h2 style="color: #1a252f; margin: 0; font-size: 1.5rem; font-weight: 600; font-family: 'Segoe UI', sans-serif;">Your Research Findings</h2>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Results in compact neumorphic container
                    st.markdown(f"""
                    <div style="padding: 1rem; background: #ffffff; 
                                 border-radius: 20px; border: none; 
                                 box-shadow: 9px 9px 16px rgba(163, 177, 198, 0.6), -9px -9px 16px rgba(255, 255, 255, 0.5); 
                                 margin: 0.3rem 0;">
                    """, unsafe_allow_html=True)
                    st.markdown(f'<div style="color: #2c3e50; font-weight: 400; line-height: 1.7; font-size: 0.95rem; font-family: \'Segoe UI\', sans-serif;">{result["response"]}</div>', unsafe_allow_html=True)
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                    # Generate report
                    try:
                        report_md = st.session_state.agent.generate_report(query, result, format_type="markdown")
                        report_pdf = st.session_state.agent.generate_report(query, result, format_type="pdf")
                        
                        # Ensure PDF is bytes
                        if isinstance(report_pdf, str):
                            report_pdf = report_pdf.encode('utf-8')
                        
                        # Download buttons with unique keys
                        result_index = len(st.session_state.research_results) - 1
                        timestamp_str = result.get('timestamp', '').replace(':', '_').replace('-', '_')[:19] if result.get('timestamp') else str(result_index)
                        unique_id = f"{result_index}_{timestamp_str}"
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.download_button(
                                label="Save as PDF",
                                data=report_pdf,
                                file_name=f"research_report_{query[:30].replace(' ', '_').replace('/', '_')}.pdf",
                                mime="application/pdf",
                                type="primary",
                                key=f"main_pdf_download_{unique_id}"
                            )
                        with col2:
                            st.download_button(
                                label="Save as Markdown",
                                data=report_md.encode('utf-8') if isinstance(report_md, str) else report_md,
                                file_name=f"research_report_{query[:30].replace(' ', '_').replace('/', '_')}.md",
                                mime="text/markdown",
                                key=f"main_md_download_{unique_id}"
                            )
                    except Exception as e:
                        st.error(f"Error generating reports: {str(e)}")
                        st.info("Please ensure reportlab is installed: pip install reportlab")
                else:
                    error_msg = result.get('error', 'Unknown error')
                    st.error(f"❌ {error_msg}")
                    # If quota error, still show database results
                    if "quota" in error_msg.lower() or "429" in error_msg:
                        st.info("💡 Tip: The app can still search academic databases. Try searching again - database results will be shown even without AI synthesis.")
    
    with tab2:
        st.markdown("""
        <div style="padding: 1rem; background: #ffffff; 
                     border-radius: 15px; margin-bottom: 1rem;
                     box-shadow: 9px 9px 16px rgba(163, 177, 198, 0.6), -9px -9px 16px rgba(255, 255, 255, 0.5);">
            <h2 style="margin: 0; color: #1a252f; font-size: 1.3rem; font-weight: 600; font-family: 'Segoe UI', sans-serif;">Your Research History</h2>
            <p style="margin: 0.3rem 0 0 0; color: #666; font-size: 0.9rem;">All your previous queries and findings</p>
        </div>
        """, unsafe_allow_html=True)
        
        if not st.session_state.chat_history:
            st.markdown("""
            <div style="padding: 1rem; text-align: center; background: #ffffff; 
                         border-radius: 20px; border: none;
                         box-shadow: 9px 9px 16px rgba(163, 177, 198, 0.6), -9px -9px 16px rgba(255, 255, 255, 0.5);">
                <h3 style="color: #1a252f; font-size: 1.3rem; margin-bottom: 0.2rem; font-weight: 600; font-family: 'Segoe UI', sans-serif;">Nothing here yet</h3>
                <p style="color: #666; font-size: 0.95rem; font-weight: 400;">Start exploring in the <strong>Explore</strong> tab to see your research history here!</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Chat messages - Compact Neumorphic
            for i, msg in enumerate(st.session_state.chat_history):
                if msg["role"] == "user":
                    st.markdown(f"""
                    <div style="padding: 0.8rem; margin: 0.5rem 0; background: #ffffff; 
                                 border-radius: 15px; color: #333; margin-left: 15%;
                                 box-shadow: 5px 5px 10px rgba(163, 177, 198, 0.6), -5px -5px 10px rgba(255, 255, 255, 0.5);">
                        <strong style="color: #1a252f;">You:</strong><br><span style="color: #5a6c7d; font-size: 0.95rem;">{msg["content"]}</span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style="padding: 0.8rem; margin: 0.5rem 0; background: #ffffff; 
                                 border-radius: 15px; border-left: 4px solid #0f4c75; margin-right: 15%;
                                 box-shadow: 5px 5px 10px rgba(163, 177, 198, 0.6), -5px -5px 10px rgba(255, 255, 255, 0.5);">
                        <strong style="color: #1a252f;">Assistant:</strong><br><span style="color: #5a6c7d; font-size: 0.95rem;">{msg["content"]}</span>
                    </div>
                    """, unsafe_allow_html=True)
    
    with tab3:
        st.markdown("""
        <div style="padding: 0.8rem; background: #ffffff; 
                     border-radius: 15px; margin-bottom: 0.5rem;
                     box-shadow: 9px 9px 16px rgba(163, 177, 198, 0.6), -9px -9px 16px rgba(255, 255, 255, 0.5);">
            <h2 style="margin: 0; color: #1a252f; font-size: 1.3rem; font-weight: 600; font-family: 'Segoe UI', sans-serif;">Your Saved Reports</h2>
            <p style="margin: 0.2rem 0 0 0; color: #666; font-size: 0.9rem;">Download your research findings as PDF or Markdown files</p>
        </div>
        """, unsafe_allow_html=True)
        
        if not st.session_state.research_results:
            st.markdown("""
            <div style="padding: 1rem; text-align: center; background: #ffffff; 
                         border-radius: 20px; border: none;
                         box-shadow: 9px 9px 16px rgba(163, 177, 198, 0.6), -9px -9px 16px rgba(255, 255, 255, 0.5);">
                <h3 style="color: #1a252f; font-size: 1.3rem; margin-bottom: 0.2rem; font-weight: 600; font-family: 'Segoe UI', sans-serif;">No reports saved yet</h3>
                <p style="color: #666; font-size: 0.95rem; font-weight: 400;">Complete a research query and you'll be able to download your reports here!</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Reports - Compact Neumorphic Style with unique keys
            reversed_results = list(reversed(st.session_state.research_results))
            for i, result in enumerate(reversed_results, 1):
                # Create unique identifier for each report
                timestamp_str = result.get('timestamp', '').replace(':', '_').replace('-', '_').replace('.', '_')[:25] if result.get('timestamp') else f"report_{i}"
                query_safe = result['query'][:20].replace(' ', '_').replace('/', '_').replace('\\', '_')
                unique_id = f"{i}_{timestamp_str}_{query_safe}"
                
                st.markdown(f"""
                <div style="padding: 0.8rem; margin: 0.3rem 0; background: #ffffff; 
                             border-radius: 20px; border: none;
                             box-shadow: 9px 9px 16px rgba(163, 177, 198, 0.6), -9px -9px 16px rgba(255, 255, 255, 0.5);
                             transition: transform 0.3s ease;">
                    <h3 style="color: #1a252f; margin: 0; font-size: 1.1rem; font-weight: 600; font-family: 'Segoe UI', sans-serif;">Report {i}</h3>
                    <p style="color: #666; margin: 0.2rem 0; font-size: 0.9rem; line-height: 1.4; font-weight: 400;">{result['query'][:70]}...</p>
                    <p style="color: #999; font-size: 0.8rem; margin: 0; font-weight: 400;">Generated: {result.get('timestamp', 'N/A')[:10]}</p>
                </div>
                """, unsafe_allow_html=True)
                
                with st.expander(f"View Report {i}", expanded=False):
                    try:
                        report_md = st.session_state.agent.generate_report(result['query'], result, format_type="markdown")
                        report_pdf = st.session_state.agent.generate_report(result['query'], result, format_type="pdf")
                        
                        # Ensure PDF is bytes
                        if isinstance(report_pdf, str):
                            report_pdf = report_pdf.encode('utf-8')
                        
                        # Ensure Markdown is bytes for download
                        report_md_bytes = report_md.encode('utf-8') if isinstance(report_md, str) else report_md
                        
                        st.markdown(f"""
                        <div style="padding: 1rem; background: #ffffff; 
                                     border-radius: 20px; border: none;
                                     box-shadow: 9px 9px 16px rgba(163, 177, 198, 0.6), -9px -9px 16px rgba(255, 255, 255, 0.5);">
                        """, unsafe_allow_html=True)
                        st.markdown(f'<div style="color: #2c3e50; font-weight: 400; line-height: 1.6; font-size: 0.95rem; font-family: \'Segoe UI\', sans-serif;">{report_md}</div>', unsafe_allow_html=True)
                        st.markdown("</div>", unsafe_allow_html=True)
                        col1, col2 = st.columns(2)
                        with col1:
                            st.download_button(
                                label=f"Save as PDF",
                                data=report_pdf,
                                file_name=f"research_report_{i}.pdf",
                                mime="application/pdf",
                                key=f"report_pdf_{unique_id}",
                                type="primary",
                                use_container_width=True
                            )
                        with col2:
                            st.download_button(
                                label=f"Save as Markdown",
                                data=report_md_bytes,
                                file_name=f"research_report_{i}.md",
                                mime="text/markdown",
                                key=f"report_md_{unique_id}",
                                use_container_width=True
                            )
                    except Exception as e:
                        st.error(f"Error generating report: {str(e)}")
                        st.info("Please ensure reportlab is installed: pip install reportlab")


if __name__ == "__main__":
    main()

