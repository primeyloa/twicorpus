# twicorpus

Twi (Akan) word lists and corpora for NLP, in the style of `nltk.corpus`.

## Installation

```bash
pip install twicorpus
```

## Usage

```python
from twicorpus import words

all_words = words.words()      # list[str]
raw_text = words.raw()         # full text, newline-separated
```

## Data sources and attribution

Word data is derived from:

- GhanaNLP Community, *Twi Words Speech-Text Parallel Dataset* (2025).
  https://huggingface.co/datasets/michsethowusu/twi-words-speech-text-parallel
- WAXAL: A Large-Scale Multilingual African Language Speech Corpus (Google Research, 2026), Akan subset.
  Licensed CC-BY-4.0.
  https://research.google/blog/waxal-a-large-scale-open-resource-for-african-language-speech-technology/

See `NOTICE` for full attribution details.

## License

Code: MIT. Derived word data: see `NOTICE` for source licensing (CC-BY-4.0 components).

## Contributing

Corrections and additional Twi vocabulary are welcome — open a pull request or an issue.
