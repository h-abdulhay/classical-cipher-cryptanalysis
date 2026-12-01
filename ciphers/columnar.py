"""Columnar transpozitsiya shifri.
Matnni kalit uzunligiga teng ustunlarga yozib, ustunlarni kalitdagi
harflar tartibida (alfavit bo'yicha) o'qiydi.
Kriptotahlil: barcha mumkin bo'lgan ustunlar sonini (2..N/4) sinab ko'rish.
Eslatma: transpozitsiya harf chastotasini o'zgartirmaydi,
shuning uchun word_score (so'zlar bali) ishlatiladi."""
from utils.scoring import word_score


def _key_order(key):
    """Kalitdagi harflarning saralash tartibini qaytaradi (raqamlar ro'yxati)."""
    key = key.upper()
    sorted_unique = sorted(set(key))
    order = []
    used = [False] * len(key)
    for ch in sorted_unique:
        for i, k in enumerate(key):
            if k == ch and not used[i]:
                order.append(i)
                used[i] = True
    return order


def columnar_encrypt(text, key):
    """Columnar transpozitsiya shifrlash."""
    key = "".join(c for c in key.upper() if c.isalpha())
    if not key:
        raise ValueError("Kalitda kamida bitta harf bo'lishi kerak.")
    ncols = len(key)
    # Matnni to'ldiramiz (bo'sh joylarni 'X' bilan)
    text = text.upper()
    text = "".join(c for c in text if c.isalpha())
    while len(text) % ncols != 0:
        text += "X"

    nrows = len(text) // ncols
    # Matnni qator-ustun shaklida yozamiz
    rows = [text[i * ncols:(i + 1) * ncols] for i in range(nrows)]

    # Ustunlarni kalit tartibida o'qiydi
    order = _key_order(key)
    out = []
    for col in order:
        for r in range(nrows):
            out.append(rows[r][col])
    return "".join(out)


def columnar_decrypt(text, key):
    """Columnar transpozitsiya ochish."""
    key = "".join(c for c in key.upper() if c.isalpha())
    if not key:
        raise ValueError("Kalitda kamida bitta harf bo'lishi kerak.")
    ncols = len(key)
    nrows = len(text) // ncols
    if len(text) % ncols != 0:
        raise ValueError("Matn uzunligi kalit uzunligiga karrali emas.")

    # Har bir ustunda nechta belgi borligini bilamiz (hammasi teng)
    order = _key_order(key)
    # Matnni ustunlarga ajratamiz
    columns = [""] * ncols
    idx = 0
    for col in order:
        columns[col] = text[idx:idx + nrows]
        idx += nrows
    # Qator-ustun shaklida tiklaymiz
    out = []
    for r in range(nrows):
        for c in range(ncols):
            out.append(columns[c][r])
    return "".join(out)


def columnar_crack(ciphertext, max_cols=None):
    """Barcha ustunlar sonini sinab ko'radi. Kalitsiz variant (faqat raqamli kalit bilan ishlaydi).
    Eslatma: to'liq aniq kalitni topish mumkin emas, lekin eng yaxshi ustun sonini topamiz.
    Transpozitsiya uchun word_score (so'zlar bali) ishlatiladi."""
    text = "".join(c for c in ciphertext.upper() if c.isalpha())
    n = len(text)
    if max_cols is None:
        max_cols = min(n // 4, 20)
    results = []
    for cols in range(2, max_cols + 1):
        if n % cols != 0:
            continue
        # Kalit sifatida A, B, C, ... sinab ko'ramiz (alifbo tartibida)
        try:
            key = "".join(chr(65 + i) for i in range(cols))
            plain = columnar_decrypt(text, key)
            score = word_score(plain)
            results.append((-score, cols, plain))
        except Exception:
            continue
    results.sort(key=lambda x: x[0])
    return results[:5]


if __name__ == "__main__":
    enc = columnar_encrypt("Hello World This Is A Test", "CRYPTO")
    print("Shifrlangan:", enc)
    print("Ochilgan:   ", columnar_decrypt(enc, "CRYPTO"))
