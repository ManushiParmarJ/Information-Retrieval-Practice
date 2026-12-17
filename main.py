from pathlib import Path
from boolean_search import or_search, and_search, not_search
from tokenizer import tokenize
from inverted_index import build_inverted_index,search
from merge_algorithm import intersect
from query_parser import process_query
from term_frequency import calculate_raw_tf,calc_norm_tf,calc_log_tf
from document_frequency import calculate_df
from inverse_document_frequency import calc_idf
from tfidf import calculate_tfidf
from ranker import rank_documents
from document_length import calculate_avg_length,calculate_document_length
from bm25 import bm25_idf,bm25_tf

DATA_DIR = Path("data")

documents = {}

# Load documents
for file in DATA_DIR.glob("*.txt"):

    with open(file, "r", encoding="utf-8") as f:

        documents[file.stem] = f.read()

# Tokenize
tokenized_documents = {}

for doc_id, text in documents.items():

    tokenized_documents[doc_id] = tokenize(text)

# print("=" * 60)
# print("TOKENIZED DOCUMENTS")
# print("=" * 60)

# for doc_id, tokens in tokenized_documents.items():
#     print(f"{doc_id}: {tokens}")

# Build Inverted Index
inverted_index = build_inverted_index(tokenized_documents)

print("\n")
print("=" * 60)
print("INVERTED INDEX")
print("=" * 60)

for word in sorted(inverted_index):
    print(f"{word:<15} -> {inverted_index[word]}")

# wox=input(str("enter a word to search: "))
# print( search(wox, inverted_index))

# print("Ai and healthcare:", and_search("ai", "healthcare", inverted_index))
# print(" machine and learning:", and_search("machine", "learning", inverted_index))

# t1=input(str("enter 1st word : "))
# t2=input(str("enter 2nd word :"))
# print(not_search(t1, t2, inverted_index, documents.keys()))

# x = inverted_index["machine"]

# y = inverted_index["learning"]

# print("Intersection of 'machine' and 'learning':", intersect(x, y))


# while True:
#     query=input("\n Enter a query or type exit : ")
#     if query.lower()=="exit":
#         break
#     else:

#          result=process_query(query,inverted_index)
#          print("Matching Results:",result)


tf = calculate_raw_tf(tokenized_documents)

# for doc_id,words in tf.items():
#     print(f"\n{doc_id}")
#     for word,frequency in words.items():
#         print(f"{word:<15} : {frequency}")







# query = input(str("enter smth: "))
# print("=" * 50)
# print(f"Documents containing '{query}'")
# print("=" * 50)
# for doc_id, words in tf.items():

#     if query in words:

#         print(f"{doc_id} -> TF = {words[query]}")


# normalized_tf = calc_norm_tf(tokenized_documents)

# print("="*60)
# print("NORMALIZED TF")
# print("="*60)

# for doc, words in normalized_tf.items():

#     print(f"\n{doc}")

#     for word, score in words.items():

#         print(f"{word:<15} : {score}")


# log_tf = calc_log_tf(tokenized_documents)

# print("="*60)
# print("logarithmic TF")
# print("="*60)

# for doc, words in log_tf.items():

#     print(f"\n{doc}")

#     for word, score in words.items():

#         print(f"{word:<15} : {score}")



df = calculate_df(inverted_index)

print("=" * 60)
print("DOCUMENT FREQUENCY")
print("=" * 60)

for term, frequency in sorted(df.items()):
    print(f"{term:<15} : {frequency}")


total_documents = len(documents)

idf = calc_idf(inverted_index, total_documents)

print("+" * 60)
print("INVERSE DOCUMENT FREQUENCY")
print("+" * 60)

for term, score in sorted(idf.items()):

    print(f"{term:<15} : {score}")


tfidf = calculate_tfidf(tf, idf)

print("=" * 60)
print("TF-IDF")
print("=" * 60)

for doc_id, terms in tfidf.items():

    print(f"\n{doc_id}")

    for term, score in sorted(terms.items()):

        print(f"{term:<15} : {score}")



# while True:
#     query = input(str("Enter search term: "))
#     if query.lower=="exit":
#         break
#     else:
#         results = rank_documents(query, tfidf)
#         print("\nRanking")
#         for doc, score in results:
#             print(f"{doc:<10} Score = {score}")


doc_length=calculate_document_length(tokenized_documents)

avgdl=calculate_avg_length(doc_length)

print("M"*50)
print("DOCUMENT LENGTHS")
print("M"*50)

for doc,length in doc_length.items():
    print(doc,length)
print("\n Avg Length",avgdl)



for tf in [1, 2, 5, 10, 20, 50, 100]:
    print(f"TF={tf:<3} BM25_TF={bm25_tf(tf):.3f}")