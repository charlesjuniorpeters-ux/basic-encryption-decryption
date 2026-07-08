def caesar_cipher(text: str, shift: int, mode: str = 'encrypt') -> str:
    """
    Handles both encryption and decryption using the Caesar Cipher formula.
    Leaves spaces, numbers, and punctuation completely untouched.
    """
    result = []
    
    # If decrypting, we just reverse the shift direction
    if mode == 'decrypt':
        shift = -shift
        
    for char in text:
        # Process uppercase letters
        if char.isupper():
            # Shift within the 65-90 ASCII range for A-Z
            shifted_char = chr((ord(char) - 65 + shift) % 26 + 65)
            result.append(shifted_char)
            
        # Process lowercase letters
        elif char.islower():
            # Shift within the 97-122 ASCII range for a-z
            shifted_char = chr((ord(char) - 97 + shift) % 26 + 97)
            result.append(shifted_char)
            
        else:
            # Leave punctuation, spaces, and numbers alone
            result.append(char)
            
    return "".join(result)

if __name__ == "__main__":
    print("DecodeLabs Crypto Tool - Project 2")
    print("----------------------------------")
    
    # 1. INPUT
    message = input("Enter your message: ")
    while True:
        try:
            key = int(input("Enter shift key (a number, e.g., 3): "))
            break
        except ValueError:
            print("Please enter a valid integer for the key.")
            
    # 2. PROCESS (Encryption)
    encrypted_message = caesar_cipher(message, key, mode='encrypt')
    
    # 3. OUTPUT
    print("\n--- Results ---")
    print(f"Original:  {message}")
    print(f"Encrypted: {encrypted_message}")
    
    # Validation check (Decryption)
    decrypted_message = caesar_cipher(encrypted_message, key, mode='decrypt')
    print(f"Decrypted: {decrypted_message} (Validation Match: {message == decrypted_message})")
