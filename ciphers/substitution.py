import math
import os
import random
import sys

from utils.frequency import ALPHABET, ENGLISH_FREQ
from utils.scoring import clean_text


def _resource(name):
    """Fayl yo'li (oddiy ishga tushirishda ham, PyInstaller .exe ichida ham ishlaydi)."""
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    return os.path.join(base, "utils", name)


def _load_quadgrams():
    table = {}
    with open(_resource("quadgrams.txt"), "r") as f:
        total = int(f.readline())
        for line in f:
            quad, count = line.split()
            table[quad] = math.log10(int(count) / total)
    floor = math.log10(0.01 / total)
    return table, floor


QUAD, FLOOR = _load_quadgrams()


def quad_score(text):
    """Quadgram bali (4 harfli bo'laklar). Ball katta (0 ga yaqin) = tabiiyroq."""
    get = QUAD.get
    return sum(get(text[i:i + 4], FLOOR) for i in range(len(text) - 3))


def apply_key(text, key):
    """key[i] = ochiq alifbo ALPHABET[i] ga mos shifr harfi."""
    table = {key[i]: ALPHABET[i] for i in range(26)}
    return "".join(table[c] for c in text)


def initial_key(text):
    """Chastota bo'yicha boshlang'ich taxmin (eng ko'p harf -> E, ...)."""
    by_eng = sorted(ALPHABET, key=lambda c: -ENGLISH_FREQ[c])
    by_text = sorted(ALPHABET, key=lambda c: -text.count(c))
    mapping = dict(zip(by_eng, by_text))
    return "".join(mapping[p] for p in ALPHABET)


def _climb(text, key, rng, max_stale=1500):
    score = quad_score(apply_key(text, key))
    stale = 0
    while stale < max_stale:
        i, j = rng.sample(range(26), 2)
        key[i], key[j] = key[j], key[i]
        new = quad_score(apply_key(text, key))
        if new > score:
            score, stale = new, 0
        else:
            key[i], key[j] = key[j], key[i]
            stale += 1
    return score


def substitution_crack(ciphertext, restarts=60, seed=None):
    """Hill climbing + quadgram bali.
    Qaytaradi: (kalit, ochilgan_matn, ball). Kalit = ochiq alifbo ABC..Z ga mos shifr harflari."""
    rng = random.Random(seed)
    text = clean_text(ciphertext)
    if len(text) < 50:
        raise ValueError("Matn juda qisqa (kamida 50-100 harf kerak).")

    best_key, best_score = None, float("-inf")
    for r in range(restarts):
        if r == 0:
            key = list(initial_key(text))
        else:
            key = list(ALPHABET)
            rng.shuffle(key)
        score = _climb(text, key, rng)
        if score > best_score:
            best_key, best_score = "".join(key), score

    table = {best_key[i]: ALPHABET[i] for i in range(26)}
    out = []
    for ch in ciphertext:
        if ch.upper() in table:
            p = table[ch.upper()]
            out.append(p if ch.isupper() else p.lower())
        else:
            out.append(ch)
    return best_key, "".join(out), best_score


def substitution_encrypt(text, key):
    """key: ochiq alifbo ABC..Z ga mos 26 ta shifr harfi."""
    table = {ALPHABET[i]: key[i] for i in range(26)}
    out = []
    for ch in text:
        if ch.upper() in table:
            c = table[ch.upper()]
            out.append(c if ch.isupper() else c.lower())
        else:
            out.append(ch)
    return "".join(out)
