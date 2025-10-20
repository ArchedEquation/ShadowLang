"""
Main ShadowLang pipeline integrating crypto and steganography
"""
from crypto_utils import MessageCrypto
from simple_stego import SimpleStego


class ShadowLangPipeline:
    """Complete encode/decode pipeline for steganographic messaging"""
    
    def __init__(self, encryption_key: str):
        """
        Initialize the pipeline
        
        Args:
            encryption_key: Password for encryption/decryption
        """
        self.crypto = MessageCrypto(encryption_key)
        self.stego = SimpleStego()
    
    def encode(self, secret_message: str, cover_text: str) -> str:
        """
        Encode secret message into cover text
        
        Args:
            secret_message: The secret message to hide
            cover_text: Natural-looking text to use as cover
            
        Returns:
            Stego text containing hidden message
        """
        # Step 1: Encrypt the secret message
        encrypted_bits = self.crypto.message_to_bits(secret_message)
        
        # Step 2: Embed encrypted bits into cover text
        stego_text = self.stego.embed_in_text(cover_text, encrypted_bits)
        
        return stego_text
    
    def decode(self, stego_text: str) -> str:
        """
        Decode secret message from stego text
        
        Args:
            stego_text: Text containing hidden message
            
        Returns:
            Original secret message
        """
        # Step 1: Extract encrypted bits from stego text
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
        # With zero-width encoding, capacity is essentially unlimited
        # Limited only by practical considerations
        word_count = len(cover_text.split())
        char_count = len(cover_text)
        
        return {
            'word_count': word_count,
            'char_count': char_count,
            'estimated_capacity_bits': char_count * 8,  # Very high capacity
            'estimated_capacity_chars': char_count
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
            
            # Decode
            recovered_message = self.decode(stego_text)
            
            # Verify
            success = (recovered_message == secret_message)
            
            return {
                'success': success,
                'original_message': secret_message,
                'recovered_message': recovered_message,
                'stego_text': stego_text,
                'match': success
            }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }