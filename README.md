## Installation

```bash
pip install TidalFlow
```

## Import

```python
import tidal
```

# TidalFlow 🌊

A lightweight Byte Pair Encoding (BPE) tokenizer built from scratch in Python.

## Documentation

### 1. `train(text, num_merges=100)`

Trains the tokenizer on the provided text using BPE.

```python
tidal.train("Hello world! Hello Python.", num_merges=100)

# Output: Trained tokenizer
```

### 2. `encode(text)`

Converts text into a list of token IDs.

```python
tokens = tidal.encode("Hello world!")

print(tokens)

# Output: [72, 101, 108, ...]
```

### 3. `decode(tokens)`

Converts token IDs back into readable text.

```python
tokens = tidal.encode("Hello world!")
print(tidal.decode(tokens))

# Output: Hello world!
```

### 4. `tokenize(text)`

Splits text into individual tokens and returns them as strings.

```python
print(tidal.tokenize("Hello world!"))

# Output: ['Hel', 'lo', ' world', '!']
```

### 5. `get_merges()`

Returns the dictionary containing all learned BPE merge rules.

```python
print(tidal.get_merges())

# Output: {256: (101, 108), 257: (108, 108), ...}
```

### 6. `get_vocab()`

Returns the complete vocabulary dictionary.

```python
print(tidal.get_vocab())

# Output: {0: b'\x00', 1: b'\x01', ...}
```

### 7. `get_vocab_size()`

Returns the total number of tokens in the vocabulary.

```python
print(tidal.get_vocab_size())

# Output: 356
```

## Features

- Byte-level tokenization.
- BPE training from scratch.
- Text encoding and decoding.
- Vocabulary and merge-rule access.
- Pure Python implementation.

## License

MIT License.
