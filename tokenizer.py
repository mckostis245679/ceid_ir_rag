import re

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "for", "if",
    "in", "into", "is", "it", "no", "not", "of", "on", "or", "such",
    "that", "the", "their", "then", "there", "these", "they", "this",
    "to", "was", "will", "with",
}

def tokenize(text):
    words = re.findall(r"[a-z0-9]+", text.lower())

    tokens = []
    for word in words:
        if word not in STOP_WORDS:
            tokens.append(word)
    return tokens

if __name__ == "__main__":
    print(tokenize("What are the effects of calcium on the physical properties of mucus from CF patients?"))
    print(tokenize("Calcium and calcium transport"))
    print(tokenize("Non-CF patient's sweat: 5.6%"))
