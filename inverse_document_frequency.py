import math

def calc_idf(inverted_index,total_document):
    idf={}
    for term,posting_list in inverted_index.items():
        df=len(posting_list)
        score=math.log10(total_document/df)
        idf[term]=round(score,3)
    return idf
