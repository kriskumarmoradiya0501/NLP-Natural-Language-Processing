# -*- coding: utf-8 -*-
"""
Created on Fri Aug  1 14:14:28 2025

@author: ADMIN
"""

'''
            Stemming & Lemmatization

Stemming : 
    Stemming is a technique use to extract the base from
    of thewords by removing affixes from them

Example :
    
    changing      ->      chang
    changed       ->      chang
    change        ->      chnag


Various stemming algorithms:
    
                    Stem()
                    
Porterstemmer   Regexpstemmer   snowballstemmer     launcaterstemmer    

'''

from nltk.stem import LancasterStemmer,RegexpStemmer,PorterStemmer,SnowballStemmer

Lancaster = LancasterStemmer()
Regexp = RegexpStemmer('ing')
Porter = PorterStemmer()
snowball = SnowballStemmer('english')


print(Lancaster.stem("changing"))
print(Regexp.stem("changing"))
print(Porter.stem("changing"))
print(snowball.stem("changing"))


