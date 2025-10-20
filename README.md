# 🔒 ShadowLang - Steganographic Messaging System

A sophisticated steganography system that hides encrypted messages inside natural-looking text using zero-width Unicode characters.

## 🎯 Overview

ShadowLang allows you to:
- Hide secret messages in plain text
- Encrypt messages before embedding
- Reliably recover hidden messages
- Maintain natural-looking cover text

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd shadowlang

# Install dependencies
pip install -r requirements.txt
```

### Running the Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:85. Click "Encode Message"
6. Copy the resulting stego text

### Decoding a Message

1. Set the same encryption password
2. Go to "Decode Message" tab
3. Paste the stego text
4. Click "Decode Message"
5. View the recovered secret message

## 🔐 Security Features

- **AES-256 Encryption**: Messages encrypted before embedding
- **Password Protection**: Requires correct password to decrypt
- **Zero-Width Encoding**: Invisible Unicode characters
- **Exact Recovery**: Perfect message reconstruction

## 🛠️ Technical Details

### Steganography Method

The system uses **zero-width Unicode characters** for steganography:

- `U+200B` (Zero-Width Space) → Binary `0`
- `U+200C` (Zero-Width Non-Joiner) → Binary `1`
- `U+200D` (Zero-Width Joiner) → Delimiter

### Encoding Process

```
Secret Message → Encrypt → Binary → Zero-Width Chars → Embed in Cover Text
```

### Decoding Process

```
Stego Text → Extract Zero-Width Chars → Binary → Decrypt → Secret Message
```

## 📊 Example

### Input
- **Secret Message**: `"Meet at 5PM"`
- **Cover Text**: `"The weather is great today!"`
- **Password**: `"mypassword123"`

### Output
- **Stego Text**: `"The weather​‌​‌‍ is great today!"` (contains hidden message)

*Note: The hidden characters are invisible in this display*

## 🧪 Testing

Test the system with the built-in verification:

```python
from shadowlang_pipeline import ShadowLangPipeline

pipeline = ShadowLangPipeline("mypassword")
result = pipeline.verify_encoding(
    secret_message="Hello, World!",
    cover_text="This is a normal sentence."
)
print(result)
```

## 📚 API Reference

### ShadowLangPipeline

```python
pipeline = ShadowLangPipeline(encryption_key: str)
```

#### Methods

- `encode(secret_message: str, cover_text: str) -> str`
  - Encodes secret message into cover text
  
- `decode(stego_text: str) -> str`
  - Extracts and decrypts hidden message
  
- `verify_encoding(secret_message: str, cover_text: str) -> dict`
  - Tests encode/decode cycle
  
- `get_capacity(cover_text: str) -> dict`
  - Calculates steganographic capacity

## ⚠️ Important Notes

1. **Password Security**: Both sender and receiver must use the exact same password
2. **Platform Compatibility**: Some platforms may strip zero-width characters
3. **Cover Text**: Use natural, coherent text for better concealment
4. **Message Size**: Keep messages reasonable relative to cover text size

## 🎓 Use Cases

- Secure communication in monitored environments
- Digital watermarking of text
- Covert messaging applications
- Research in steganography and cryptography
- Educational demonstrations

## 🔍 Limitations

- Zero-width characters may be removed by some text processors
- Not suitable for extremely short cover texts
- Requires secure password exchange between parties
- May not work in all text rendering environments

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- Additional steganography methods
- Enhanced robustness testing
- GUI improvements
- Performance optimization
- Extended documentation

## 📄 License

This project is for educational purposes. Use responsibly and in accordance with local laws.

## 🙏 Acknowledgments

Built using:
- **Streamlit** - Web interface
- **Cryptography** - Encryption library
- **Transformers** - Language models (optional)
- **NLTK** - Natural language processing

## 📞 Support

For issues or questions:
1. Check the "About" tab in the application
2. Review this README
3. Test with simple messages first
4. Ensure password consistency

---

**ShadowLang v1.0** - Hide messages in plain sight 🔒01`

## 📁 Project Structure

```
shadowlang/
├── app.py                      # Streamlit web interface
├── shadowlang_pipeline.py      # Main encoding/decoding pipeline
├── crypto_utils.py             # Encryption utilities
├── simple_stego.py             # Steganographic encoder/decoder
├── stego_encoder.py            # Alternative GPT-2 based encoder
├── requirements.txt            # Python dependencies
└── README.md                   # Documentation
```

## 🔧 Components

### 1. Crypto Utils (`crypto_utils.py`)
- Password-based encryption using Fernet
- Message to binary conversion
- Secure key derivation

### 2. Simple Stego (`simple_stego.py`)
- Zero-width character encoding
- Reliable message embedding
- Invisible to human readers

### 3. ShadowLang Pipeline (`shadowlang_pipeline.py`)
- Complete encode/decode workflow
- Integration of crypto + stego
- Message verification

### 4. Streamlit App (`app.py`)
- User-friendly web interface
- Encode and decode tabs
- Real-time verification

## 💻 Usage

### Encoding a Message

1. Set an encryption password in the sidebar
2. Go to "Encode Message" tab
3. Enter your secret message
4. Enter natural-looking cover text
5