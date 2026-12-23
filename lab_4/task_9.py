from string import punctuation


def word_frequency(text: str) -> dict:
    counts = {}
    for token in text.lower().split():
        word = token.strip(punctuation + "«»„“”‘’—–…")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts
