"""
ShadowLang Streamlit Application
Steganographic messaging system with encryption
"""
import streamlit as st
from shadowlang_pipeline import ShadowLangPipeline
import time


# Page configuration
st.set_page_config(
    page_title="ShadowLang - Steganographic Messaging",
    page_icon="🔒",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .success-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
    }
    .info-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
    }
    .warning-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        color: #856404;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">🔒 ShadowLang</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Hide encrypted messages in natural-looking text</div>', unsafe_allow_html=True)

# Initialize session state
if 'pipeline' not in st.session_state:
    st.session_state.pipeline = None
if 'stego_text' not in st.session_state:
    st.session_state.stego_text = None

# Sidebar for encryption key
with st.sidebar:
    st.header("🔑 Encryption Settings")
    encryption_key = st.text_input(
        "Encryption Password",
        type="password",
        help="This password encrypts your secret message. Use the same password to decrypt."
    )
    
    if encryption_key:
        if st.session_state.pipeline is None or st.session_state.get('last_key') != encryption_key:
            st.session_state.pipeline = ShadowLangPipeline(encryption_key)
            st.session_state.last_key = encryption_key
        st.success("✓ Pipeline initialized")
    else:
        st.warning("⚠ Enter a password to begin")
    
    st.markdown("---")
    st.markdown("### 📖 How it works")
    st.markdown("""
    1. **Encode**: Hide encrypted messages in normal text
    2. **Decode**: Extract and decrypt hidden messages
    3. Uses zero-width Unicode characters
    4. Messages are invisible but recoverable
    """)
    
    st.markdown("---")
    st.markdown("### 🎨 Method")
    st.info("**Zero-Width Characters**\n\nUses invisible Unicode characters (U+200B, U+200C, U+200D) to hide data")

# Main content tabs
tab1, tab2, tab3 = st.tabs(["📝 Encode Message", "🔍 Decode Message", "ℹ️ About"])

with tab1:
    st.header("Encode Secret Message")
    
    if not encryption_key:
        st.info("👈 Please set an encryption password in the sidebar first")
    else:
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("Secret Message")
            secret_message = st.text_area(
                "Enter your secret message",
                height=150,
                placeholder="Meet at the cafe at 5PM tomorrow",
                help="This message will be encrypted and hidden"
            )
        
        with col2:
            st.subheader("Cover Text")
            cover_text = st.text_area(
                "Enter natural-looking cover text",
                height=150,
                placeholder="The weather forecast shows sunny skies for the weekend. Perfect conditions for outdoor activities. Don't forget your sunscreen!",
                help="Your secret will be hidden in this text"
            )
        
        if st.button("🔒 Encode Message", type="primary", use_container_width=True):
            if not secret_message:
                st.error("❌ Please enter a secret message")
            elif not cover_text:
                st.error("❌ Please enter cover text")
            else:
                with st.spinner("Encoding message..."):
                    try:
                        stego_text = st.session_state.pipeline.encode(secret_message, cover_text)
                        st.session_state.stego_text = stego_text
                        
                        st.success("✅ Message encoded successfully!")
                        
                        st.markdown("### 📤 **COPY THIS TEXT** (Stego Text with Hidden Message)")
                        st.warning("⚠️ **IMPORTANT**: Copy the text below (not your original inputs) to send or decode later!")
                        
                        st.text_area(
                            "Stego Text - Copy this entire text:",
                            value=stego_text,
                            height=150,
                            help="This text looks normal but contains your hidden encrypted message",
                            key="stego_output"
                        )
                        
                        # Quick decode button
                        if st.button("🔍 Test Decode Now", use_container_width=True):
                            st.session_state.decode_input = stego_text
                            st.info("✓ Stego text loaded in Decode tab. Switch to 'Decode Message' tab to test!")
                        
                        # Show statistics
                        col_a, col_b, col_c = st.columns(3)
                        with col_a:
                            st.metric("Secret Length", f"{len(secret_message)} chars")
                        with col_b:
                            st.metric("Cover Length", f"{len(cover_text)} chars")
                        with col_c:
                            st.metric("Stego Length", f"{len(stego_text)} chars")
                        
                        # Show capacity info
                        capacity = st.session_state.pipeline.get_capacity(cover_text)
                        with st.expander("📊 Capacity Analysis"):
                            st.write(f"**Words in cover**: {capacity['word_count']}")
                            st.write(f"**Estimated capacity**: ~{capacity['estimated_capacity_chars']} characters")
                            
                            # Calculate usage
                            encrypted_size = len(st.session_state.pipeline.crypto.message_to_bits(secret_message))
                            usage_percent = (encrypted_size / capacity['estimated_capacity_bits']) * 100 if capacity['estimated_capacity_bits'] > 0 else 0
                            st.progress(min(usage_percent / 100, 1.0))
                            st.write(f"**Capacity used**: {usage_percent:.1f}%")
                        
                        # Verification
                        with st.expander("🔬 Verify Encoding"):
                            verify_result = st.session_state.pipeline.verify_encoding(
                                secret_message, cover_text
                            )
                            if verify_result['success']:
                                st.success("✓ Encoding verified! Message can be recovered.")
                            else:
                                st.error(f"✗ Verification failed: {verify_result.get('error', 'Unknown error')}")
                    
                    except Exception as e:
                        st.error(f"❌ Encoding failed: {str(e)}")

