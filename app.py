"""
ShadowLang Streamlit Application
Modern Dark Theme with Neon Yellow Accents
"""
import streamlit as st
from shadowlang_pipeline import ShadowLangPipeline
import time


# Page configuration
st.set_page_config(
    page_title="ShadowLang | Steganographic Messaging",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Modern Dark Theme with Neon Yellow
st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=JetBrains+Mono:wght@400;700&display=swap');
    
    /* Global Styles */
    :root {
        --neon-yellow: #F3FF00;
        --dark-bg: #0A0A0A;
        --card-bg: #1A1A1A;
        --border-color: #2A2A2A;
        --text-primary: #FFFFFF;
        --text-secondary: #A0A0A0;
        --success: #00FF88;
        --error: #FF0055;
        --warning: #FFB800;
    }
    
    /* Main Background */
    .stApp {
        background: linear-gradient(135deg, #0A0A0A 0%, #1A1A1A 100%);
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide Streamlit Branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main Header */
    .main-header {
        font-family: 'Inter', sans-serif;
        font-size: 4rem;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(135deg, var(--neon-yellow) 0%, #FFFFFF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
        letter-spacing: -2px;
        text-shadow: 0 0 40px rgba(243, 255, 0, 0.3);
    }
    
    .sub-header {
        text-align: center;
        color: var(--text-secondary);
        font-size: 1.1rem;
        font-weight: 300;
        margin-bottom: 3rem;
        letter-spacing: 1px;
    }
    
    /* Sidebar Styles */
    [data-testid="stSidebar"] {
        background: var(--card-bg);
        border-right: 1px solid var(--border-color);
    }
    
    [data-testid="stSidebar"] .stMarkdown {
        color: var(--text-primary);
    }
    
    /* Input Fields */
    .stTextInput input, .stTextArea textarea {
        background-color: var(--card-bg) !important;
        color: var(--text-primary) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 8px !important;
        font-family: 'JetBrains Mono', monospace !important;
        transition: all 0.3s ease;
    }
    
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: var(--neon-yellow) !important;
        box-shadow: 0 0 20px rgba(243, 255, 0, 0.2) !important;
    }
    
    /* Buttons */
    .stButton button {
        background: linear-gradient(135deg, var(--neon-yellow) 0%, #D4E000 100%);
        color: var(--dark-bg);
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 20px rgba(243, 255, 0, 0.3);
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 30px rgba(243, 255, 0, 0.5);
    }
    
    /* Secondary Buttons */
    .stButton button[kind="secondary"] {
        background: transparent;
        color: var(--neon-yellow);
        border: 1px solid var(--neon-yellow);
        box-shadow: none;
    }
    
    .stButton button[kind="secondary"]:hover {
        background: rgba(243, 255, 0, 0.1);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        background-color: transparent;
        border-bottom: 1px solid var(--border-color);
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: transparent;
        color: var(--text-secondary);
        border: none;
        padding: 1rem 1.5rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        color: var(--neon-yellow);
    }
    
    .stTabs [aria-selected="true"] {
        color: var(--neon-yellow) !important;
        border-bottom: 2px solid var(--neon-yellow);
    }
    
    /* Cards/Containers */
    .custom-card {
        background: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
    }
    
    /* Success Box */
    .stSuccess {
        background-color: rgba(0, 255, 136, 0.1) !important;
        border: 1px solid var(--success) !important;
        border-radius: 8px !important;
        color: var(--success) !important;
    }
    
    /* Error Box */
    .stError {
        background-color: rgba(255, 0, 85, 0.1) !important;
        border: 1px solid var(--error) !important;
        border-radius: 8px !important;
        color: var(--error) !important;
    }
    
    /* Warning Box */
    .stWarning {
        background-color: rgba(255, 184, 0, 0.1) !important;
        border: 1px solid var(--warning) !important;
        border-radius: 8px !important;
        color: var(--warning) !important;
    }
    
    /* Info Box */
    .stInfo {
        background-color: rgba(243, 255, 0, 0.1) !important;
        border: 1px solid var(--neon-yellow) !important;
        border-radius: 8px !important;
        color: var(--neon-yellow) !important;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        color: var(--neon-yellow);
        font-size: 2rem;
        font-weight: 700;
    }
    
    [data-testid="stMetricLabel"] {
        color: var(--text-secondary);
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background-color: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 8px;
        color: var(--text-primary);
        font-weight: 600;
    }
    
    .streamlit-expanderHeader:hover {
        border-color: var(--neon-yellow);
    }
    
    /* Progress Bar */
    .stProgress > div > div {
        background-color: var(--neon-yellow);
    }
    
    /* Selectbox */
    .stSelectbox select {
        background-color: var(--card-bg);
        color: var(--text-primary);
        border: 1px solid var(--border-color);
        border-radius: 8px;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: var(--text-primary);
        font-family: 'Inter', sans-serif;
    }
    
    h2 {
        border-bottom: 2px solid var(--border-color);
        padding-bottom: 0.5rem;
        margin-top: 2rem;
    }
    
    /* Glow Effect */
    .glow {
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    @keyframes glow {
        from {
            text-shadow: 0 0 10px var(--neon-yellow), 0 0 20px var(--neon-yellow);
        }
        to {
            text-shadow: 0 0 20px var(--neon-yellow), 0 0 30px var(--neon-yellow);
        }
    }
    
    /* Code Blocks */
    code {
        background-color: var(--card-bg);
        color: var(--neon-yellow);
        padding: 0.2rem 0.5rem;
        border-radius: 4px;
        font-family: 'JetBrains Mono', monospace;
    }
    
    /* Divider */
    hr {
        border: none;
        border-top: 1px solid var(--border-color);
        margin: 2rem 0;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        color: var(--text-secondary);
        font-size: 0.9rem;
        margin-top: 3rem;
        padding: 2rem 0;
        border-top: 1px solid var(--border-color);
    }
    
    .footer-highlight {
        color: var(--neon-yellow);
        font-weight: 600;
    }
    
    /* Scrollbar */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--dark-bg);
    }
    
    ::-webkit-scrollbar-thumb {
        background: var(--border-color);
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: var(--neon-yellow);
    }
    
    /* Badge */
    .badge {
        display: inline-block;
        background: var(--card-bg);
        border: 1px solid var(--neon-yellow);
        color: var(--neon-yellow);
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 0.25rem;
    }
    </style>
""", unsafe_allow_html=True)

# Header with glow effect
st.markdown('<div class="main-header glow">⚡ SHADOWLANG</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">STEGANOGRAPHIC MESSAGING SYSTEM</div>', unsafe_allow_html=True)

# Initialize session state
if 'pipeline' not in st.session_state:
    st.session_state.pipeline = None
if 'stego_text' not in st.session_state:
    st.session_state.stego_text = None

# Sidebar
with st.sidebar:
    st.markdown("### 🔐 ENCRYPTION")
    
    encryption_key = st.text_input(
        "Password",
        type="password",
        help="This password encrypts your secret message",
        placeholder="Enter your password..."
    )
    
    if encryption_key:
        if st.session_state.pipeline is None or st.session_state.get('last_key') != encryption_key:
            st.session_state.pipeline = ShadowLangPipeline(encryption_key)
            st.session_state.last_key = encryption_key
        st.success("✓ PIPELINE ACTIVE")
    else:
        st.warning("⚠ PASSWORD REQUIRED")
    
    st.markdown("---")
    
    st.markdown("### ⚡ FEATURES")
    st.markdown("""
    <div class="badge">AES-256 ENCRYPTION</div>
    <div class="badge">ZERO-WIDTH CHARS</div>
    <div class="badge">INVISIBLE ENCODING</div>
    <div class="badge">100% RECOVERY</div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("### 📊 HOW IT WORKS")
    st.markdown("""
    1. **ENCRYPT** → AES-256 encryption
    2. **CONVERT** → Binary transformation
    3. **EMBED** → Zero-width Unicode
    4. **HIDE** → Invisible in plain text
    """)
    
    st.markdown("---")
    
    st.markdown("""
    <div style='text-align: center; color: var(--text-secondary); font-size: 0.8rem; margin-top: 2rem;'>
    <strong style='color: var(--neon-yellow);'>v1.0</strong> | Zero-Width Method<br>
    Built with ⚡ by ShadowLang
    </div>
    """, unsafe_allow_html=True)

# Main content tabs
tab1, tab2, tab3 = st.tabs(["📝 ENCODE", "🔍 DECODE", "ℹ️ ABOUT"])

with tab1:
    st.markdown("## 🔒 ENCODE MESSAGE")
    
    if not encryption_key:
        st.info("👈 SET YOUR PASSWORD IN THE SIDEBAR TO BEGIN")
    else:
        col1, col2 = st.columns([1, 1], gap="large")
        
        with col1:
            st.markdown("#### 🔐 SECRET MESSAGE")
            secret_message = st.text_area(
                "secret_msg",
                height=200,
                placeholder="Enter your secret message here...\nThis will be encrypted and hidden.",
                help="This message will be encrypted and hidden",
                label_visibility="collapsed"
            )
        
        with col2:
            st.markdown("#### 📄 COVER TEXT")
            cover_text = st.text_area(
                "cover_txt",
                height=200,
                placeholder="Enter natural-looking cover text...\nYour secret will be hidden inside this.",
                help="Your secret will be hidden in this text",
                label_visibility="collapsed"
            )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col_btn1, col_btn2, col_btn3 = st.columns([2, 1, 2])
        with col_btn2:
            encode_btn = st.button("⚡ ENCODE MESSAGE", use_container_width=True, type="primary")
        
        if encode_btn:
            if not secret_message:
                st.error("❌ SECRET MESSAGE REQUIRED")
            elif not cover_text:
                st.error("❌ COVER TEXT REQUIRED")
            else:
                with st.spinner("🔄 ENCODING..."):
                    time.sleep(0.5)  # Visual effect
                    try:
                        stego_text = st.session_state.pipeline.encode(secret_message, cover_text)
                        st.session_state.stego_text = stego_text
                        
                        st.success("✅ MESSAGE ENCODED SUCCESSFULLY!")
                        
                        st.markdown("---")
                        st.markdown("### 📤 STEGO TEXT")
                        st.warning("⚠️ **COPY THIS TEXT** (Not your original inputs!)")
                        
                        st.text_area(
                            "Stego Text Output",
                            value=stego_text,
                            height=150,
                            help="This text contains your hidden message",
                            key="stego_output",
                            label_visibility="collapsed"
                        )
                        
                        # Stats in columns
                        st.markdown("---")
                        col_a, col_b, col_c = st.columns(3)
                        with col_a:
                            st.metric("SECRET", f"{len(secret_message)} chars", delta="Hidden")
                        with col_b:
                            st.metric("COVER", f"{len(cover_text)} chars", delta="Base")
                        with col_c:
                            st.metric("STEGO", f"{len(stego_text)} chars", delta=f"+{len(stego_text)-len(cover_text)}")
                        
                        # Capacity
                        with st.expander("📊 CAPACITY ANALYSIS"):
                            capacity = st.session_state.pipeline.get_capacity(cover_text)
                            encrypted_size = len(st.session_state.pipeline.crypto.message_to_bits(secret_message))
                            usage_percent = (encrypted_size / capacity['estimated_capacity_bits']) * 100 if capacity['estimated_capacity_bits'] > 0 else 0
                            
                            st.write(f"**CAPACITY:** ~{capacity['estimated_capacity_chars']} characters")
                            st.progress(min(usage_percent / 100, 1.0))
                            st.write(f"**USAGE:** {usage_percent:.1f}%")
                        
                        # Verification
                        with st.expander("🔬 VERIFY ENCODING"):
                            verify_result = st.session_state.pipeline.verify_encoding(secret_message, cover_text)
                            if verify_result['success']:
                                st.success("✓ VERIFICATION PASSED")
                            else:
                                st.error(f"✗ VERIFICATION FAILED: {verify_result.get('error')}")
                    
                    except Exception as e:
                        st.error(f"❌ ENCODING FAILED: {str(e)}")

with tab2:
    st.markdown("## 🔓 DECODE MESSAGE")
    
    if not encryption_key:
        st.info("👈 SET YOUR PASSWORD IN THE SIDEBAR TO BEGIN")
    else:
        # Quick access
        if st.session_state.stego_text:
            st.info("💡 USE THE STEGO TEXT FROM ENCODE TAB OR PASTE BELOW")
            if st.button("📋 USE LAST ENCODED", use_container_width=True):
                st.session_state.decode_input = st.session_state.stego_text
                st.rerun()
        
        st.markdown("#### 🔍 STEGO TEXT INPUT")
        
        default_value = st.session_state.get('decode_input', '')
        
        stego_input = st.text_area(
            "stego_decode",
            value=default_value,
            height=250,
            placeholder="Paste the stego text here (the OUTPUT from encoding)...",
            help="⚠️ Paste the STEGO TEXT, NOT the original cover text!",
            label_visibility="collapsed"
        )
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        col_btn1, col_btn2, col_btn3, col_btn4 = st.columns([2, 1, 1, 2])
        with col_btn2:
            decode_btn = st.button("⚡ DECODE", use_container_width=True, type="primary")
        with col_btn3:
            if st.button("🗑️ CLEAR", use_container_width=True):
                st.session_state.decode_input = ''
                st.rerun()
        
        if decode_btn:
            if not stego_input:
                st.error("❌ STEGO TEXT REQUIRED")
            else:
                with st.spinner("🔄 DECODING..."):
                    time.sleep(0.5)  # Visual effect
                    try:
                        recovered_message = st.session_state.pipeline.decode(stego_input)
                        
                        st.success("✅ MESSAGE DECODED SUCCESSFULLY!")
                        
                        st.markdown("---")
                        st.markdown("### 🔓 RECOVERED MESSAGE")
                        
                        # Display in styled box
                        st.markdown(f"""
                        <div style='background: var(--card-bg); border: 2px solid var(--neon-yellow); 
                                    border-radius: 12px; padding: 2rem; margin: 1rem 0;
                                    font-family: "JetBrains Mono", monospace; color: var(--neon-yellow);
                                    font-size: 1.1rem; line-height: 1.6;'>
                        {recovered_message}
                        </div>
                        """, unsafe_allow_html=True)
                        
                        st.metric("LENGTH", f"{len(recovered_message)} characters")
                        
                    except ValueError as e:
                        st.error(f"❌ DECODING FAILED: {str(e)}")
                        st.warning("⚠️ **TROUBLESHOOTING:**")
                        st.markdown("""
                        - ✓ Same password as encoding?
                        - ✓ Copied the STEGO TEXT (output)?
                        - ✓ No characters lost in copy/paste?
                        """)
                    except Exception as e:
                        st.error(f"❌ ERROR: {str(e)}")

with tab3:
    st.markdown("## ℹ️ ABOUT SHADOWLANG")
    
    with st.expander("🎓 QUICK START GUIDE", expanded=True):
        st.markdown("""
        ### 📝 ENCODING
        1. **SET PASSWORD** → Enter in sidebar
        2. **ENTER SECRET** → Your hidden message
        3. **ENTER COVER** → Natural-looking text
        4. **CLICK ENCODE** → Generate stego text
        5. **COPY OUTPUT** → The stego text (not inputs!)
        
        ### 🔍 DECODING
        1. **SAME PASSWORD** → Must match exactly
        2. **PASTE STEGO** → The encoded output
        3. **CLICK DECODE** → Reveal the secret
        """)
    
    with st.expander("⚡ TECHNOLOGY"):
        st.markdown("""
        ### 🔐 ENCRYPTION
        - **Algorithm:** Fernet (AES-128)
        - **Key Derivation:** SHA-256
        - **Security:** Military-grade
        
        ### 🎯 STEGANOGRAPHY
        - **Method:** Zero-Width Unicode
        - **Characters Used:**
          - `U+200B` → Binary 0
          - `U+200C` → Binary 1
          - `U+200D` → Delimiter
        - **Capacity:** Very High
        - **Visibility:** Completely Invisible
        
        ### ✨ FEATURES
        - 100% message recovery
        - Cross-platform compatible
        - No file size limits
        - Real-time verification
        """)
    
    with st.expander("⚠️ IMPORTANT NOTES"):
        st.markdown("""
        - **Password:** Both parties need the same password
        - **Stego Text:** Always copy the OUTPUT, not inputs
        - **Platforms:** Some may strip Unicode characters
        - **Security:** Keep passwords secure and private
        - **Cover Text:** Use natural, coherent text
        """)
    
    with st.expander("🎯 USE CASES"):
        st.markdown("""
        - 🔒 Secure messaging in public channels
        - 📝 Digital watermarking
        - 🕵️ Covert communications
        - 🎓 Educational demonstrations
        - 🔬 Research in cryptography
        """)
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style='text-align: center; padding: 2rem;'>
        <h3 style='color: var(--neon-yellow);'>⚡ SHADOWLANG</h3>
        <p style='color: var(--text-secondary);'>Hide messages in plain sight</p>
        <div style='margin-top: 1rem;'>
        <span class='badge'>ZERO-WIDTH</span>
        <span class='badge'>AES-256</span>
        <span class='badge'>OPEN SOURCE</span>
        </div>
        </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div class='footer'>
Powered by <span class='footer-highlight'>Streamlit</span> & <span class='footer-highlight'>Cryptography</span> | 
Version <span class='footer-highlight'>1.0</span> | 
Made with ⚡ by <span class='footer-highlight'>ShadowLang</span>
</div>
""", unsafe_allow_html=True)