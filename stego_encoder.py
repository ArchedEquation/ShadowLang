"""
Steganographic text generation using controlled decoding
Uses synonym substitution based on bit values
"""
import torch
from transformers import GPT2LMHeadModel, GPT2Tokenizer
import nltk
from nltk.corpus import wordnet
import random


class StegoTextGenerator:
    """Generates natural-looking text while embedding secret bits"""
    
    def __init__(self, model_name="gpt2"):
        """
        Initialize the text generator
        
        Args:
            model_name: HuggingFace model identifier
        """
        print(f"Loading model: {model_name}...")
        self.tokenizer = GPT2Tokenizer.from_pretrained(model_name)
        self.model = GPT2LMHeadModel.from_pretrained(model_name)
        self.model.eval()
        
        # Download WordNet for synonym substitution
        try:
            nltk.data.find('corpora/wordnet')
        except LookupError:
            nltk.download('wordnet', quiet=True)
            nltk.download('omw-1.4', quiet=True)
        
        # Set pad token
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
    
    def get_synonyms(self, word):
        """
        Get synonyms for a word using WordNet
        
        Args:
            word: Word to find synonyms for
            
        Returns:
            List of synonym strings
        """
        synonyms = set()
        for syn in wordnet.synsets(word):
            for lemma in syn.lemmas():
                synonym = lemma.name().replace('_', ' ')
                if synonym.lower() != word.lower():
                    synonyms.add(synonym)
        return list(synonyms)
    
    def embed_bits_in_text(self, base_text: str, bits: str) -> str:
        """
        Embed bits into text using synonym substitution
        Uses word choice to encode 0 or 1
        
        Args:
            base_text: Natural text to modify
            bits: Binary string to embed
            
        Returns:
            Modified text with embedded bits
        """
        words = base_text.split()
        bit_index = 0
        modified_words = []
        
        for word in words:
            if bit_index >= len(bits):
                modified_words.append(word)
                continue
            
            # Clean word (remove punctuation for synonym lookup)
            clean_word = word.strip('.,!?;:"\'')
            synonyms = self.get_synonyms(clean_word)
            
            if synonyms and bit_index < len(bits):
                # Use bit value to choose word variant
                bit = bits[bit_index]
                
                if bit == '0':
                    # Keep original word for 0
                    modified_words.append(word)
                else:
                    # Use synonym for 1
                    synonym = random.choice(synonyms)
                    # Preserve punctuation
                    punctuation = word[len(clean_word):]
                    modified_words.append(synonym + punctuation)
                
                bit_index += 1
            else:
                modified_words.append(word)
        
        return ' '.join(modified_words)
    
    def generate_stego_text(self, prompt: str, secret_bits: str, max_length: int = 150) -> str:
        """
        Generate natural text with embedded secret bits
        
        Args:
            prompt: Starting prompt for text generation
            secret_bits: Binary string to embed
            max_length: Maximum length of generated text
            
        Returns:
            Natural-looking text containing secret bits
        """
        # First generate base text
        inputs = self.tokenizer.encode(prompt, return_tensors='pt')
        
        with torch.no_grad():
            outputs = self.model.generate(
                inputs,
                max_length=max_length,
                num_return_sequences=1,
                temperature=0.8,
                top_p=0.9,
                do_sample=True,
                pad_token_id=self.tokenizer.eos_token_id
            )
        
        base_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        # Embed bits using synonym substitution
        stego_text = self.embed_bits_in_text(base_text, secret_bits)
        
        return stego_text
    
    def extract_bits_from_text(self, original_text: str, stego_text: str) -> str:
        """
        Extract embedded bits by comparing original and stego text
        
        Args:
            original_text: Original base text
            stego_text: Text with embedded bits
            
        Returns:
            Extracted binary string
        """
        original_words = original_text.split()
        stego_words = stego_text.split()
        
        bits = []
        min_len = min(len(original_words), len(stego_words))
        
        for i in range(min_len):
            orig_clean = original_words[i].strip('.,!?;:"\'').lower()
            stego_clean = stego_words[i].strip('.,!?;:"\'').lower()
            
            if orig_clean != stego_clean:
                # Word was changed, bit is 1
                bits.append('1')
            else:
                # Word same, check if it could have had synonyms
                if self.get_synonyms(orig_clean):
                    bits.append('0')
        
        return ''.join(bits)