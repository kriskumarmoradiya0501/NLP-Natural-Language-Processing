# -*- coding: utf-8 -*-
"""
Created on Fri Aug  1 15:40:33 2025

@author: ADMIN
"""

'''
                    Word Sense Disambiguation
    
    .Word sense disambiguation is an important
    method of NLP by which the meaning of a word is 
    detemined, which is used in a praticular context.
    
    .i can hear bass sound,
    .He likes to eat grilled bass.
    
'''
from nltk.wsd import lesk
from nltk.tokenize import word_tokenize

# First example
text1 = "The Sun is the star at the center of our solar system. It's a massive, luminous sphere of hot plasma, primarily composed of hydrogen and helium, that provides Earth with light and heat, making life possible. It is the source of energy for our solar system and the dominant object within it"

result1 = lesk(word_tokenize(text1), "Sun")
print(result1)
print(result1.definition())

# Second example
text2 = "For the computer device, both mice and mouses are considered acceptable plural forms, although mice is generally preferred and more common. This is an interesting example of how language adapts with the introduction of new technologies. Mice are small rodents that belong to the family Muridae, which also includes rats, according to A-Z Animals. The most well-known species is the house mouse (Mus musculus), which is found worldwideA computer mouse is a hand-held input device that allows users to interact with a computer's graphical user interface (GUI). It works by detecting two-dimensional motion relative to a surface, which is then translated into the movement of a pointer or cursor on the display screen. Typically, a mouse has at least two buttons: a primary (left) button for selecting and interacting, and a secondary (right) button for displaying contextual menus. Gaming mice often include additional programmable buttons.Mice are small rodents that belong to the family Muridae, which also includes rats, according to A-Z Animals. The most well-known species is the house mouse (Mus musculus), which is found worldwide"

result2 = lesk(word_tokenize(text2), "mice")
print(result2)
print(result2.definition())
