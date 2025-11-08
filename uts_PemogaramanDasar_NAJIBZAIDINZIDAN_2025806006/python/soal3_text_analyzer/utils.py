import string

def is_vowel(ch):
    return ch.lower() in "aiueo"

def count_vowel_consonant(text):
    vowel = sum(1 for ch in text if is_vowel(ch))
    consonant = sum(1 for ch in text if ch.isalpha() and not is_vowel(ch))
    return vowel, consonant

def word_frequency(words):
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return freq