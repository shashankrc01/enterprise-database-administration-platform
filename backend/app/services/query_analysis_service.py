from sqlalchemy.orm import Session
from app.services.audit_log_service import (
    AuditLogService
)
from app.models.database_registry import (
    DatabaseRegistry
)

from app.integrations.postgres.analyzer import (
    PostgreSQLAnalyzer
)
from app.utils.query_parser import (
    QueryParser
)

class QueryAnalysisService:

    @staticmethod
    def analyze_query(
        db: Session,
        database_id: int,
        query: str
    ):

        database = (
            db.query(DatabaseRegistry)
            .filter(
                DatabaseRegistry.id
                == database_id
            )
            .first()
        )

        if not database:

            return None

        plan = (
            PostgreSQLAnalyzer
            .explain_query(
                host=database.host,
                port=database.port,
                database=database.db_name,
                username=database.username,
                password=database.encrypted_password,
                query=query
            )
        )

        scan_type = "Unknown"

        for line in plan:

            if "Index Scan" in line:

                scan_type = "Index Scan"

                break

            if "Seq Scan" in line:

                scan_type = "Sequential Scan"

                break

        execution_time = "Unknown"

        for line in plan:

            if "Execution Time" in line:

                execution_time = (
                    line.replace(
                        "Execution Time:",
                        ""
                    ).strip()
                )

                break

        recommendation = (
            "No recommendation"
        )

        if scan_type == "Sequential Scan":

            table_name = None
            column_name = None

            if scan_type == "Sequential Scan":

                table_name, column_name = (
                    QueryParser
                    .extract_table_and_column(
                        query
                    )
                )

                if (
                    table_name
                    and
                    column_name
                ):

                    recommendation = (
                        f"CREATE INDEX "
                        f"idx_{table_name}_{column_name} "
                        f"ON "
                        f"{table_name}"
                        f"({column_name});"
                    )

                else:

                    recommendation = (
                        "Consider adding an index"
                    )

            else:

                recommendation = (
                    "Query is already optimized"
                )

        elif scan_type == "Index Scan":

            recommendation = (
                "Query is already optimized"
            )

        
        AuditLogService.log_action(
            db,
            username="system",
            action="QUERY_ANALYSIS",
            details=query[:100]
        )

        return {
            "database": database.db_name,
            "scan_type": scan_type,
            "execution_time": execution_time,
            "recommendation": recommendation,
            "plan": plan
        }