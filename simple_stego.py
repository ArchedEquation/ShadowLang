"""
Multiple steganography encoding methods
Supports: Zero-Width, Whitespace, and Synonym-based encoding
"""
import re


class StegoEncoder:
    """Base class for steganographic encoding"""
    
    def embed(self, cover_text: str, secret_bits: str) -> str:
        """Embed secret bits into cover text"""
        raise NotImplementedError
    
    def extract(self, stego_text: str, original_text: str = None) -> str:
        """Extract secret bits from stego text"""
        raise NotImplementedError


class ZeroWidthEncoder(StegoEncoder):
    """Encode using zero-width Unicode characters"""
    
    ZERO_WIDTH_SPACE = '\u200b'  # Zero-width space for '0'
    ZERO_WIDTH_NON_JOINER = '\u200c'  # Zero-width non-joiner for '1'
    DELIMITER = '\u200d'  # Zero-width joiner as delimiter
    
    def encode_bits_to_chars(self, bits: str) -> str:
        """Convert binary string to zero-width characters"""
        encoded = self.DELIMITER
        for bit in bits:
            if bit == '0':
                encoded += self.ZERO_WIDTH_SPACE
            else:
                encoded += self.ZERO_WIDTH_NON_JOINER
        encoded += self.DELIMITER
        return encoded
    
    def embed(self, cover_text: str, secret_bits: str) -> str:
        """Embed using zero-width characters"""
        encoded = self.encode_bits_to_chars(secret_bits)
        sentences = re.split(r'([.!?]\s+)', cover_text)
        
        if len(sentences) > 1:
            mid_point = len(sentences) // 2
            sentences.insert(mid_point, encoded)
            return ''.join(sentences)
        else:
            return cover_text + encoded
    
    def extract(self, stego_text: str, original_text: str = None) -> str:
        """Extract zero-width characters"""
        bits = []
        start = stego_text.find(self.DELIMITER)
        if start == -1:
            return ""
        
        end = stego_text.find(self.DELIMITER, start + 1)
        if end == -1:
            return ""
        
        encoded_section = stego_text[start + 1:end]
        for char in encoded_section:
            if char == self.ZERO_WIDTH_SPACE:
                bits.append('0')
            elif char == self.ZERO_WIDTH_NON_JOINER:
                bits.append('1')
        
        return ''.join(bits)


class WhitespaceEncoder(StegoEncoder):
    """Encode using whitespace patterns (spaces vs tabs)"""
    
    def embed(self, cover_text: str, secret_bits: str) -> str:
        """Embed using space/double-space patterns after words"""
        words = cover_text.split()
        result = []
        bit_index = 0
        
        for i, word in enumerate(words):
            result.append(word)
            
            if i < len(words) - 1:  # Not the last word
                if bit_index < len(secret_bits):
                    # Use single space for '0', double space for '1'
                    if secret_bits[bit_index] == '0':
                        result.append(' ')
                    else:
                        result.append('  ')  # Double space
                    bit_index += 1
                else:
                    result.append(' ')  # Normal space if no more bits
        
        return ''.join(result)
    
    def extract(self, stego_text: str, original_text: str = None) -> str:
        """Extract from whitespace patterns"""
        bits = []
        i = 0
        in_word = False
        
        while i < len(stego_text):
            char = stego_text[i]
            
            if not char.isspace():
                in_word = True
                i += 1
            elif in_word:  # Just finished a word, check spacing
                in_word = False
                space_count = 0
                
                # Count consecutive spaces
                while i < len(stego_text) and stego_text[i] == ' ':
                    space_count += 1
                    i += 1
                
                # Encode bit based on space count
                if space_count > 0:
                    if space_count == 1:
                        bits.append('0')
                    else:  # 2 or more spaces
                        bits.append('1')
            else:
                i += 1
        
        return ''.join(bits)


