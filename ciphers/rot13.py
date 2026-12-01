"""ROT13 shifri: harfni 13 ga suraydi. Shifrlash va ochish bir xil amal."""


def rot13(text):
    """ROT13: harflarni 13 ga suraydi. Shifrlash ham, ochish ham shu funksiya."""
    result = []
    for ch in text:
        if 'A' <= ch <= 'Z':
            result.append(chr((ord(ch) - ord('A') + 13) % 26 + ord('A')))
        elif 'a' <= ch <= 'z':
            result.append(chr((ord(ch) - ord('a') + 13) % 26 + ord('a')))
        else:
            result.append(ch)
    return "".join(result)


# Sinov
if __name__ == "__main__":
    s = "Hello World 123"
    e = rot13(s)
    print("Shifrlangan:", e)
    print("Ochilgan:   ", rot13(e))
