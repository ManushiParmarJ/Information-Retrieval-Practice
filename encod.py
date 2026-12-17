# pip install sentence-transformers rank-bm25 numpy

import numpy as np
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer, CrossEncoder, util


# -----------------------------
# 1) Example knowledge base
# -----------------------------
documents = [
    {
        "id": "1",
        "title": "famous Psychedelic song",
        "text": "“Let It Happen,” “Mind Mischief,” “Feels Like We Only Go Backwards,” “Apocalypse Dreams,” “Alter Ego,” and “Elephant.”"
    },
    {
        "id": "2",
        "title": "Album of tame impala",
        "text": "Tame Impalas most famous albums are Currents, Lonerism, The Slow Rush, and Innerspeaker."
    },
    {
        "id": "3",
        "title": "Frank Ocean",
        "text": "American singer-songwriter known for his introspective lyrics, experimental R&B, and influential albums like Channel Orange and Blonde."
    },
    {
        "id": "4",
        "title": "fyodor dosvoskesty",
        "text": "A novelist whose works deeply explored human psychology, morality, faith, suffering, and existentialism."
    },
    {
        "id": "5",
        "title": "Master stoicism",
        "text": "first step is to control your emotions and learn to observe your thoughts"
    },
]

query = "Let it happen comes under which category of song?"


# -----------------------------
# 2) Sparse retrieval
#    Good for exact terms, IDs, codes, names
# -----------------------------
tokenized_corpus = [doc["text"].lower().split() for doc in documents]
bm25 = BM25Okapi(tokenized_corpus)

tokenized_query = query.lower().split()
bm25_scores = bm25.get_scores(tokenized_query)

top_sparse_idx = np.argsort(bm25_scores)[::-1][:3]
print("\nSparse retrieval top results:")
for idx in top_sparse_idx:
    print(f"- {documents[idx]['id']} | score={bm25_scores[idx]:.3f} | {documents[idx]['title']}")


# -----------------------------
# 3) Dense retrieval with a bi-encoder
#    Good for semantic matching
# -----------------------------
bi_encoder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

doc_texts = [doc["title"] + " " + doc["text"] for doc in documents]
doc_embeddings = bi_encoder.encode(doc_texts, convert_to_tensor=True, normalize_embeddings=True)

query_embedding = bi_encoder.encode(query, convert_to_tensor=True, normalize_embeddings=True)

dense_scores = util.cos_sim(query_embedding, doc_embeddings)[0].cpu().numpy()
top_dense_idx = np.argsort(dense_scores)[::-1][:3]

print("\nDense retrieval top results:")
for idx in top_dense_idx:
    print(f"- {documents[idx]['id']} | score={dense_scores[idx]:.3f} | {documents[idx]['title']}")


# -----------------------------
# 4) Cross-encoder reranking
#    Good for final ranking, slower but more accurate
# -----------------------------
cross_encoder = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

# Take a small candidate set from dense retrieval
candidate_docs = [documents[i] for i in top_dense_idx]
pairs = [(query, doc["title"] + " " + doc["text"]) for doc in candidate_docs]

rerank_scores = cross_encoder.predict(pairs)
reranked = sorted(zip(candidate_docs, rerank_scores), key=lambda x: x[1], reverse=True)

print("\nCross-encoder reranked results:")
for doc, score in reranked:
    print(f"- {doc['id']} | score={score:.3f} | {doc['title']}")


# -----------------------------
# 5) Hybrid retrieval example
#    Merge sparse + dense candidates, then rerank
# -----------------------------
sparse_candidates = set(top_sparse_idx.tolist())
dense_candidates = set(top_dense_idx.tolist())
merged_candidate_idxs = list(sparse_candidates | dense_candidates)

merged_candidates = [documents[i] for i in merged_candidate_idxs]
merged_pairs = [(query, doc["title"] + " " + doc["text"]) for doc in merged_candidates]
merged_scores = cross_encoder.predict(merged_pairs)

final_ranked = sorted(zip(merged_candidates, merged_scores), key=lambda x: x[1], reverse=True)

print("\nHybrid final ranking:")
for doc, score in final_ranked:
    print(f"- {doc['id']} | score={score:.3f} | {doc['title']}")