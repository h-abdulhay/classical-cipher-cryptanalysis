"""ROT47 shifri: ASCII 33-126 belgilarini 47 ga suraydi."""


def rot47(text):
    """ROT47: barcha chop etiladigan ASCII belgilarni 47 ga suraydi."""
    result = []
    for ch in text:
        code = ord(ch)
        if 33 <= code <= 126:
            result.append(chr(33 + (code - 33 + 47) % 94))
        else:
            result.append(ch)
    return "".join(result)


# Sinov
if __name__ == "__main__":
    s = "Hello World 123"
    e = rot47(s)
    print("Shifrlangan:", e)
    print("Ochilgan:   ", rot47(e))
