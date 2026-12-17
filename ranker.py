def rank_documents(query, tfidf):

    query = query.lower()

    scores = []

    for doc_id, terms in tfidf.items():

        score = terms.get(query, 0)

        if score > 0:
            scores.append((doc_id, score))

    scores.sort(key=lambda x: x[1], reverse=True)

    return scores