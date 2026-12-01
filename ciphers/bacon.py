"""Bacon shifri: harfni 5 ta A/B ketma-ketligi bilan yozadi.
A=0, B=1. Masalan, A = AAAAA, B = AAAAB, ..., Z = BBBAA.
Eslatma: asl Bacon'da I/J va U/V bir-biriga teng, bu yerda zamonaviy 26 harfli variant ishlatiladi."""


BACON_TABLE = {
    'A': 'AAAAA', 'B': 'AAAAB', 'C': 'AAABA', 'D': 'AAABB',
    'E': 'AABAA', 'F': 'AABAB', 'G': 'AABBA', 'H': 'AABBB',
    'I': 'ABAAA', 'J': 'ABAAB', 'K': 'ABABA', 'L': 'ABABB',
    'M': 'ABBAA', 'N': 'ABBAB', 'O': 'ABBBA', 'P': 'ABBBB',
    'Q': 'BAAAA', 'R': 'BAAAB', 'S': 'BAABA', 'T': 'BAABB',
    'U': 'BABAA', 'V': 'BABAB', 'W': 'BABBA', 'X': 'BABBB',
    'Y': 'BBAAA', 'Z': 'BBAAB',
}
BACON_REVERSE = {v: k for k, v in BACON_TABLE.items()}


def bacon_encode(text):
    """Harfni 5 ta A/B ko'rinishida yozadi."""
    out = []
    for ch in text.upper():
        if ch in BACON_TABLE:
            out.append(BACON_TABLE[ch])
    return "".join(out)


def bacon_decode(text):
    """A/B ketma-ketligini matnga aylantiradi."""
    # Faqat A va B larni olamiz
    cleaned = "".join(c.upper() for c in text if c.upper() in ('A', 'B'))
    if len(cleaned) % 5 != 0:
        raise ValueError("A/B belgilari soni 5 ga karrali bo'lishi kerak.")
    out = []
    for i in range(0, len(cleaned), 5):
        code = cleaned[i:i + 5]
        if code in BACON_REVERSE:
            out.append(BACON_REVERSE[code])
    return "".join(out)


if __name__ == "__main__":
    enc = bacon_encode("Hello World")
    print("Shifrlangan:", enc)
    print("Ochilgan:   ", bacon_decode(enc))