class SynonymEncoder(StegoEncoder):
    """Encode using synonym substitution (simplified version)"""
    
    # Simple synonym dictionary for common words
    SYNONYMS = {
        'good': ['great', 'excellent', 'fine', 'nice'],
        'bad': ['poor', 'awful', 'terrible', 'horrible'],
        'big': ['large', 'huge', 'enormous', 'giant'],
        'small': ['tiny', 'little', 'mini', 'petite'],
        'happy': ['joyful', 'cheerful', 'glad', 'pleased'],
        'sad': ['unhappy', 'sorrowful', 'gloomy', 'dejected'],
        'fast': ['quick', 'rapid', 'swift', 'speedy'],
        'slow': ['sluggish', 'gradual', 'leisurely', 'unhurried'],
        'smart': ['intelligent', 'clever', 'bright', 'brilliant'],
        'beautiful': ['pretty', 'lovely', 'gorgeous', 'attractive'],
        'important': ['significant', 'crucial', 'vital', 'essential'],
        'interesting': ['fascinating', 'intriguing', 'engaging', 'compelling'],
        'old': ['ancient', 'aged', 'elderly', 'antique'],
        'new': ['fresh', 'novel', 'recent', 'modern'],
        'easy': ['simple', 'effortless', 'straightforward', 'elementary']
    }
    
    def __init__(self):
        # Create reverse mapping
        self.reverse_map = {}
        for base, syns in self.SYNONYMS.items():
            for syn in syns:
                self.reverse_map[syn.lower()] = base
    
    def embed(self, cover_text: str, secret_bits: str) -> str:
        """Embed using synonym substitution"""
        words = cover_text.split()
        result = []
        bit_index = 0
        
        for word in words:
            clean_word = word.strip('.,!?;:"\'').lower()
            punctuation = word[len(clean_word):] if len(word) > len(clean_word) else ''
            
            if clean_word in self.SYNONYMS and bit_index < len(secret_bits):
                # Word has synonyms available
                if secret_bits[bit_index] == '0':
                    # Keep original
                    result.append(word)
                else:
                    # Use random synonym
                    synonym = random.choice(self.SYNONYMS[clean_word])
                    # Preserve capitalization
                    if word[0].isupper():
                        synonym = synonym.capitalize()
                    result.append(synonym + punctuation)
                bit_index += 1
            else:
                result.append(word)
        
        return ' '.join(result)
    
    def extract(self, stego_text: str, original_text: str = None) -> str:
        """Extract from synonym patterns (requires original text)"""
        if not original_text:
            return ""
        
        stego_words = stego_text.split()
        original_words = original_text.split()
        bits = []
        
        min_len = min(len(stego_words), len(original_words))
        
        for i in range(min_len):
            stego_clean = stego_words[i].strip('.,!?;:"\'').lower()
            orig_clean = original_words[i].strip('.,!?;:"\'').lower()
            
            # Check if word changed and original had synonyms
            if orig_clean in self.SYNONYMS:
                if stego_clean == orig_clean:
                    bits.append('0')
                else:
                    bits.append('1')
        
        return ''.join(bits)


class MultiMethodStego:
    """Unified interface for all steganography methods"""
    
    METHODS = {
        'zero-width': ZeroWidthEncoder,
        'whitespace': WhitespaceEncoder,
        'synonym': SynonymEncoder
    }
    
    def __init__(self, method: str = 'zero-width'):
        """
        Initialize with selected method
        
        Args:
            method: One of 'zero-width', 'whitespace', 'synonym'
        """
        if method not in self.METHODS:
            raise ValueError(f"Unknown method: {method}. Use one of {list(self.METHODS.keys())}")
        
        self.method = method
        self.encoder = self.METHODS[method]()
    
    def embed_in_text(self, cover_text: str, secret_bits: str) -> str:
        """Embed secret bits into cover text"""
        return self.encoder.embed(cover_text, secret_bits)
    
    def extract_from_text(self, stego_text: str, original_text: str = None) -> str:
        """Extract secret bits from stego text"""
        return self.encoder.extract(stego_text, original_text)
    
    def text_to_bits(self, text: str) -> str:
        """Convert text to binary string"""
        return ''.join(format(ord(char), '08b') for char in text)
    
    def bits_to_text(self, bits: str) -> str:
        """Convert binary string to text"""
        chars = []
        for i in range(0, len(bits), 8):
            byte = bits[i:i+8]
            if len(byte) == 8:
                chars.append(chr(int(byte, 2)))
        return ''.join(chars)
    
    @classmethod
    def get_available_methods(cls):
        """Get list of available encoding methods"""
        return list(cls.METHODS.keys())
    
    @classmethod
    def get_method_info(cls):
        """Get information about each method"""
        return {
            'zero-width': {
                'name': 'Zero-Width Characters',
                'description': 'Uses invisible Unicode characters (most reliable)',
                'pros': ['Invisible', 'High capacity', 'Works everywhere'],
                'cons': ['May be stripped by some platforms'],
                'requires_original': False
            },
            'whitespace': {
                'name': 'Whitespace Encoding',
                'description': 'Uses space patterns (spaces vs double-spaces)',
                'pros': ['Simple', 'Hard to detect visually'],
                'cons': ['Lower capacity', 'Formatting sensitive'],
                'requires_original': False
            },
            'synonym': {
                'name': 'Synonym Substitution',
                'description': 'Replaces words with synonyms based on bits',
                'pros': ['Natural looking', 'Content-based'],
                'cons': ['Requires original text to decode', 'Limited vocabulary'],
                'requires_original': True
            }
        }