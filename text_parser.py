import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
from itertools import combinations

nltk.download('punkt')
nltk.download('stopwords')

STOPWORDS = set(stopwords.words('english'))

def extract_entities(text):
    """Extract key entities from text."""
    sentences = sent_tokenize(text)
    entities = set()
    for sent in sentences:
        words = [w.lower() for w in word_tokenize(sent) if w.isalpha() and w.lower() not in STOPWORDS]
        entities.update(words)
    return list(entities)

def extract_relationships(entities):
    """Generate simple pairwise relationships for graph edges."""
    return list(combinations(entities, 2))
