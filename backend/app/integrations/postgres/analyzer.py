import psycopg2


class PostgreSQLAnalyzer:

    @staticmethod
    def explain_query(
        host: str,
        port: int,
        database: str,
        username: str,
        password: str,
        query: str
    ):

        connection = psycopg2.connect(
            host=host,
            port=port,
            dbname=database,
            user=username,
            password=password
        )

        cursor = connection.cursor()

        cursor.execute(
            f"EXPLAIN ANALYZE {query}"
        )

        plan = cursor.fetchall()

        connection.close()

        return [
            row[0]
            for row in plan
        ]