from utils.frequency import ENGLISH_FREQ, ALPHABET


def clean_text(text):
    """Faqat harflarni qoldiradi va katta harfga o'tkazadi."""
    return "".join(ch for ch in text.upper() if ch in ALPHABET)


def chi_squared(text):
    """Matn chastotasini ingliz tili bilan solishtiradi. Ball kichik = tabiiyroq."""
    text = clean_text(text)
    n = len(text)
    if n == 0:
        return float("inf")

    score = 0.0
    for letter in ALPHABET:
        observed = text.count(letter)
        expected = ENGLISH_FREQ[letter] / 100 * n
        score += (observed - expected) ** 2 / expected
    return score


COMMON_WORDS = [
    "THE", "AND", "THAT", "HAVE", "FOR", "NOT", "WITH", "YOU", "THIS",
    "BUT", "HIS", "FROM", "THEY", "SAY", "HER", "SHE", "WILL", "ONE",
    "ALL", "WOULD", "THERE", "THEIR", "WHAT", "OUT", "ABOUT", "WHO",
    "WHEN", "MAKE", "CAN", "LIKE", "TIME", "JUST", "HIM", "KNOW",
    "TAKE", "INTO", "YEAR", "YOUR", "SOME", "COULD", "THEM", "OVER",
    "THAN", "THEN", "NOW", "ONLY", "COME", "ITS", "LONG", "DAY",
    "WORK", "WERE", "WHILE", "AFTER", "NEAR", "RETURN", "WHICH", "WITH",
    "MAN", "WORLD", "PEOPLE", "BECAUSE", "BEING", "OTHER", "FIRST",
    "LAST", "MUST", "NEW", "OLD", "SEE", "SEEM", "WAY", "WANT",
    "BACK", "HOME", "RIVER", "FIELDS", "MOUNTAINS", "VILLAGE", "SUN",
]


def word_score(text):
    """Matnda qancha tez uchraydigan so'z borligini sanaydi. Ball katta = tabiiyroq."""
    text = clean_text(text)
    return sum(text.count(w) * len(w) for w in COMMON_WORDS)


def looks_like_text(text, threshold=80.0):
    """Matn ingliz tiliga o'xshayotganini true/false qaytaradi."""
    return chi_squared(text) < threshold
