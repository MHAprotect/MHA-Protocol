import math
import hashlib

class MHAProtocol:
    """
    MHA Protocol - A mathematical approach to data security.
    This class implements the core logic for key generation, 
    encryption, and decryption.
    """

    def __init__(self, secret_seed: str):
        """
        Initializes the protocol with a secret seed.
        :param secret_seed: A string used as the base for all mathematical operations.
        """
        self.seed = secret_seed
        self.key = self._generate_base_key()

    def _generate_base_key(self) -> int:
        """
        Generates a large integer key based on the provided seed using SHA-256.
        """
        hash_object = hashlib.sha256(self.seed.encode())
        hex_dig = hash_object.hexdigest()
        # Convert hex to a large integer
        return int(hex_dig, 16)

    def encrypt(self, data: str) -> str:
        """
        Encrypts the input string using a mathematical transformation.
        """
        encrypted_chars = []
        for i, char in enumerate(data):
            # Apply a mathematical transformation based on the key and position
            transformation = (ord(char) + self.key + i) % 1114112  # Unicode range
            encrypted_chars.append(hex(transformation))
        
        return "|".join(encrypted_chars)

    def decrypt(self, encrypted_data: str) -> str:
        """
        Decrypts the encrypted string back to original text.
        """
        decrypted_chars = []
        parts = encrypted_data.split("|")
        
        for i, part in enumerate(parts):
            # Reverse the mathematical transformation
            encrypted_val = int(part, 16)
            original_val = (encrypted_val - self.key - i) % 1114112
            decrypted_chars.append(chr(original_val))
            
        return "".join(decrypted_chars)

# Example usage (This part can be removed or used for testing)
if __name__ == "__main__":
    # Initialize protocol with a secret seed
    protocol = MHAProtocol(secret_seed="SuperSecretKey123")

    # Original message
    original_message = "Hello MHA Protocol!"
    print(f"Original: {original_message}")

    # Encryption process
    encrypted_msg = protocol.encrypt(original_message)
    print(f"Encrypted: {encrypted_msg}")

    # Decryption process
    decrypted_msg = protocol.decrypt(encrypted_msg)
    print(f"Decrypted: {decrypted_msg}")

    # Verification
    if original_message == decrypted_msg:
        print("\n[SUCCESS] Decryption matches original message.")
    else:
        print("\n[ERROR] Decryption failed.")
