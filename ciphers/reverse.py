"""Reverse (teskari) shifri: matnni teskari tartibda yozadi."""


def reverse_text(text):
    """Matnni teskari tartibda qaytaradi."""
    return text[::-1]


def reverse_words(text):
    """So'zlarni teskari tartibda qaytaradi, har so'z o'zicha qoladi."""
    return " ".join(text.split()[::-1])


def reverse_each_word(text):
    """Har so'zni alohida teskariga aylantiradi."""
    return " ".join(w[::-1] for w in text.split())


if __name__ == "__main__":
    s = "Hello World This Is A Test"
    print("To'liq teskari:", reverse_text(s))
    print("So'zlar teskari:", reverse_words(s))
    print("Har so'z teskari:", reverse_each_word(s))
