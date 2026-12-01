"""Rail Fence (rel mashi) transpozitsiya shifri.
Matnni 'rails' ta qatorga zig-zag tarzda yozib, keyin qatorma-qator o'qiydi.
Kriptotahlil: barcha mumkin bo'lgan qatorlar sonini (2..N/2) sinab ko'rish.
Eslatma: transpozitsiya shifrlari harf chastotasini o'zgartirmaydi,
shuning uchun chi-kvadrat emas, so'zlashuv bali (word_score) ishlatiladi."""
from utils.scoring import word_score


def railfence_encrypt(text, rails):
    """Rail Fence shifrlash."""
    if rails < 2:
        raise ValueError("Qatorlar soni kamida 2 bo'lishi kerak.")
    # Har bir qatorga tegishli belgilarni yig'amiz
    fence = [[] for _ in range(rails)]
    rail = 0
    direction = 1
    for ch in text:
        fence[rail].append(ch)
        if rail == 0:
            direction = 1
        elif rail == rails - 1:
            direction = -1
        rail += direction
    return "".join("".join(row) for row in fence)


def railfence_decrypt(text, rails):
    """Rail Fence ochish."""
    if rails < 2:
        raise ValueError("Qatorlar soni kamida 2 bo'lishi kerak.")
    # Har bir qatorda nechta belgi borligini hisoblaymiz
    pattern = []
    rail = 0
    direction = 1
    for i in range(len(text)):
        pattern.append(rail)
        if rail == 0:
            direction = 1
        elif rail == rails - 1:
            direction = -1
        rail += direction
    counts = [pattern.count(r) for r in range(rails)]
    # Har bir qator uchun belgilarni ajratamiz
    rows = []
    idx = 0
    for r in range(rails):
        rows.append(list(text[idx:idx + counts[r]]))
        idx += counts[r]
    # Zig-zag bo'yicha tiklaymiz
    out = []
    pos = [0] * rails
    for p in pattern:
        out.append(rows[p][pos[p]])
        pos[p] += 1
    return "".join(out)


def railfence_crack(ciphertext, max_rails=None):
    """Barcha qatorlar sonini sinab, eng yaxshi natijani qaytaradi.
    Transpozitsiya uchun word_score (so'zlar bali) ishlatiladi, chunki
    harf chastotasi o'zgarmaydi."""
    text = ciphertext
    n = len(text)
    if max_rails is None:
        max_rails = min(n // 2, 20)
    results = []
    for rails in range(2, max_rails + 1):
        try:
            plain = railfence_decrypt(text, rails)
            score = word_score(plain)
            # word_score da katta = yaxshi, lekin biz sort qilib eng kichikni
            # olganimiz uchun (-score) ishlatamiz
            results.append((-score, rails, plain))
        except Exception:
            continue
    results.sort(key=lambda x: x[0])
    return results[:5]


if __name__ == "__main__":
    enc = railfence_encrypt("Hello World This Is A Test", 3)
    print("Shifrlangan:", enc)
    print("Ochilgan:   ", railfence_decrypt(enc, 3))
    print("Crack:")
    for score, rails, p in railfence_crack(enc):
        print(f"  rails={rails} ball={score:.2f}: {p}")
