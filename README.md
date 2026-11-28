# Byte-Pair Encoding (BPE) Tokenizer

A small, dependency-free implementation of the **Byte-Pair Encoding** subword
tokenization algorithm — the same family of tokenizer used by models like
GPT-2. It learns its tokens from data rather than relying on a fixed word list.

## What it does

BPE sits between character-level and word-level tokenization:

- **Character-level** → tiny vocabulary, but very long sequences.
- **Word-level** → meaningful tokens, but a huge vocabulary and no way to handle
  unseen words.

BPE gets the best of both by **learning** its vocabulary: it starts from single
characters and repeatedly **merges the most frequent adjacent pair** into a new
token. Common sequences (like `th`, `the`, `ing`) become single tokens, while
rare words can still be spelled out from smaller pieces.

The `BPETokenizer` class:

1. **Initializes** a character-level vocabulary, prefixing each word with a `_`
   marker so the start of a word is distinguishable.
2. **Trains** by greedily merging the most frequent adjacent pair, over and
   over, recording the ordered list of merges it learns.
3. **Tokenizes** new words and sentences by replaying those learned merges.

## Requirements

Python 3 only — it uses just the standard library (`re`, `collections`). There
is nothing to install.

## Run

> Note: running the script directly trains the tokenizer but does **not** print
> anything by default, so use one of the interactive options below to see the
> result.

**Interactive (recommended).** Run the script and drop into a Python prompt with
the trained `tokenizer` already available:

```bash
python -i byte_pair_encoding.py
```

Then explore it:

```python
>>> tokenizer.merges                                  # the learned merges, in order
>>> tokenizer.tokenize_word("quick")                  # tokenize a single word
>>> tokenizer.tokenize_sentence("the lazy dog")       # tokenize a sentence
>>> tokenizer.vocab                                   # final merged vocabulary
```

**One-liner.** Train and print a tokenization without editing anything:

```bash
python -c "from byte_pair_encoding import BPETokenizer; t=BPETokenizer(50, 'the quick brown fox jumps over the lazy dog.'.split()); print('MERGES:', t.merges); print('TOKENS:', t.tokenize_sentence('the dog was lazy but still quick'))"
```

**Plain run.** Executes the example in the `__main__` block (add a `print(...)`
to see its output):

```bash
python byte_pair_encoding.py
```

## How to use it in your own code

```python
from byte_pair_encoding import BPETokenizer

corpus = "the quick brown fox jumps over the lazy dog.".split()
tokenizer = BPETokenizer(vocab_size=50, word_list=corpus)   # trains on creation

print(tokenizer.tokenize_sentence("the dog was lazy but still quick"))
```

## Tests

```bash
python -m unittest
```

The tests use only the standard library. They check that the class works when
imported, that each training word ends up as a single token, and that unseen
characters become `<UNK>`.

## Methods at a glance

| Method | What it does |
|--------|--------------|
| `initialize_vocabulary` | Builds the starting character-level vocabulary (with the `_` word-start marker) and the set of known characters |
| `train` | Repeatedly finds and merges the most frequent adjacent pair until none remain, saving each merge |
| `get_pair_counts` | Counts every adjacent token pair across the vocabulary, weighted by word frequency |
| `merge_pair` | Applies a single merge across all words, fusing one pair into a new token |
| `tokenize_word` | Tokenizes one word by replaying the learned merges (unknown characters become `<UNK>`) |
| `tokenize_sentence` | Tokenizes each word in a sentence, returning a list of token lists |
