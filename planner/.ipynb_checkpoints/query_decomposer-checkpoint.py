def decompose_query(query):

    subqueries = {
        "postgres": None,
        "mongo": None,
        "duckdb": None
    }

    if "pg." in query:
        subqueries["postgres"] = query.replace("pg.", "")

    if "mongo." in query:
        subqueries["mongo"] = query

    if "duck." in query:
        subqueries["duckdb"] = query.replace("duck.", "")

    return subqueries