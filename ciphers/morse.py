"""Morse kodi: harf va raqamlarni nuqta-chiziq ko'rinishida yozadi."""


MORSE_CODE = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
    'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
    'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
    'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--',
    '4': '....-', '5': '.....', '6': '-....', '7': '--...',
    '8': '---..', '9': '----.',
    '.': '.-.-.-', ',': '--..--', '?': '..--..', '!': '-.-.--',
    ':': '---...', ';': '-.-.-.', '=': '-...-', '+': '.-.-.',
    '-': '-....-', '_': '..--.-', '"': '.-..-.', '/': '-..-.',
    '@': '.--.-.', '(': '-.--.', ')': '-.--.-',
}

MORSE_REVERSE = {v: k for k, v in MORSE_CODE.items()}


def morse_encode(text):
    """Matnni Morse kodiga aylantiradi. So'zlar '/' bilan ajratiladi."""
    out = []
    for word in text.split():
        word_code = []
        for ch in word.upper():
            if ch in MORSE_CODE:
                word_code.append(MORSE_CODE[ch])
        out.append(" ".join(word_code))
    return " / ".join(out)


def morse_decode(morse_text):
    """Morse kodini matnga aylantiradi."""
    words = morse_text.split(" / ")
    out = []
    for word in words:
        chars = []
        for code in word.split():
            code = code.strip()
            if code in MORSE_REVERSE:
                chars.append(MORSE_REVERSE[code])
        out.append("".join(chars))
    return " ".join(out)


if __name__ == "__main__":
    enc = morse_encode("Hello World 123")
    print("Shifrlangan:", enc)
    print("Ochilgan:   ", morse_decode(enc))
