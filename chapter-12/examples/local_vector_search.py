"""Tiny local semantic retrieval demo using scikit-learn TF-IDF."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DOCUMENTS = [
    "Amazon Bedrock provides managed access to foundation models.",
    "A vector database stores embeddings and supports similarity search.",
    "IAM policies control access to AWS services and resources.",
    "Retrieval augmented generation supplies relevant source passages to a model.",
]

def main():
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(DOCUMENTS)
    query = input("Search query: ").strip()
    if not query:
        print("Enter a non-empty query."); return
    scores = cosine_similarity(vectorizer.transform([query]), matrix)[0]
    for index in scores.argsort()[::-1]:
        print(f"{scores[index]:.3f}  {DOCUMENTS[index]}")
    print("\nTeaching note: TF-IDF is lexical, not a neural embedding model.")
if __name__ == "__main__": main()
