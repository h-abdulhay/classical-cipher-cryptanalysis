"""Affine shifri: E(x) = (a*x + b) mod 26. a va 26 o'zaro tub bo'lishi shart.
Kriptotahlil: barcha mumkin bo'lgan a va b larni sinab ko'rish (brute force)."""
from utils.frequency import ALPHABET
from utils.scoring import chi_squared, clean_text


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def _mod_inverse(a, m):
    """a sonining mod m bo'yicha teskarisini topadi."""
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None


# 26 bilan o'zaro tub bo'lgan sonlar (a uchun)
VALID_A = [a for a in range(1, 26) if _gcd(a, 26) == 1]


def affine_encrypt(text, a, b):
    """Affine shifrlash: E(x) = (a*x + b) mod 26. a 26 bilan o'zaro tub bo'lishi shart."""
    if a not in VALID_A:
        raise ValueError(f"a={a} 26 bilan o'zaro tub emas. Mumkin: {VALID_A}")
    out = []
    for ch in text:
        if ch.isalpha() and ch.isascii():
            base = ord('A') if ch.isupper() else ord('a')
            x = ord(ch) - base
            out.append(chr((a * x + b) % 26 + base))
        else:
            out.append(ch)
    return "".join(out)


def affine_decrypt(text, a, b):
    """Affine ochish: D(x) = a^-1 * (x - b) mod 26."""
    if a not in VALID_A:
        raise ValueError(f"a={a} 26 bilan o'zaro tub emas. Mumkin: {VALID_A}")
    a_inv = _mod_inverse(a, 26)
    out = []
    for ch in text:
        if ch.isalpha() and ch.isascii():
            base = ord('A') if ch.isupper() else ord('a')
            y = ord(ch) - base
            out.append(chr((a_inv * (y - b)) % 26 + base))
        else:
            out.append(ch)
    return "".join(out)


def affine_crack(ciphertext, top=3):
    """Barcha a (12 ta) va b (26 ta) larni sinab ko'radi. 12*26 = 312 ta kombinatsiya."""
    results = []
    for a in VALID_A:
        for b in range(26):
            plain = affine_decrypt(ciphertext, a, b)
            score = chi_squared(plain)
            results.append((score, a, b, plain))
    results.sort(key=lambda x: x[0])
    return results[:top]


if __name__ == "__main__":
    enc = affine_encrypt("Hello World This Is A Test", 5, 8)
    print("Shifrlangan:", enc)
    print("Topilgan (eng yaxshi 3):")
    for score, a, b, p in affine_crack(enc):
        print(f"  a={a:2d} b={b:2d} ball={score:.2f}: {p}")
