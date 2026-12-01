from utils.frequency import ALPHABET
from utils.scoring import chi_squared


def caesar_shift(text, shift):
    """Matnni 'shift' ga suradi (harflar uchun). Boshqa belgilar o'zgarmaydi."""
    result = []
    for ch in text:
        if ch.upper() in ALPHABET:
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
        else:
            result.append(ch)
    return "".join(result)


def caesar_encrypt(text, key):
    return caesar_shift(text, key)


def caesar_decrypt(text, key):
    return caesar_shift(text, -key)


def caesar_crack(ciphertext, top=3):
    """Barcha 26 kalitni sinaydi. Eng yaxshi 'top' ta natijani qaytaradi.
    Har bir natija: (ball, kalit, ochilgan_matn)"""
    results = []
    for key in range(26):
        plain = caesar_decrypt(ciphertext, key)
        score = chi_squared(plain)
        results.append((score, key, plain))
    results.sort(key=lambda x: x[0])
    return results[:top]
