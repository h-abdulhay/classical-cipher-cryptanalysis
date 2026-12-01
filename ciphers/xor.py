"""XOR shifri: matn va kalitni belgi-belgi XOR qiladi.
Eslatma: XOR shifri har qanday bayt bilan ishlaydi, faqat harflar emas."""
import base64


def _xor_bytes(data, key):
    """Bayt ketma-ketligini kalit bilan XOR qiladi."""
    if not key:
        raise ValueError("Kalit bo'sh bo'lishi mumkin emas.")
    return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))


def xor_encrypt(text, key):
    """Matnni kalit bilan XOR qiladi, natija base64 ko'rinishida qaytaradi."""
    if not key:
        raise ValueError("Kalit bo'sh bo'lishi mumkin emas.")
    data = text.encode('utf-8')
    key_bytes = key.encode('utf-8')
    xored = _xor_bytes(data, key_bytes)
    return base64.b64encode(xored).decode('ascii')


def xor_decrypt(b64_text, key):
    """Base64 matnni ochadi va kalit bilan XOR qiladi."""
    if not key:
        raise ValueError("Kalit bo'sh bo'lishi mumkin emas.")
    try:
        data = base64.b64decode(b64_text.encode('ascii'))
    except Exception:
        raise ValueError("Kiritilgan matn to'g'ri base64 emas.")
    key_bytes = key.encode('utf-8')
    plain = _xor_bytes(data, key_bytes)
    try:
        return plain.decode('utf-8')
    except UnicodeDecodeError:
        return plain.decode('latin-1')


if __name__ == "__main__":
    enc = xor_encrypt("Salom dunyo! Hello 123", "kalit")
    print("Shifrlangan (base64):", enc)
    print("Ochilgan:", xor_decrypt(enc, "kalit"))
