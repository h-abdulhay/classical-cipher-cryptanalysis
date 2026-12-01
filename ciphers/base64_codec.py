"""Base64 kodeksi: matnni base64 ko'rinishida kodlaydi/ochadi."""


def base64_encode(text):
    """Matnni base64 ga aylantiradi."""
    import base64
    data = text.encode('utf-8')
    return base64.b64encode(data).decode('ascii')


def base64_decode(b64_text):
    """Base64 matnni ochadi."""
    import base64
    try:
        data = base64.b64decode(b64_text.encode('ascii'))
        return data.decode('utf-8')
    except UnicodeDecodeError:
        return data.decode('latin-1')
    except Exception as e:
        raise ValueError(f"Base64 ochishda xato: {e}")


def base32_encode(text):
    """Matnni base32 ga aylantiradi."""
    import base64
    data = text.encode('utf-8')
    return base64.b32encode(data).decode('ascii')


def base32_decode(b32_text):
    """Base32 matnni ochadi."""
    import base64
    try:
        data = base64.b32decode(b32_text.encode('ascii'))
        return data.decode('utf-8')
    except UnicodeDecodeError:
        return data.decode('latin-1')
    except Exception as e:
        raise ValueError(f"Base32 ochishda xato: {e}")


def hex_encode(text):
    """Matnni hex ko'rinishida yozadi."""
    return text.encode('utf-8').hex()


def hex_decode(hex_text):
    """Hex matnni ochadi."""
    try:
        data = bytes.fromhex(hex_text)
        return data.decode('utf-8')
    except UnicodeDecodeError:
        return data.decode('latin-1')
    except Exception as e:
        raise ValueError(f"Hex ochishda xato: {e}")


if __name__ == "__main__":
    s = "Hello World 123"
    print("Base64:", base64_encode(s), "->", base64_decode(base64_encode(s)))
    print("Base32:", base32_encode(s), "->", base32_decode(base32_encode(s)))
    print("Hex:   ", hex_encode(s), "->", hex_decode(hex_encode(s)))
