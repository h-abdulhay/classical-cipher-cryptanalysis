"""Playfair shifri: 5x5 kvadratda harf juftliklarini shifrlaydi.
J I ga teng qilinadi. Qoidalar:
- Bir qatordagi harflar: o'ngga siljitiladi
- Bir ustundagi harflar: pastga siljitiladi
- Boshqa: har biri o'z qatoridagi boshqasi ustuniga o'tadi
"""
from utils.frequency import ALPHABET


def _build_square(key):
    """5x5 Polybius kvadratini quradi (J I ga aylanadi)."""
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
    return chars


def _find_pos(square, ch):
    idx = square.index(ch)
    return idx // 5, idx % 5


def _prepare_text(text):
    """Matnni Playfair uchun tayyorlash: J->I, probel/alomatlar olib tashlanadi,
juftlikdagi bir xil harflar orasiga X qo'yiladi."""
    text = text.upper()
    text = "".join(c for c in text if c in ALPHABET)
    text = text.replace('J', 'I')
    out = []
    i = 0
    while i < len(text):
        a = text[i]
        if i + 1 < len(text):
            b = text[i + 1]
            if a == b:
                out.append(a + 'X')
                i += 1
            else:
                out.append(a + b)
                i += 2
        else:
            out.append(a + 'X')
            i += 1
    return out


def playfair_encrypt(text, key):
    """Playfair shifrlash."""
    square = _build_square(key)
    pairs = _prepare_text(text)
    out = []
    for a, b in pairs:
        r1, c1 = _find_pos(square, a)
        r2, c2 = _find_pos(square, b)
        if r1 == r2:
            out.append(square[r1 * 5 + (c1 + 1) % 5])
            out.append(square[r2 * 5 + (c2 + 1) % 5])
        elif c1 == c2:
            out.append(square[((r1 + 1) % 5) * 5 + c1])
            out.append(square[((r2 + 1) % 5) * 5 + c2])
        else:
            out.append(square[r1 * 5 + c2])
            out.append(square[r2 * 5 + c1])
    return "".join(out)


def playfair_decrypt(text, key):
    """Playfair ochish."""
    square = _build_square(key)
    text = "".join(c for c in text.upper() if c in ALPHABET)
    if len(text) % 2 != 0:
        text += 'X'
    out = []
    for i in range(0, len(text), 2):
        a, b = text[i], text[i + 1]
        r1, c1 = _find_pos(square, a)
        r2, c2 = _find_pos(square, b)
        if r1 == r2:
            out.append(square[r1 * 5 + (c1 - 1) % 5])
            out.append(square[r2 * 5 + (c2 - 1) % 5])
        elif c1 == c2:
            out.append(square[((r1 - 1) % 5) * 5 + c1])
            out.append(square[((r2 - 1) % 5) * 5 + c2])
        else:
            out.append(square[r1 * 5 + c2])
            out.append(square[r2 * 5 + c1])
    return "".join(out)


if __name__ == "__main__":
    enc = playfair_encrypt("Hello World This Is A Test", "PLAYFAIR")
    print("Shifrlangan:", enc)
    print("Ochilgan:   ", playfair_decrypt(enc, "PLAYFAIR"))
