from itertools import product

from utils.frequency import ALPHABET
from utils.scoring import chi_squared, clean_text, word_score


def vigenere_encrypt(text, key):
    key = clean_text(key)
    result, i = [], 0
    for ch in text:
        if ch.isalpha() and ch.isascii():
            base = ord('A') if ch.isupper() else ord('a')
            shift = ord(key[i % len(key)]) - ord('A')
            result.append(chr((ord(ch) - base + shift) % 26 + base))
            i += 1
        else:
            result.append(ch)
    return "".join(result)


def vigenere_decrypt(text, key):
    key = clean_text(key)
    inverse = "".join(chr((26 - (ord(k) - 65)) % 26 + 65) for k in key)
    return vigenere_encrypt(text, inverse)


def index_of_coincidence(text):
    """Fridman indeksi. Ingliz tili ~0.066, tasodifiy matn ~0.038."""
    n = len(text)
    if n < 2:
        return 0.0
    total = sum(text.count(c) * (text.count(c) - 1) for c in ALPHABET)
    return total / (n * (n - 1))


def find_key_length(ciphertext, max_len=16):
    """Kalit uzunligini topadi: qaysi uzunlikda ustunlar ingliz tiliga eng yaqin."""
    text = clean_text(ciphertext)
    best = []
    for length in range(1, max_len + 1):
        columns = [text[i::length] for i in range(length)]
        avg_ic = sum(index_of_coincidence(c) for c in columns) / length
        best.append((avg_ic, length))
    top_ic = max(ic for ic, _ in best)
    for ic, length in best:
        if ic >= top_ic - 0.008:
            return length
    return 1


def column_candidates(column, count=3):
    """Ustun uchun eng yaxshi 'count' ta siljishni qaytaradi."""
    scored = []
    for shift in range(26):
        decoded = "".join(chr((ord(c) - 65 - shift) % 26 + 65) for c in column)
        scored.append((chi_squared(decoded), shift))
    scored.sort()
    return [shift for _, shift in scored[:count]]


def vigenere_crack(ciphertext, max_len=16):
    """Qaytaradi: (topilgan_kalit, ochilgan_matn)"""
    text = clean_text(ciphertext)
    # Qisqa matnda juda uzun kalit topilmasligi uchun cheklaymiz
    max_len = max(1, min(max_len, len(text) // 8))
    length = find_key_length(ciphertext, max_len)

    candidates = [column_candidates(text[i::length]) for i in range(length)]

    best_key, best_score = None, -1
    for combo in product(*candidates):
        key = "".join(chr(s + 65) for s in combo)
        score = word_score(vigenere_decrypt(text, key))
        if score > best_score:
            best_key, best_score = key, score

    return best_key, vigenere_decrypt(ciphertext, best_key)
