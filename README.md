# TidalFlow 🌊

A lightweight Byte Pair Encoding (BPE) tokenizer built from scratch in Python.

## Installation

```bash
pip install TidalFlow
```

## Import

```python
import tidal
```

## Documentation

### 1. `train(text, num_merges=100)`

Trains the tokenizer on the provided text using BPE.

```python
tidal.train("Hello world! This is TidalFlow.", num_merges=10)

# Trained tokenizer
```

### 2. `encode(text)`

Converts text into a list of token IDs.

```python
tokens = tidal.encode("Hello world! This is TidalFlow.")

print(tokens)

# Output: [265, 108, 100, 33, 257, 104, 258, 32, 258, 257, 105, 100, 97, 108, 70, 256, 119, 46]
```

### 3. `decode(tokens)`

Converts token IDs back into readable text.

```python
tokens = tidal.encode("Hello world! This is TidalFlow.")

print(tidal.decode(tokens))

# Output: Hello world! This is TidalFlow.
```

### 4. `tokenize(text)`

Splits text into individual tokens and returns them as strings.

```python
print(tidal.tokenize("Hello world!"))

# Output: ['Hello wor', 'l', 'd', '!']
```

### 5. `get_merges()`

Returns the dictionary containing all learned BPE merge rules.

```python
print(tidal.get_merges())

# Output: {256: (108, 111), 257: (32, 84), 258: (105, 115), ...}
```

### 6. `get_vocab()`

Returns the complete vocabulary dictionary.

```python
print(tidal.get_vocab())

# Output: {0: b'\x00', 1: b'\x01', 2: b'\x02', ...}
```

### 7. `get_vocab_size()`

Returns the total number of tokens in the vocabulary.

```python
print(tidal.get_vocab_size())

# Output: 266
```

## Features

- Byte-level tokenization.
- BPE training from scratch.
- Text encoding and decoding.
- Vocabulary and merge-rule access.
- Pure Python implementation.
- No external dependencies.

## License

MIT License.
