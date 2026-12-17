def calculate_document_length(tokenized_documents):
        length={}
        for doc_id,tokens in tokenized_documents.items():
                length[doc_id]=len(tokens)
        return length

def calculate_avg_length(documents_length):
        total=sum(documents_length.values())
        return total/len(documents_length)