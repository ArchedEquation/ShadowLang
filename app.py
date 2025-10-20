"""
ShadowLang Streamlit Application
Steganographic messaging system with multiple encoding methods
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
    
    st.markdown("---")
    
    st.header("🎨 Encoding Method")
    
    # Get available methods
    from simple_stego import MultiMethodStego
    methods_info = MultiMethodStego.get_method_info()
    
    method_options = {
        'Zero-Width Characters': 'zero-width',
        'Whitespace Encoding': 'whitespace',
        'Synonym Substitution': 'synonym'
    }
    
    selected_method_name = st.selectbox(
        "Choose encoding method",
        options=list(method_options.keys()),
        help="Different methods have different strengths"
    )
    
    selected_method = method_options[selected_method_name]
    
    # Show method info
    if selected_method in methods_info:
        info = methods_info[selected_method]
        with st.expander("ℹ️ Method Details", expanded=False):
            st.markdown(f"**{info['name']}**")
            st.write(info['description'])
            st.markdown("**Pros:**")
            for pro in info['pros']:
                st.markdown(f"- ✅ {pro}")
            st.markdown("**Cons:**")
            for con in info['cons']:
                st.markdown(f"- ⚠️ {con}")
            if info['requires_original']:
                st.warning("⚠️ This method requires the original cover text to decode!")
    
    if encryption_key:
        if st.session_state.pipeline is None or \
           st.session_state.get('last_key') != encryption_key or \
           st.session_state.get('last_method') != selected_method:
            st.session_state.pipeline = ShadowLangPipeline(encryption_key, selected_method)
            st.session_state.last_key = encryption_key
            st.session_state.last_method = selected_method
        st.success(f"✓ Pipeline initialized ({selected_method_name})")
    else:
        st.warning("⚠ Enter a password to begin")
    
    st.markdown("---")
    st.markdown("### 📖 How it works")
    st.markdown("""
    1. **Encode**: Hide encrypted messages in normal text
    2. **Decode**: Extract and decrypt hidden messages
    3. Choose your preferred encoding method
    4. Messages are invisible but recoverable
    """)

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
                        st.session_state.original_cover = cover_text  # Store for synonym method
                        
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
                        
                        # For synonym method, also need to save original cover
                        if selected_method == 'synonym':
                            st.info("📝 **Note for Synonym Method**: You'll also need the original cover text to decode. Save it separately!")
                            with st.expander("💾 Original Cover Text (Save This Too!)"):
                                st.text_area("Original Cover Text", value=cover_text, height=100, key="orig_cover_display")
                        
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
                            st.write(f"**Method**: {selected_method_name}")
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
        
        # For synonym method, need original cover text
        original_cover_input = None
        if selected_method == 'synonym':
            st.subheader("Original Cover Text")
            st.warning("⚠️ Synonym method requires the original cover text to decode!")
            original_cover_input = st.text_area(
                "Paste the original cover text here",
                value=st.session_state.get('original_cover', ''),
                height=150,
                placeholder="Paste the original cover text used during encoding...",
                help="This is required for the synonym substitution method",
                key="original_cover_input"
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
            elif selected_method == 'synonym' and not original_cover_input:
                st.error("❌ Please provide the original cover text (required for synonym method)")
            else:
                with st.spinner("Decoding message..."):
                    try:
                        # Decode based on method
                        if selected_method == 'synonym':
                            recovered_message = st.session_state.pipeline.decode(stego_input, original_cover_input)
                        else:
                            recovered_message = st.session_state.pipeline.decode(stego_input)
                        
                        st.success("✅ Message decoded successfully!")
                        
                        st.subheader("🔓 Recovered Secret Message")
                        st.info(recovered_message)
                        
                        # Statistics
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Recovered Message Length", f"{len(recovered_message)} chars")
                        with col2:
                            st.metric("Method Used", selected_method_name)
                        
                    except ValueError as e:
                        st.error(f"❌ Decoding failed: {str(e)}")
                        st.warning("⚠️ **Common issues:**")
                        st.markdown("""
                        1. Make sure you're using the **SAME password** that was used to encode
                        2. Make sure you copied the **STEGO TEXT** (the output after encoding), not the original cover text
                        3. Check that no characters were lost when copying/pasting
                        4. For synonym method, ensure you have the correct original cover text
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
        
        2. **Choose Encoding Method** (in sidebar)
           - Zero-Width: Best for most cases
           - Whitespace: Maximum compatibility
           - Synonym: Most natural-looking
        
        3. **Go to "Encode Message" tab**
        
        4. **Enter your secret message**
           - Example: "Meet at 5PM"
        
        5. **Enter natural-looking cover text**
           - Example: "The weather is nice today. Perfect for a walk."
           - This should be normal, innocent-looking text
        
        6. **Click "Encode Message"**
        
        7. **IMPORTANT: Copy the STEGO TEXT output**
           - ⚠️ Copy the text shown in the output box
           - ❌ NOT your original cover text!
           - ✅ The stego text looks almost identical but has hidden data
        
        ---
        
        #### Decoding a Message (Revealing):
        
        1. **Set the SAME password** (in sidebar)
           - Must match the encoding password exactly!
        
        2. **Select the SAME method** (in sidebar)
           - Must match the encoding method!
        
        3. **Go to "Decode Message" tab**
        
        4. **Paste the STEGO TEXT**
           - ⚠️ Paste what you copied from the encode output
           - ❌ NOT the original cover text
        
        5. **For Synonym method**: Also paste original cover text
        
        6. **Click "Decode Message"**
        
        7. **View your secret message!**
        """)
    
    with st.expander("❓ Common Issues & Solutions"):
        st.markdown("""
        **Problem**: "No hidden message found in text"
        - **Solution**: You pasted the wrong text. Use the STEGO TEXT (output from encoding), not the original cover text
        
        **Problem**: Decoding gives gibberish or fails
        - **Solution**: Check that you're using the exact same password AND method that was used to encode
        
        **Problem**: Characters seem to disappear
        - **Solution**: Some text editors/platforms may strip special characters. Try whitespace method instead
        
        **Problem**: Can't see any difference in the text
        - **Solution**: That's correct! For zero-width and whitespace methods, the hidden characters are invisible. That's the point!
        
        **Problem**: Synonym method changes are visible
        - **Solution**: That's expected! Synonym substitution creates natural-looking variations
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
    3. **Steganographic Embedding**: Binary data is encoded using your chosen method
    4. **Distribution**: The encoded data is embedded in your cover text
    5. **Extraction**: The receiver extracts the hidden data
    6. **Decryption**: The binary data is converted back and decrypted
    
    ### 🎨 Encoding Methods
    
    ShadowLang supports three different steganography methods:
    
    #### 1. Zero-Width Characters (Recommended)
    - **How it works**: Uses invisible Unicode characters (U+200B, U+200C, U+200D)
    - **Best for**: General use, high reliability
    - **Pros**: Completely invisible, high capacity, works everywhere
    - **Cons**: Some platforms may strip special characters
    - **Example**: "Hello World" → "Hello​‌​‍World" (invisible chars between)
    
    #### 2. Whitespace Encoding
    - **How it works**: Uses patterns of single/double spaces between words
    - **Best for**: Simple messages, format-sensitive platforms
    - **Pros**: Very hard to detect visually, survives most copying
    - **Cons**: Lower capacity, sensitive to text formatting
    - **Example**: "Hello World" → "Hello  World" (double space encodes data)
    
    #### 3. Synonym Substitution
    - **How it works**: Replaces words with synonyms based on bit values
    - **Best for**: Natural-looking modifications, linguistic steganography
    - **Pros**: Changes look like natural text variations, content-based
    - **Cons**: Requires original text to decode, limited by vocabulary
    - **Example**: "good day" → "great day" (synonym encodes '1' bit)
    
    ### 🛡️ Security Features
    
    - **AES Encryption**: Messages are encrypted before embedding
    - **Password Protection**: Only people with the correct password can decrypt
    - **Multiple Methods**: Choose the best method for your use case
    - **Invisible Encoding**: Hidden data is imperceptible (for zero-width/whitespace)
    - **Exact Recovery**: Messages are reconstructed perfectly
    
    ### 📊 Technical Details
    
    **Encryption:**
    - Algorithm: Fernet (symmetric encryption with AES-128)
    - Key Derivation: SHA-256 hash of password
    
    **Zero-Width Method:**
    - Zero-width space (U+200B) → bit '0'
    - Zero-width non-joiner (U+200C) → bit '1'
    - Zero-width joiner (U+200D) → delimiter
    
    **Whitespace Method:**
    - Single space → bit '0'
    - Double space → bit '1'
    - Embedded between words
    
    **Synonym Method:**
    - Original word → bit '0'
    - Synonym replacement → bit '1'
    - Uses predefined synonym dictionary
    
    ### ⚠️ Important Notes
    
    - Both sender and receiver must use the **same password**
    - Both must use the **same encoding method**
    - For synonym method, receiver needs the **original cover text**
    - Keep your password secure and share it through a secure channel
    - The cover text should be long enough to hide your message naturally
    - Some text platforms may strip zero-width characters (use whitespace method instead)
    
    ### 🎓 Use Cases
    
    - Secure communication in public channels
    - Digital watermarking
    - Covert messaging
    - Educational purposes (cryptography & steganography)
    - Research in steganography techniques
    """)
    
    st.markdown("---")
    st.markdown("*Built with Streamlit, Cryptography, and NLTK*")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666;'>ShadowLang v2.0 Multi-Method | "
    "Steganographic Messaging System</div>",
    unsafe_allow_html=True
)