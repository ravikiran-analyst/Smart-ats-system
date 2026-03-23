import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import string


def clean_text(text):

    # lowercase
    text = text.lower()

    # tokenize
    words = word_tokenize(text)

    # stopwords
    stop_words = set(stopwords.words('english'))

    cleaned_words = []

    for word in words:
        if word not in stop_words and word not in string.punctuation:
            cleaned_words.append(word)

    return " ".join(cleaned_words)