# Secure Message App

This application allows users to input a message, which is then hashed using SHA-256 for integrity, encrypted using AES symmetric encryption, and later decrypted with integrity verification.

## Features
- Accepts user input (message)
- Hashes input using SHA-256
- Encrypts input using AES
- Decrypts and verifies integrity via hash comparison

## Requirements
- Python 3.7+
- `cryptography` library

## Setup
1. Install dependencies:
   ```powershell
   pip install cryptography
   ```
   OR
   ```powershell
   python -m venv .venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Run the app:
   ```powershell
   python secure_message_app.py
   ```

## How It Works
1. User enters a message.
2. The message is hashed using SHA-256.
3. The message is encrypted with AES (symmetric key).
4. The encrypted message is decrypted.
5. The hash of the decrypted message is compared to the original hash to verify integrity.

## Security Notes
- The symmetric key is generated at runtime and not stored.
- This app is for educational purposes and does not implement secure key management.
