"""
Simplified steganography using whitespace encoding
More reliable for exact message reconstruction
"""
import re


class SimpleStego:
    """Encode/decode messages using whitespace patterns"""
    
    ZERO_WIDTH_SPACE = '\u200b'  # Zero-width space for '0'
    ZERO_WIDTH_NON_JOINER = '\u200c'  # Zero-width non-joiner for '1'
    DELIMITER = '\u200d'  # Zero-width joiner as delimiter
    
    def __init__(self):
        """Initialize the simple stego encoder/decoder"""
        pass
    
    def encode_bits_to_whitespace(self, bits: str) -> str:
        """
        Convert binary string to zero-width characters
        
        Args:
            bits: Binary string (e.g., "01001011")
            
        Returns:
            String of zero-width characters
        """
        encoded = self.DELIMITER  # Start marker
        for bit in bits:
            if bit == '0':
                encoded += self.ZERO_WIDTH_SPACE
            else:
                encoded += self.ZERO_WIDTH_NON_JOINER
        encoded += self.DELIMITER  # End marker
        return encoded
    
    def decode_whitespace_to_bits(self, text: str) -> str:
        """
        Extract binary string from zero-width characters
        
        Args:
            text: Text containing zero-width characters
            
        Returns:
            Binary string
        """
        bits = []
        
        # Find content between delimiters
        start = text.find(self.DELIMITER)
        if start == -1:
            return ""
        
        end = text.find(self.DELIMITER, start + 1)
        if end == -1:
            return ""
        
        # Extract the encoded section
        encoded_section = text[start + 1:end]
        
        for char in encoded_section:
            if char == self.ZERO_WIDTH_SPACE:
                bits.append('0')
            elif char == self.ZERO_WIDTH_NON_JOINER:
                bits.append('1')
        
        return ''.join(bits)
    
    def embed_in_text(self, cover_text: str, secret_bits: str) -> str:
        """
        Embed secret bits into cover text using zero-width characters
        Distributes the encoding throughout the text
        
        Args:
            cover_text: Natural text to use as cover
            secret_bits: Binary string to hide
            
        Returns:
            Text with embedded secret
        """
        encoded = self.encode_bits_to_whitespace(secret_bits)
        
        # Insert after punctuation marks for natural distribution
        sentences = re.split(r'([.!?]\s+)', cover_text)
        
        if len(sentences) > 1:
            # Insert in the middle of the text
            mid_point = len(sentences) // 2
            sentences.insert(mid_point, encoded)
            return ''.join(sentences)
        else:
            # If no sentences, append to end
            return cover_text + encoded
    
    def extract_from_text(self, stego_text: str) -> str:
        """
        Extract secret bits from stego text
        
        Args:
            stego_text: Text containing hidden message
            
        Returns:
            Binary string of secret bits
        """
        return self.decode_whitespace_to_bits(stego_text)
    
    def text_to_bits(self, text: str) -> str:
        """
        Convert text to binary string
        
        Args:
            text: Plain text
            
        Returns:
            Binary representation
        """
        return ''.join(format(ord(char), '08b') for char in text)
    
    def bits_to_text(self, bits: str) -> str:
        """
        Convert binary string to text
        
        Args:
            bits: Binary string
            
        Returns:
            Plain text
        """
        chars = []
        for i in range(0, len(bits), 8):
            byte = bits[i:i+8]
            if len(byte) == 8:
                chars.append(chr(int(byte, 2)))
        return ''.join(chars)