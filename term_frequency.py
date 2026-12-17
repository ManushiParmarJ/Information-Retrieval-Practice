from collections import Counter
import math

def calculate_raw_tf(tokenized_documents):
    tf={}
    for doc_id,tokens in tokenized_documents.items():
        tf[doc_id]= dict(Counter(tokens))
    return tf

def calc_norm_tf(tokenized_documents):
    norm_tf={}
    for doc_id,tokens in tokenized_documents.items():
        total_words=len(tokens)
        counts=Counter(tokens)

        norm_tf[doc_id]={}

        for word,count in counts.items():
            norm_tf[doc_id][word]=round(count/total_words,3)
    return norm_tf

def calc_log_tf(tokenized_documents):
    log_tf={}
    for doc_id,tokens in tokenized_documents.items():
        
        counts=Counter(tokens)

        log_tf[doc_id]={}

        for word,count in counts.items():
            score= 1+ math.log10(count)
            log_tf[doc_id][word]=round(score,3)
    return log_tf