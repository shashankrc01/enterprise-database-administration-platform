from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.db.dependencies import get_db

from app.api.dependencies import (
    get_current_user
)

from app.models.user import User

from app.schemas.query_analysis import (
    QueryAnalysisRequest,
    QueryAnalysisResponse
)

from app.services.query_analysis_service import (
    QueryAnalysisService
)

router = APIRouter(
    prefix="/query-analysis",
    tags=["Query Analysis"]
)


@router.post(
    "/{database_id}",
    response_model=QueryAnalysisResponse
)
def analyze_query(
    database_id: int,
    request: QueryAnalysisRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    result = (
        QueryAnalysisService
        .analyze_query(
            db,
            database_id,
            request.query
        )
    )

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Database not found"
        )

    return result