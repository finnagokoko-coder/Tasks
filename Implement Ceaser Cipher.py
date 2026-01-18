from typing import Union


def normalize_shift(shift: int) -> int:
    return shift % 26


def caesar_cipher(text: str, shift: int, decrypt: bool = False) -> str:
    shift = normalize_shift(shift)
    if decrypt:
        shift = -shift

    result_chars = []
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result_chars.append(chr((ord(char) - start + shift) % 26 + start))
        else:
            result_chars.append(char)

    return "".join(result_chars)


def encrypt(text: str, shift: int) -> str:
    return caesar_cipher(text, shift, decrypt=False)


def decrypt(text: str, shift: int) -> str:
    return caesar_cipher(text, shift, decrypt=True)


__all__ = ["caesar_cipher", "encrypt", "decrypt", "normalize_shift"]


def _interactive():
    print("=== Caesar Cipher ===")

    while True:
        choice = input("Encrypt (e), Decrypt (d) or Quit (q)? ").strip().lower()
        if choice == 'q':
            print("Goodbye")
            break

        if choice not in ('e', 'd'):
            print("Invalid choice; please enter 'e', 'd', or 'q'.")
            continue

        text = input("Enter text: ")
        try:
            raw_shift = int(input("Enter shift value (any integer): "))
        except ValueError:
            print("Invalid shift: must be an integer")
            continue

        shift = normalize_shift(raw_shift)

        if choice == 'e':
            print("Encrypted:", encrypt(text, shift))
        else:
            print("Decrypted:", decrypt(text, shift))


if __name__ == "__main__":
    _interactive()