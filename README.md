Project 2: Basic Encryption and Decryption

This is a simple implementation of a Caesar Cipher built for Project 2 of the DecodeLabs Industrial Training Kit. It demonstrates how computers handle data transformation using text-to-integer shifting.

What it does

It takes any text message and encrypts or decrypts it by shifting the letters by a number you choose (the key). 

- Handles the complete Input-Process-Output (IPO) cycle.
- Uses Python's ord() and chr() functions to transform characters based on standard ASCII mathematical formulas.
- Safely handles edge cases: spaces, numbers, and punctuation marks are ignored and left exactly as they are.
- Includes an automatic validation check to make sure the decryption brings back the exact original message.

How to run it

Make sure you have Python installed, then follow these steps:

1. Save the code into a file named cipher.py
2. Open your terminal, navigate to that folder, and run:
   python cipher.py
3. Enter your secret message and the shift number to see it encrypt and decrypt.
