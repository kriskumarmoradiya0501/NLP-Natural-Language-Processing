import nltk
from nltk.tokenize import word_tokenize

from nltk import pos_tag


# for tokenize or seperate the words nltk's tokenize (word_tokenize) is used.
text = "A paragraph is a distinct unit of writing, typically composed of multiple sentences, that focuses on a single idea or topic."

tokens = word_tokenize(text)

print("Word Tokens:", tokens)






# for gettting tag of every word you need to use pos_tag function for that you need to download this thing
# nltk.download('averaged_perceptron_tagger_eng')
tag = pos_tag(tokens)

print("\n\n\n",tag)





# Text pre-processing techniques
'''
Lowercasing 
Remove Html Tags
Remove URLs
Removing Punctuation
Chat word treatment
Spelling Correction
Tokenization
Stop word removal
N-Grams
Stemming
Word Sense Disambulation
Count Vectorizer
Lemmatiztion
TF-IDF vectorizer
Hashing Vectorizer
'''

'''
Tokenization : 
    
. Tokenization is used in natural language processing to split
paragraphs and sentences into smaller units that can be
more easily assigned meaning.

. The first step of the NLP process is gathering the data (a
sentence) and breaking it into understandable parts (words).
'''


