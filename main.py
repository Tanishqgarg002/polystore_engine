from planner.query_decomposer import decompose_query
from executor.postgres_executor import execute_postgres
from executor.mongo_executor import execute_mongo
from executor.duckdb_executor import execute_duckdb
from merger.result_merger import merge_results

def run_query(query):

    subqueries = decompose_query(query)

    pg_result = None
    mongo_result = None

    if subqueries["postgres"]:
        print("Running PostgreSQL query")
        pg_result = execute_postgres(subqueries["postgres"])

    if subqueries["mongo"]:
        print("Running MongoDB query")
        mongo_result = execute_mongo("orders")

    if pg_result is not None and mongo_result is not None:

        final = merge_results(pg_result, mongo_result, "customer_id")

        print("\nFinal Result:")
        print(final)

    else:
        print("Single source query result")
        print(pg_result or mongo_result)


if __name__ == "__main__":

    query = """
    SELECT *
    FROM pg.customers
    JOIN mongo.orders
    ON customers.customer_id = orders.customer_id
    """

    run_query(query)