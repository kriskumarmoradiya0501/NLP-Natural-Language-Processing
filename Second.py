# -*- coding: utf-8 -*-
"""
Created on Thu Jul 31 17:45:43 2025

@author: ADMIN
"""

import nltk
from nltk.tokenize import word_tokenize,sent_tokenize


text = "Natural Language Processing (NLP) is a field of artificial intelligence focused on enabling computers to understand, interpret, and generate human language. It combines computer science, artificial intelligence, and linguistics to bridge the gap between human communication and machine processing. Essentially, NLP allows computers to understand and interact with the way humans naturally speak and write. "

print(text)


sent = sent_tokenize(text)

print("\n\n\n",sent)

for i in sent:
    print("\n\n",i)
    
'''
Stop words removal : 

    . The words which are generally filtered out
before processing a natural language are
called stop words.

    . These are actually the most common words
in any language (like articles, prepositions,
pronouns, conjunctions, etc ) and does not
add much information to the text. Examples
of a few stop words in English are "the", "a",
"an", "so", "what".

Stop Words Removal
'''

'''
You need to import this package to identify stop words from the paragraphs.
'''
# nltk.download('stopwords')
from nltk.corpus import stopwords

stop = stopwords.words("english")

print("\n\n",stop)



'''
For make a lisr of all type of signs form content you need to perform this...
'''

from string import punctuation



'''
for returnning the one new list of tokenized word without stoping words
'''

print(list(punctuation))

tokens = word_tokenize(text)


stop_word = list(punctuation)+stop

for i in tokens :
    if i not in stop_word:
        print(i)





