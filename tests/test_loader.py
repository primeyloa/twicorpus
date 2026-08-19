# tests/test_loader.py
from twicorpus import words, stopwords

def test_words_nonempty():
    assert len(words.words()) > 0

def test_no_duplicates():
    w = words.words()
    assert len(w) == len(set(w))

def test_stopwords_subset_reasonable():
    assert len(stopwords.words()) < len(words.words())