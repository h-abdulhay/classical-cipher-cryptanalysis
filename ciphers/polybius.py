"""Polybius kvadrati shifri: harfni 2 xonali raqam ko'rinishida yozadi.
  1 2 3 4 5
1 A B C D E
2 F G H I K   (J I ga teng)
3 L M N O P
4 Q R S T U
5 V W X Y Z
"""
from utils.frequency import ALPHABET


def _build_square(key=""):
    """Polybius kvadratini quradi (kalit bo'lsa, kalit harflari avval)."""
    seen = set()
    chars = []
    for c in key.upper():
        if c in ALPHABET and c not in seen and c != 'J':
            seen.add(c)
            chars.append(c)
    for c in ALPHABET:
        if c not in seen and c != 'J':
            seen.add(c)
            chars.append(c)
    # chars da 25 ta harf bor (J siz)
    return chars


def polybius_encrypt(text, key=""):
    """Harfni 2 xonali raqam ko'rinishida yozadi. J -> I ga aylanadi."""
    square = _build_square(key)
    table = {c: i for i, c in enumerate(square)}
    out = []
    for ch in text:
        upper = ch.upper()
        if upper == 'J':
            upper = 'I'
        if upper in table:
            idx = table[upper]
            row = idx // 5 + 1
            col = idx % 5 + 1
            out.append(f"{row}{col}")
        else:
            out.append(ch)
    return " ".join(out)


def polybius_decrypt(text, key=""):
    """Raqam juftliklarini harfga aylantiradi."""
    square = _build_square(key)
    # Faqat raqamlarni olamiz
    digits = "".join(c for c in text if c.isdigit())
    if len(digits) % 2 != 0:
        raise ValueError("Raqamlar soni juft bo'lishi kerak.")
    out = []
    for i in range(0, len(digits), 2):
        row = int(digits[i]) - 1
        col = int(digits[i + 1]) - 1
        if row < 0 or row > 4 or col < 0 or col > 4:
            raise ValueError(f"Noto'g'ri koordinata: {digits[i]}{digits[i+1]}")
        idx = row * 5 + col
        out.append(square[idx])
    return "".join(out)


if __name__ == "__main__":
    enc = polybius_encrypt("Hello World", "KEY")
    print("Shifrlangan:", enc)
    print("Ochilgan:   ", polybius_decrypt(enc, "KEY"))
