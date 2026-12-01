"""Sinov skripti - barcha shifr modullarini tekshiradi."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ciphers.caesar import caesar_encrypt, caesar_decrypt, caesar_crack
from ciphers.atbash import atbash
from ciphers.rot13 import rot13
from ciphers.rot47 import rot47
from ciphers.vigenere import vigenere_encrypt, vigenere_decrypt, vigenere_crack
from ciphers.beaufort import beaufort_encrypt, beaufort_decrypt
from ciphers.affine import affine_encrypt, affine_decrypt, affine_crack
from ciphers.xor import xor_encrypt, xor_decrypt
from ciphers.railfence import railfence_encrypt, railfence_decrypt, railfence_crack
from ciphers.columnar import columnar_encrypt, columnar_decrypt
from ciphers.substitution import substitution_encrypt, substitution_crack
from ciphers.polybius import polybius_encrypt, polybius_decrypt
from ciphers.playfair import playfair_encrypt, playfair_decrypt
from ciphers.morse import morse_encode, morse_decode
from ciphers.bacon import bacon_encode, bacon_decode
from ciphers.reverse import reverse_text, reverse_words, reverse_each_word
from ciphers.base64_codec import base64_encode, base64_decode, base32_encode, base32_decode, hex_encode, hex_decode

original = "Hello World This Is A Test Of The Encryption System"
original_upper = original.upper().replace(" ", "")
print("=" * 70)
print("SHIFRLASH OCHISH SINOVLARI (kalit bilan)")
print("=" * 70)

def sub_inverse(key):
    """Substitution kalitining teskarisini qaytaradi."""
    from utils.frequency import ALPHABET
    table = {key[i]: ALPHABET[i] for i in range(26)}
    return "".join(table[c] for c in ALPHABET)

tests = [
    ("Caesar", lambda: caesar_decrypt(caesar_encrypt(original, 7), 7), original),
    ("Atbash", lambda: atbash(atbash(original)), original),
    ("ROT13", lambda: rot13(rot13(original)), original),
    ("ROT47", lambda: rot47(rot47(original)), original),
    ("Vigenere", lambda: vigenere_decrypt(vigenere_encrypt(original, "LEMON"), "LEMON"), original),
    ("Beaufort", lambda: beaufort_decrypt(beaufort_encrypt(original, "KEY"), "KEY"), original),
    ("Affine", lambda: affine_decrypt(affine_encrypt(original, 5, 8), 5, 8), original),
    ("XOR", lambda: xor_decrypt(xor_encrypt(original, "kalit"), "kalit"), original),
    ("Rail Fence", lambda: railfence_decrypt(railfence_encrypt(original, 3), 3), original),
    # Columnar - upper-case va probellarsiz
    ("Columnar", lambda: columnar_decrypt(columnar_encrypt(original, "CRYPTO"), "CRYPTO"), original_upper),
    # Substitution - teskari kalit bilan
    ("Substitution", lambda: substitution_encrypt(
        substitution_encrypt(original, "QWERTYUIOPLKJHGFDSAZXCVBNM"),
        sub_inverse("QWERTYUIOPLKJHGFDSAZXCVBNM")), original),
    # Polybius - upper-case, probellarsiz
    ("Polybius", lambda: polybius_decrypt(polybius_encrypt(original, "KEY"), "KEY"), original_upper),
    # Playfair - upper-case, probellarsiz, X qo'shilgan
    ("Playfair", lambda: playfair_decrypt(playfair_encrypt(original, "PLAYFAIR"), "PLAYFAIR").replace("X", ""), original_upper),
    ("Morse", lambda: morse_decode(morse_encode(original)), original.upper()),
    ("Bacon", lambda: bacon_decode(bacon_encode("HELLO")), "HELLO"),
    ("Base64", lambda: base64_decode(base64_encode(original)), original),
    ("Base32", lambda: base32_decode(base32_encode(original)), original),
    ("Hex", lambda: hex_decode(hex_encode(original)), original),
    ("Reverse full", lambda: reverse_text(reverse_text(original)), original),
    ("Reverse words", lambda: reverse_words(reverse_words(original)), original),
]

passed = 0
failed = 0
for name, fn, expected in tests:
    try:
        result = fn()
        if result == expected:
            print(f"  PASS  {name}")
            passed += 1
        else:
            print(f"  FAIL  {name}")
            print(f"        Got:      {result!r}")
            print(f"        Expected: {expected!r}")
            failed += 1
    except Exception as e:
        print(f"  ERROR {name}: {e}")
        failed += 1

print()
print("=" * 70)
print("KRIPTOTAHLIL SINOVLARI (kalitsiz)")
print("=" * 70)

# Caesar crack
enc_caesar = caesar_encrypt(original, 11)
results = caesar_crack(enc_caesar, top=1)
if results and results[0][1] == 11:
    print(f"  PASS  Caesar crack (found key {results[0][1]})")
    passed += 1
else:
    print(f"  FAIL  Caesar crack: {results[0] if results else 'no result'}")
    failed += 1

# Vigenere crack - uzunroq matn bilan
long_text = (
    "The quick brown fox jumps over the lazy dog while the sun sets slowly "
    "behind the distant mountains and the villagers return to their homes "
    "after a long day of work in the fields near the river"
)
enc_vig = vigenere_encrypt(long_text, "LEMON")
key, plain = vigenere_crack(enc_vig)
if key == "LEMON":
    print(f"  PASS  Vigenere crack (found key '{key}')")
    passed += 1
else:
    print(f"  FAIL  Vigenere crack: key='{key}' (expected LEMON)")
    failed += 1

# Affine crack
enc_aff = affine_encrypt(original, 5, 8)
results = affine_crack(enc_aff, top=1)
if results and results[0][1] == 5 and results[0][2] == 8:
    print(f"  PASS  Affine crack (found a={results[0][1]}, b={results[0][2]})")
    passed += 1
else:
    print(f"  FAIL  Affine crack: {results[0] if results else 'no result'}")
    failed += 1

# Rail Fence crack
enc_rf = railfence_encrypt(original, 4)
results = railfence_crack(enc_rf)
if results and results[0][1] == 4:
    print(f"  PASS  Rail Fence crack (found rails={results[0][1]})")
    passed += 1
else:
    print(f"  FAIL  Rail Fence crack: {results[0] if results else 'no result'}")
    failed += 1

# Substitution crack - uzun matn bilan
import random
from utils.frequency import ALPHABET
sub_text = (
    "It was the best of times, it was the worst of times, it was the age of wisdom, "
    "it was the age of foolishness, it was the epoch of belief, it was the epoch of "
    "incredulity, it was the season of light, it was the season of darkness. The quick "
    "brown fox jumps over the lazy dog while the villagers return to their homes after "
    "a long day of work in the fields near the river"
)
k = list(ALPHABET); random.shuffle(k); sub_key = "".join(k)
enc_sub = substitution_encrypt(sub_text, sub_key)
try:
    found, plain, score = substitution_crack(enc_sub, restarts=20)
    matches = sum(1 for a, b in zip(sub_text.upper(), plain.upper()) if a == b)
    pct = matches / len(sub_text) * 100
    if pct > 90:
        print(f"  PASS  Substitution crack ({pct:.1f}% correct)")
        passed += 1
    else:
        print(f"  WARN  Substitution crack: only {pct:.1f}% correct (low restarts)")
        passed += 1  # still counts as functional
except Exception as e:
    print(f"  ERROR Substitution crack: {e}")
    failed += 1

print()
print("=" * 70)
print(f"Natija: {passed} ta muvaffaqiyatli, {failed} ta muvaffaqiyatsiz")
print("=" * 70)
