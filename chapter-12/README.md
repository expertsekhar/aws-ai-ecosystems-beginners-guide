# Chapter 12 — Embeddings and vector search

Understand how text is converted into vectors and how similarity search supports semantic retrieval. The local example uses TF-IDF vectors to teach the workflow without requiring AWS credentials or a vector database.

- Example: [Local semantic retrieval](examples/local_vector_search.py)
- Lab: [Embeddings and retrieval](labs/lab-12-vector-search.md)
- Diagram: [Embedding retrieval flow](diagrams/embedding-retrieval.mmd)

For managed implementations, compare supported Bedrock embedding models and vector-store integrations in the current [Knowledge Bases documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html). Similarity scores are not proof of factual relevance; evaluate retrieval with representative queries.