with tab2:
    st.header("Decode Secret Message")
    
    if not encryption_key:
        st.info("👈 Please set an encryption password in the sidebar first")
    else:
        # Quick access to previously encoded text
        if st.session_state.stego_text:
            st.info("💡 **Quick tip**: Use the stego text from the Encode tab, or paste any stego text below")
            if st.button("📋 Use Last Encoded Text", use_container_width=True):
                st.session_state.decode_input = st.session_state.stego_text
        
        st.subheader("Stego Text")
        
        # Use session state for input if available
        default_value = st.session_state.get('decode_input', '')
        
        stego_input = st.text_area(
            "Paste the stego text here (the OUTPUT from encoding, not your original cover text!)",
            value=default_value,
            height=200,
            placeholder="Paste the text containing the hidden message...",
            help="⚠️ IMPORTANT: Paste the STEGO TEXT (output from encoding), NOT the original cover text!",
            key="stego_decode_input"
        )
        
        col1, col2 = st.columns([3, 1])
        with col1:
            decode_button = st.button("🔓 Decode Message", type="primary", use_container_width=True)
        with col2:
            if st.button("🗑️ Clear", use_container_width=True):
                st.session_state.decode_input = ''
                st.rerun()
        
        if decode_button:
            if not stego_input:
                st.error("❌ Please paste stego text to decode")
            else:
                with st.spinner("Decoding message..."):
                    try:
                        recovered_message = st.session_state.pipeline.decode(stego_input)
                        
                        st.success("✅ Message decoded successfully!")
                        
                        st.subheader("🔓 Recovered Secret Message")
                        st.info(recovered_message)
                        
                        # Statistics
                        st.metric("Recovered Message Length", f"{len(recovered_message)} chars")
                        
                    except ValueError as e:
                        st.error(f"❌ Decoding failed: {str(e)}")
                        st.warning("⚠️ **Common issues:**")
                        st.markdown("""
                        1. Make sure you're using the **SAME password** that was used to encode
                        2. Make sure you copied the **STEGO TEXT** (the output after encoding), not the original cover text
                        3. Check that no characters were lost when copying/pasting
                        """)
                    except Exception as e:
                        st.error(f"❌ An error occurred: {str(e)}")
                        st.info("💡 Try encoding a test message first to see how it works")

