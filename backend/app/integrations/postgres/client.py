import psycopg2


class PostgreSQLClient:

    @staticmethod
    def test_connection(
        host: str,
        port: int,
        database: str,
        username: str,
        password: str
    ):

        connection = None

        try:

            connection = psycopg2.connect(
                host=host,
                port=port,
                dbname=database,
                user=username,
                password=password
            )

            cursor = connection.cursor()

            cursor.execute(
                "SELECT 1;"
            )

            cursor.fetchone()

            return True

        except Exception:

            return False

        finally:

            if connection:

                connection.close()
    @staticmethod
    def get_metrics(
        host: str,
        port: int,
        database: str,
        username: str,
        password: str
    ):

        connection = None

        try:

            connection = psycopg2.connect(
                host=host,
                port=port,
                dbname=database,
                user=username,
                password=password
            )

            cursor = connection.cursor()

            cursor.execute(
                "SELECT version();"
            )

            version = cursor.fetchone()[0]

            cursor.execute(
                """
                SELECT
                pg_database_size(current_database());
                """
            )

            size_bytes = cursor.fetchone()[0]

            cursor.execute(
                """
                SELECT count(*)
                FROM pg_stat_activity;
                """
            )

            active_connections = (
                cursor.fetchone()[0]
            )

            cursor.execute(
                """
                SELECT count(*)
                FROM information_schema.tables
                WHERE table_schema='public';
                """
            )

            table_count = (
                cursor.fetchone()[0]
            )

            return {
                "version": version,
                "database_size_mb":
                    round(
                        size_bytes / 1024 / 1024,
                        2
                    ),
                "active_connections":
                    active_connections,
                "table_count":
                    table_count
            }

        finally:

            if connection:

                connection.close()