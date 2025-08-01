# -*- coding: utf-8 -*-
"""

@author: ADMIN
"""

'''

                        N-Grams
    - N-Grams are continuos  squences of words or
      symbols or token in a documents. in technical terms,
      
    - They can be defined as the neighboring squrnces of items in documenrt,
    
N-gram Langueage Model

    .I am a person who is positive about every aspect of life.
    .There are many things i like to do, to see, and to experience.
    
'''

text = "While technically am these create multiline string am literals, Python ignores am them if they are am not assigned to a variable or used in an expression, effectively making them function as comments. This is the most widely accepted and idiomatic way to write multiline comments or docstrings in Python.i am krishmoradiya i am 18 years old i study in changa i am from surat i am doing codding right now i am passioned about my work. i am krish, i am krish, i am krish, i am krish"

from nltk.tokenize import word_tokenize

words = word_tokenize(text)

print(words)

from nltk.collocations import BigramCollocationFinder,TrigramCollocationFinder,ngrams

Bigram = BigramCollocationFinder.from_words(words)

print(Bigram.ngram_fd)

print("\n\n\n")

Trigram = TrigramCollocationFinder.from_words(words)

n = ngrams(words, 3)

print(Trigram.ngram_fd)

for i in n:
    print(i)











