def and_search(term1,term2,inverted_index):
    posting1=set(inverted_index.get(term1.lower(),[]))
    posting2=set(inverted_index.get(term2.lower(),[]))

    return sorted(posting1 & posting2)



def or_search(term1,term2,inverted_index):
    posting1=set(inverted_index.get(term1.lower(),[]))
    posting2=set(inverted_index.get(term2.lower(),[]))

    return sorted(posting1 | posting2)



def not_search(term1, term2, inverted_index, all_docs):

    posting1 = set(inverted_index.get(term1.lower(), []))
    posting2 = set(inverted_index.get(term2.lower(), []))

    return sorted(posting1 - posting2)