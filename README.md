
# TidalFlow

A simple byte-level Byte Pair Encoding (BBPE) tokenizer written in Python.

## Installation

```bash
pip install tidalflow
```

## Usage

```python
import tidal

text = "Hello TidalFlow!"

tidal.train(text, num_merges=10)

tokens = tidal.encode(text)

decoded = tidal.decode(tokens)

print(tokens)
print(decoded)
```

## Features

- Byte-level tokenization
- Byte Pair Encoding
- Trainable merge operations
- Encoding and decoding
- Vocabulary access

## License

MIT
