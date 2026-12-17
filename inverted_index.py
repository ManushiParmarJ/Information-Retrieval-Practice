from collections import defaultdict

def build_inverted_index(tokenized_documents):

    inverted_index = defaultdict(list)

    for doc_id, tokens in tokenized_documents.items():

        # Prevent duplicate DocIDs
        unique_tokens = set(tokens)

        for token in unique_tokens:

            inverted_index[token].append(doc_id)

    for token in inverted_index:
       inverted_index[token].sort()
       return dict(inverted_index)

def search(word,inverted_index):

    word=word.lower()
    if word in inverted_index:
        return inverted_index[word]
    else:
        return "No word found"

