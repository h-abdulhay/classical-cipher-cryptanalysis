"""Beaufort shifri: Beaufort E(p) = (K - P) mod 26.
Vijenerga o'xshaydi, lekin shifrlash va ochish bir xil amal."""
from utils.scoring import clean_text


def beaufort_encrypt(text, key):
    """Beaufort shifrlash va ochish bir xil amal."""
    key = clean_text(key)
    if not key:
        raise ValueError("Kalit bo'sh bo'lishi mumkin emas.")
    out = []
    i = 0
    for ch in text:
        if ch.isalpha() and ch.isascii():
            base = ord('A') if ch.isupper() else ord('a')
            p = ord(ch) - base
            k = ord(key[i % len(key)]) - ord('A')
            c = (k - p) % 26
            out.append(chr(c + base))
            i += 1
        else:
            out.append(ch)
    return "".join(out)


def beaufort_decrypt(text, key):
    """Beaufort shifrida ochish ham shifrlash bilan bir xil."""
    return beaufort_encrypt(text, key)


if __name__ == "__main__":
    enc = beaufort_encrypt("Hello World", "KEY")
    print("Shifrlangan:", enc)
    print("Ochilgan:   ", beaufort_decrypt(enc, "KEY"))
