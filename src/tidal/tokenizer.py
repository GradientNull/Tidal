from collections import Counter


merges = {}
vocab = {i: bytes([i]) for i in range(256)}


def merge(most_common, tokens, new_token_value):
    i = 0
    results = []

    while i < len(tokens):
        if (
            i < len(tokens) - 1
            and (tokens[i], tokens[i + 1]) == most_common
        ):
            results.append(new_token_value)
            i += 2
        else:
            results.append(tokens[i])
            i += 1

    return results


def train(text, num_merges=100):
    global merges, vocab

    merges = {}
    vocab = {i: bytes([i]) for i in range(256)}

    tokens = list(text.encode("utf-8"))
    new_token_value = 256

    for _ in range(num_merges):
        pairs = []

        for i in range(len(tokens) - 1):
            pairs.append((tokens[i], tokens[i + 1]))

        pairs_count = Counter(pairs)

        if not pairs_count:
            break

        most_common = pairs_count.most_common(1)[0][0]

        tokens = merge(
            most_common,
            tokens,
            new_token_value
        )

        merges[new_token_value] = most_common

        vocab[new_token_value] = (
            vocab[most_common[0]] + vocab[most_common[1]]
        )

        new_token_value += 1

    return tokens


def encode(text):
    tokens = list(text.encode("utf-8"))

    for value, pair in merges.items():
        tokens = merge(pair, tokens, value)

    return tokens


def decode(tokens):
    tokens = list(tokens)

    while any(token > 255 for token in tokens):
        for i in range(len(tokens)):
            if tokens[i] < 256:
                continue

            tokens[i:i + 1] = merges[tokens[i]]

    return bytes(tokens).decode("utf-8", errors="replace")


def tokenize(text):
    tokens = encode(text)

    return [
        vocab[token].decode("utf-8", errors="replace")
        for token in tokens
    ]


def get_merges():
    return merges


def get_vocab():
    return vocab


def get_vocab_size():
    return len(vocab)

def creator():
    return "Aarush Singh"
