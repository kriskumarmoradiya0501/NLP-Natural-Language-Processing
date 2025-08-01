# -*- coding: utf-8 -*-
"""
Created on Fri Aug  1 14:29:09 2025

@author: ADMIN
"""

'''

Lemmatization :
     .Lemmatization technique is like stemming.
     .The output we will get after lemmatization is called 'lemma'
     .After lemmatization , we will be getting a valid word that means the same thing.
     
     Studying                       Study
     Studies    Lemmatization       Study
     Study                          Study

'''
import nltk

from nltk.stem import WordNetLemmatizer

'''

    Re-download fresh WordNet files

'''
#nltk.download('wordnet')


wl = WordNetLemmatizer()
print(wl.lemmatize("mice"))

