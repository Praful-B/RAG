"""
NOTE : encoder already preprocesses words doing this manually degrades performance so dont do this

from rag.temp.data import load_data

import nltk

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

nltk.download("punkt")
nltk.download("stopwords")
nltk.download("punkt_tab")

text = load_data("bee")
text = text.lower()
tokens = word_tokenize(text)
stop_words = set(stopwords.words('english'))
filtered_words = [
    word for word in tokens if word.lower() not in stop_words and word.isalpha()
]
stemmer = PorterStemmer()
stemmed_words = [
    stemmer.stem(word) for word in filtered_words
]

print(stemmed_words)

"""