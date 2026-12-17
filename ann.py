import faiss

documents = [
 "Hotel expenses can be reimbursed up to ₹10,000 per night",
 "Employees must submit hotel receipts",
 "The maximum reimbursement for international hotels is $200 per night",
 "Travel expenses require manager approval",
 "Employees can claim meals during business travel"
]

from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(documents)

# print(embeddings.shape)

dimension=embeddings.shape[1]

index=faiss.IndexFlatL2(dimension)
index.add(embeddings)

query="What is the maximum reimbursement amount for hotel expenses?"

query_emb=model.encode([query])

k = 3

distances, indices = index.search(query_emb, k)
for i, distance in zip(indices[0], distances[0]):
    print(f"{distance:.3f} | {documents[i]}")