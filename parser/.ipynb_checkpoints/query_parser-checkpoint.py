import sqlparse

def parse_query(query):

    parsed = sqlparse.parse(query)[0]
    tokens = [token.value for token in parsed.tokens if not token.is_whitespace]

    return tokens