from .loader import CorpusReader

words = CorpusReader("words.txt")
stopwords = CorpusReader("stopwords.txt")
proverbs = CorpusReader("proverbs.txt")

__all__ = ["words", "stopwords", "proverbs"]
__version__ = "0.1.0"