from pydantic import BaseModel


class QueryAnalysisRequest(
    BaseModel
):

    query: str


class QueryAnalysisResponse(
    BaseModel
):

    database: str

    scan_type: str

    execution_time: str

    recommendation: str

    plan: list[str]