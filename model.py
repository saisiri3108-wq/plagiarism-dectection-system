from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer, util

# TF-IDF (basic)
def compute_similarity(documents):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(documents)
    return cosine_similarity(vectors)

# Load deep learning model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Semantic similarity (BERT)
def semantic_similarity(documents):
    embeddings = model.encode(documents)
    sim = util.cos_sim(embeddings, embeddings)
    return sim.cpu().numpy()

# Sentence-level matching
def get_semantic_matches(doc1, doc2, threshold=0.6):
    sentences1 = [s.strip() for s in doc1.split('.') if s.strip()]
    sentences2 = [s.strip() for s in doc2.split('.') if s.strip()]

    emb1 = model.encode(sentences1)
    emb2 = model.encode(sentences2)

    matches = []

    for i, s1 in enumerate(sentences1):
        for j, s2 in enumerate(sentences2):
            score = util.cos_sim(emb1[i], emb2[j]).item()
            if score > threshold:
                matches.append((s1, s2, score))

    return matches