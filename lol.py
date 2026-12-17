SYNONYMS =  {
    "SLA": ["SLA", "Service Level Agreement"],
    "KYC": ["KYC", "Know Your Customer"],
    "HR": ["HR", "Human Resources"],
}


def expand_query(query: str):
    query_lower = query.lower()

    expanded_queries = [query]

    for keyword, alternatives in SYNONYMS.items():
        if keyword in query_lower:
            expanded_queries.extend(alternatives)

    return list(set(expanded_queries))


query = "compensation"

results = expand_query(query)

print(results)



# print("hahaa")