# ner_tagging_schemes.py

tokens = [
    "Jane",
    "Villanueva",
    "of",
    "United",
    "Airlines",
    "Holding",
    "discussed",
    "the",
    "Chicago",
    "route"
]

# Entities defined as (start_index, end_index_exclusive, label)
# Jane Villanueva -> PERSON (indices 0–2)
# United Airlines Holding -> ORG (indices 3–6)
# Chicago -> LOC (indices 8–9)
entities = [
    (0, 2, "PER"),   # [0, 2) -> tokens[0], tokens[1]
    (3, 6, "ORG"),   # [3, 6) -> tokens[3], tokens[4], tokens[5]
    (8, 9, "LOC")    # [8, 9) -> tokens[8]
]


def make_io_tags(tokens, entities):
    tags = ["O"] * len(tokens)
    for start, end, label in entities:
        for i in range(start, end):
            tags[i] = f"I-{label}"
    return tags


def make_bio_tags(tokens, entities):
    tags = ["O"] * len(tokens)
    for start, end, label in entities:
        for i in range(start, end):
            if i == start:
                tags[i] = f"B-{label}"
            else:
                tags[i] = f"I-{label}"
    return tags


def make_bioes_tags(tokens, entities):
    tags = ["O"] * len(tokens)
    for start, end, label in entities:
        length = end - start
        if length == 1:
            # Single-token entity
            tags[start] = f"S-{label}"
        else:
            for i in range(start, end):
                if i == start:
                    tags[i] = f"B-{label}"
                elif i == end - 1:
                    tags[i] = f"E-{label}"
                else:
                    tags[i] = f"I-{label}"
    return tags


io_tags = make_io_tags(tokens, entities)
bio_tags = make_bio_tags(tokens, entities)
bioes_tags = make_bioes_tags(tokens, entities)

print("Tokens: ", tokens)
print("IO:     ", io_tags)
print("BIO:    ", bio_tags)
print("BIOES:  ", bioes_tags)

# Optional: print in CoNLL-style format
print("\nCoNLL-style (BIO):")
for tok, tag in zip(tokens, bio_tags):
    print(f"{tok}\t{tag}")
