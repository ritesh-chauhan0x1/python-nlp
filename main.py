# Python NLP Example
import spacy
nlp = spacy.load('en_core_web_sm')
doc = nlp('This is a sentence.')
for token in doc:
    print(token.text, token.pos_)
