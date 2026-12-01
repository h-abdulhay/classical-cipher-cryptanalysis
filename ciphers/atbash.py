def atbash(text):
    """Atbash: A<->Z, B<->Y... Shifrlash va ochish bir xil amal."""
    result = []
    for ch in text:
        if ch.isalpha() and ch.isascii():
            base = ord('A') if ch.isupper() else ord('a')
            result.append(chr(base + 25 - (ord(ch) - base)))
        else:
            result.append(ch)
    return "".join(result)