with tab3:
    st.header("About ShadowLang")
    
    # Quick tutorial
    st.markdown("### 🎓 Quick Tutorial")
    
    with st.expander("📘 How to Use ShadowLang (Step-by-Step)", expanded=True):
        st.markdown("""
        #### Encoding a Message (Hiding):
        
        1. **Set Password** (in sidebar)
           - Enter a strong password
           - Remember this password!
        
        2. **Go to "Encode Message" tab**
        
        3. **Enter your secret message**
           - Example: "Meet at 5PM"
        
        4. **Enter natural-looking cover text**
           - Example: "The weather is nice today. Perfect for a walk."
           - This should be normal, innocent-looking text
        
        5. **Click "Encode Message"**
        
        6. **IMPORTANT: Copy the STEGO TEXT output**
           - ⚠️ Copy the text shown in the output box
           - ❌ NOT your original cover text!
           - ✅ The stego text looks almost identical but has hidden data
        
        ---
        
        #### Decoding a Message (Revealing):
        
        1. **Set the SAME password** (in sidebar)
           - Must match the encoding password exactly!
        
        2. **Go to "Decode Message" tab**
        
        3. **Paste the STEGO TEXT**
           - ⚠️ Paste what you copied from the encode output
           - ❌ NOT the original cover text
        
        4. **Click "Decode Message"**
        
        5. **View your secret message!**
        """)
    
    with st.expander("❓ Common Issues & Solutions"):
        st.markdown("""
        **Problem**: "No hidden message found in text"
        - **Solution**: You pasted the wrong text. Use the STEGO TEXT (output from encoding), not the original cover text
        
        **Problem**: Decoding gives gibberish or fails
        - **Solution**: Check that you're using the exact same password that was used to encode
        
        **Problem**: Characters seem to disappear
        - **Solution**: Some text editors/platforms may strip special characters. Try using plain text editors
        
        **Problem**: Can't see any difference in the text
        - **Solution**: That's correct! The hidden characters are invisible (zero-width). That's the point!
        """)
    
    st.markdown("---")
    
    st.markdown("""
    ### 🎯 What is ShadowLang?
    
    ShadowLang is a steganographic messaging system that hides encrypted messages inside 
    natural-looking text. The hidden messages are invisible to the naked eye but can be 
    reliably extracted and decrypted with the correct password.
    
    ### 🔧 How it works
    
    1. **Encryption**: Your secret message is encrypted using the password
    2. **Binary Conversion**: The encrypted data is converted to binary
    3. **Steganographic Embedding**: Binary data is encoded using zero-width Unicode characters
    4. **Distribution**: These invisible characters are embedded in your cover text
    5. **Extraction**: The receiver extracts the zero-width characters
    6. **Decryption**: The binary data is converted back and decrypted
    
    ### 🎨 Zero-Width Characters Method
    
    - **How it works**: Uses invisible Unicode characters (U+200B, U+200C, U+200D)
    - **Best for**: General use, maximum reliability
    - **Pros**: 
      - ✅ Completely invisible to readers
      - ✅ Very high capacity
      - ✅ Works in most platforms
    - **Cons**: 
      - ⚠️ Some platforms may strip Unicode characters
    
    ### 🛡️ Security Features
    
    - **AES Encryption**: Messages are encrypted before embedding
    - **Password Protection**: Only people with the correct password can decrypt
    - **Invisible Encoding**: Hidden data uses zero-width Unicode characters
    - **Exact Recovery**: Messages are reconstructed perfectly
    
    ### 📊 Technical Details
    
    - **Encoding Method**: Zero-width Unicode steganography
    - **Encryption**: Fernet (symmetric encryption with AES-128)
    - **Characters Used**:
      - Zero-width space (U+200B) for bit '0'
      - Zero-width non-joiner (U+200C) for bit '1'
      - Zero-width joiner (U+200D) as delimiter
    
    ### ⚠️ Important Notes
    
    - Both sender and receiver must use the **same password**
    - Keep your password secure and share it through a secure channel
    - The cover text should be long enough to hide your message naturally
    - Some text platforms may strip zero-width characters
    
    ### 🎓 Use Cases
    
    - Secure communication in public channels
    - Digital watermarking
    - Covert messaging
    - Educational purposes (cryptography & steganography)
    """)
    
    st.markdown("---")
    st.markdown("*Built with Streamlit and Cryptography*")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666;'>ShadowLang v1.0 | "
    "Steganographic Messaging System</div>",
    unsafe_allow_html=True
)