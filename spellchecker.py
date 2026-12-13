"""Swahili and Gusii spell-checker: tokenizer + vocabulary model + edit distance."""
import re
from collections import Counter

# Correct words. Add more words here.
SWAHILI_WORDS = """
mwalimu mwanafunzi vitabu daktari mgonjwa sindano machela muuguzi
wakili mshitakiwa mshukiwa
"""

GUSII_WORDS = """
tata omwana enyomba omonto omomura egeticha omarai
"""


# Component 1: tokenizer
def tokenize(text):
    return re.findall(r"[a-z']+", text.lower())


# Component 2: word-frequency model
def build_model(corpus):
    return Counter(tokenize(corpus))


def distance(a, b):
    """Levenshtein distance: fewest letters to add, remove or change."""
    previous = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        current = [i]
        for j, y in enumerate(b, 1):
            current.append(min(previous[j] + 1, current[j - 1] + 1,
                               previous[j - 1] + (x != y)))
        previous = current
    return previous[-1]


def suggest(word, model):
    """Closest known words, allowing at most 4 edits (2 for short words)."""
    limit = 4 if len(word) >= 5 else 2
    scores = {w: distance(word, w) for w in model}
    best = min(scores.values())
    if best > limit:
        return []
    return sorted((w for w in scores if scores[w] == best),
                  key=lambda w: (w[0] != word[0], -model[w], w))[:1]


def check(text, model):
    return {w: suggest(w, model) for w in tokenize(text) if w not in model}


if __name__ == "__main__":
    model = build_model(SWAHILI_WORDS + GUSII_WORDS)
    print("Andika neno au sentensi (bonyeza Enter bila kuandika ili kutoka).")
    while True:
        text = input("> ").strip()
        if not text:
            break
        errors = check(text, model)
        if not errors:
            print("  Hakuna makosa ya tahajia.")
        for word, options in errors.items():
            print(f"  {word} -> {', '.join(options) or 'hakuna pendekezo'}")
