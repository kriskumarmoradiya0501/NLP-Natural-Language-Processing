# -*- coding: utf-8 -*-
"""
Created on Fri Aug  1 15:12:30 2025

@author: ADMIN
"""

'''
                    Count Vectorizer

    . Count Vectorizer means breaking down a sentene=ce or
    any text into words by performing preprocessing tastks 
    like converting all words to lowercase thus removing 
    special characters.

'''

list = ["My name is kriskumar ","My name is codder"]

import pandas as pd

df = pd.DataFrame({"name":list})

print(df)

from sklearn.feature_extraction.text import CountVectorizer

countVector = CountVectorizer()

new_data = countVector.fit_transform(df["name"])

print(new_data)

print(countVector.vocabulary_)

