import re


class QueryParser:

    @staticmethod
    def extract_table_and_column(
        query: str
    ):

        query = query.strip()

        pattern = (
            r"FROM\s+(\w+)\s+"
            r"WHERE\s+(\w+)"
        )

        match = re.search(
            pattern,
            query,
            re.IGNORECASE
        )

        if not match:

            return None, None

        return (
            match.group(1),
            match.group(2)
        )