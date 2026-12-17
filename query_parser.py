from merge_algorithm import intersect,union,difference

def parse_query(query):
    return query.strip().split()

# query="Machine and AI"
# print(parse_query(query))


def process_query(query, inverted_index):

    tokens = parse_query(query)

    if len(tokens) != 3:
        return "Invalid Query"

    term1 = tokens[0].lower()
    operator = tokens[1].upper()
    term2 = tokens[2].lower()

    posting1 = inverted_index.get(term1, [])
    posting2 = inverted_index.get(term2, [])

    if operator == "AND":
        return intersect(posting1, posting2)

    elif operator == "OR":
        return union(posting1, posting2)

    elif operator == "NOT":
        return difference(posting1, posting2)

    else:
        return "Unknown Operator"