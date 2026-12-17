def calculate_df(inverted_index):
    df={}
    for term,posting_list in inverted_index.items():
        df[term]=len(posting_list)
    return df