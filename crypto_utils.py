"""
Cryptographic utilities for message encryption and decryption
"""
from cryptography.fernet import Fernet
import hashlib
import base64


class MessageCrypto:
    """Handles encryption and decryption of secret messages"""
    
    def __init__(self, password: str):
        """
        Initialize crypto with a password-derived key
        
        Args:
            password: User password for encryption/decryption
        """
        self.key = self._derive_key(password)
        self.cipher = Fernet(self.key)
    
    def _derive_key(self, password: str) -> bytes:
        """
        Derive a Fernet-compatible key from password
        
        Args:
            password: User password string
            
        Returns:
            32-byte base64-encoded key
        """
        # Use SHA256 to create a consistent hash
        hash_digest = hashlib.sha256(password.encode()).digest()
        # Fernet requires base64-encoded 32-byte key
        return base64.urlsafe_b64encode(hash_digest)
    
    def encrypt_message(self, message: str) -> str:
        """
        Encrypt message to base64 string
        
        Args:
            message: Plain text message to encrypt
            
        Returns:
            Base64-encoded encrypted message
        """
        encrypted = self.cipher.encrypt(message.encode())
        return base64.urlsafe_b64encode(encrypted).decode()
    
    def decrypt_message(self, encrypted_str: str) -> str:
        """
        Decrypt base64 string back to message
        
        Args:
            encrypted_str: Base64-encoded encrypted message
            
        Returns:
            Decrypted plain text message
        """
        encrypted_bytes = base64.urlsafe_b64decode(encrypted_str.encode())
        decrypted = self.cipher.decrypt(encrypted_bytes)
        return decrypted.decode()
    
    def message_to_bits(self, message: str) -> str:
        """
        Convert message to binary string
        
        Args:
            message: Encrypted message string
            
        Returns:
            Binary string representation
        """
        encrypted = self.encrypt_message(message)
        bits = ''.join(format(byte, '08b') for byte in encrypted.encode())
        return bits
    
    def bits_to_message(self, bits: str) -> str:
        """
        Convert binary string back to decrypted message
        
        Args:
            bits: Binary string
            
        Returns:
            Original decrypted message
        """
        # Convert bits to bytes
        byte_array = bytearray()
        for i in range(0, len(bits), 8):
            byte = bits[i:i+8]
            if len(byte) == 8:
                byte_array.append(int(byte, 2))
        
        encrypted_str = byte_array.decode()
        return self.decrypt_message(encrypted_str)