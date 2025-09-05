def encrypt_with_meta(text: str, s1: int, s2: int):
    """Return (encrypted_text, metadata_string).
    metadata codes (one char per original char):
      '0' = non-letter (unchanged)
      '1' = lowercase, original in a-m
      '2' = lowercase, original in n-z
      '3' = uppercase, original in A-M
      '4' = uppercase, original in N-Z
    """
    enc_chars = []
    meta = []
    for ch in text:
        if 'a' <= ch <= 'm':
            new = chr((ord(ch) - ord('a') + s1 * s2) % 26 + ord('a'))
            enc_chars.append(new); meta.append('1')
        elif 'n' <= ch <= 'z':
            new = chr((ord(ch) - ord('a') - (s1 + s2)) % 26 + ord('a'))
            enc_chars.append(new); meta.append('2')
        elif 'A' <= ch <= 'M':
            new = chr((ord(ch) - ord('A') - s1) % 26 + ord('A'))
            enc_chars.append(new); meta.append('3')
        elif 'N' <= ch <= 'Z':
            new = chr((ord(ch) - ord('A') + (s2 ** 2)) % 26 + ord('A'))
            enc_chars.append(new); meta.append('4')
        else:
            enc_chars.append(ch); meta.append('0')
    return ''.join(enc_chars), ''.join(meta)


def decrypt_with_meta(enc_text: str, meta: str, s1: int, s2: int):
    """Reverse the encryption using the metadata string produced during encryption."""
    if len(enc_text) != len(meta):
        raise ValueError("Encrypted text and metadata length mismatch.")
    dec_chars = []
    for ch, m in zip(enc_text, meta):
        if m == '1':  # lowercase, original in a-m
            orig = chr((ord(ch) - ord('a') - s1 * s2) % 26 + ord('a'))
        elif m == '2':  # lowercase, original in n-z
            orig = chr((ord(ch) - ord('a') + (s1 + s2)) % 26 + ord('a'))
        elif m == '3':  # uppercase, original in A-M
            orig = chr((ord(ch) - ord('A') + s1) % 26 + ord('A'))
        elif m == '4':  # uppercase, original in N-Z
            orig = chr((ord(ch) - ord('A') - (s2 ** 2)) % 26 + ord('A'))
        else:  # '0' or anything else => unchanged
            orig = ch
        dec_chars.append(orig)
    return ''.join(dec_chars)


def process_files():
    try:
        shift1 = int(input("Enter shift1: ").strip())
        shift2 = int(input("Enter shift2: ").strip())
    except ValueError:
        print("Invalid input: shifts must be integers.")
        return

    # Read original
    try:
        with open("raw_text.txt", "r", encoding="utf-8") as f:
            original = f.read()
    except FileNotFoundError:
        print("File raw_text.txt not found in current folder.")
        return

    # Encrypt (and record metadata)
    encrypted_text, meta = encrypt_with_meta(original, shift1, shift2)
    with open("encrypted_text.txt", "w", encoding="utf-8") as f:
        f.write(encrypted_text)
    with open("encrypted_meta.txt", "w", encoding="utf-8") as f:
        f.write(meta)
    print("Encryption completed. Files written: encrypted_text.txt, encrypted_meta.txt")

    # Decrypt (using metadata)
    decrypted_text = decrypt_with_meta(encrypted_text, meta, shift1, shift2)
    with open("decrypted_text.txt", "w", encoding="utf-8") as f:
        f.write(decrypted_text)
    print("Decryption completed. File written: decrypted_text.txt")

    # Verify
    if original == decrypted_text:
        print("Decryption successful. The decrypted text matches the original text.")
    else:
        print("Decryption failed. The decrypted text does not match the original text.")


if __name__ == "__main__":
    process_files()
