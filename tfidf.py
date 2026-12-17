def calculate_tfidf(raw_tf, idf):
   

    tfidf = {}

    for doc_id, terms in raw_tf.items():

        tfidf[doc_id] = {}

        for term, tf in terms.items():

            score = tf * idf.get(term, 0)

            tfidf[doc_id][term] = round(score, 3)

    return tfidf