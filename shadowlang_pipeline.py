"""
Main ShadowLang pipeline integrating crypto and multiple steganography methods
"""
from crypto_utils import MessageCrypto
from simple_stego import MultiMethodStego


class ShadowLangPipeline:
    """Complete encode/decode pipeline for steganographic messaging"""
    
    def __init__(self, encryption_key: str, method: str = 'zero-width'):
        """
        Initialize the pipeline
        
        Args:
            encryption_key: Password for encryption/decryption
            method: Steganography method ('zero-width', 'whitespace', 'synonym')
        """
        self.crypto = MessageCrypto(encryption_key)
        self.method = method
        self.stego = MultiMethodStego(method)
        self.original_cover = None  # Store for synonym method
    
    def encode(self, secret_message: str, cover_text: str) -> str:
        """
        Encode secret message into cover text
        
        Args:
            secret_message: The secret message to hide
            cover_text: Natural-looking text to use as cover
            
        Returns:
            Stego text containing hidden message
        """
        # Store original for synonym method
        self.original_cover = cover_text
        
        # Step 1: Encrypt the secret message
        encrypted_bits = self.crypto.message_to_bits(secret_message)
        
        # Step 2: Embed encrypted bits into cover text
        stego_text = self.stego.embed_in_text(cover_text, encrypted_bits)
        
        return stego_text
    
    def decode(self, stego_text: str, original_cover: str = None) -> str:
        """
        Decode secret message from stego text
        
        Args:
            stego_text: Text containing hidden message
            original_cover: Original cover text (required for synonym method)
            
        Returns:
            Original secret message
        """
        # Step 1: Extract encrypted bits from stego text
        if self.method == 'synonym' and original_cover:
            encrypted_bits = self.stego.extract_from_text(stego_text, original_cover)
        else:
            encrypted_bits = self.stego.extract_from_text(stego_text)
        
        if not encrypted_bits:
            raise ValueError("No hidden message found in text")
        
        # Step 2: Decrypt to get original message
        secret_message = self.crypto.bits_to_message(encrypted_bits)
        
        return secret_message
    
    def get_capacity(self, cover_text: str) -> dict:
        """
        Calculate steganographic capacity of cover text
        
        Args:
            cover_text: Text to analyze
            
        Returns:
            Dictionary with capacity metrics
        """
        word_count = len(cover_text.split())
        char_count = len(cover_text)
        
        # Different methods have different capacities
        if self.method == 'zero-width':
            capacity_bits = char_count * 8  # Very high
        elif self.method == 'whitespace':
            capacity_bits = word_count  # One bit per word space
        elif self.method == 'synonym':
            # Count words with synonyms
            from simple_stego import SynonymEncoder
            syn_encoder = SynonymEncoder()
            synonym_words = sum(1 for word in cover_text.split() 
                              if word.strip('.,!?;:"\'').lower() in syn_encoder.SYNONYMS)
            capacity_bits = synonym_words
        else:
            capacity_bits = char_count
        
        return {
            'word_count': word_count,
            'char_count': char_count,
            'estimated_capacity_bits': capacity_bits,
            'estimated_capacity_chars': capacity_bits // 8,
            'method': self.method
        }
    
    def verify_encoding(self, secret_message: str, cover_text: str) -> dict:
        """
        Encode and immediately decode to verify correctness
        
        Args:
            secret_message: Message to test
            cover_text: Cover text to use
            
        Returns:
            Dictionary with verification results
        """
        try:
            # Encode
            stego_text = self.encode(secret_message, cover_text)
            
            # Decode (with original cover for synonym method)
            if self.method == 'synonym':
                recovered_message = self.decode(stego_text, cover_text)
            else:
                recovered_message = self.decode(stego_text)
            
            # Verify
            success = (recovered_message == secret_message)
            
            return {
                'success': success,
                'original_message': secret_message,
                'recovered_message': recovered_message,
                'stego_text': stego_text,
                'match': success,
                'method': self.method
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'method': self.method
            }
    
    def change_method(self, new_method: str):
        """
        Change steganography method
        
        Args:
            new_method: New method to use
        """
        self.method = new_method
        self.stego = MultiMethodStego(new_method)
    
    def get_method_info(self):
        """Get information about current method"""
        all_info = MultiMethodStego.get_method_info()
        return all_info.get(self.method, {})