from fastapi import FastAPI
from sqlalchemy import text
from app.api.roles import router as role_router
from app.db.session import engine
from app.api.users import (
    router as user_router
)
from app.api.auth import (
    router as auth_router
)
from app.api.databases import (
    router as database_router
)
from app.api.backups import (
    router as backup_router
)
from app.scheduler.scheduler import (
    start_scheduler
)
from app.api.query_analysis import (
    router as query_analysis_router
)
from app.api.audit_logs import (
    router as audit_logs_router
)
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Enterprise Database Administration Platform"
)

app.include_router(
    role_router
)

app.include_router(
    user_router
)

app.include_router(auth_router)
app.include_router(
    database_router
)
app.include_router(
    backup_router
)
app.include_router(
    query_analysis_router
)
app.include_router(
    audit_logs_router
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup_event():

    start_scheduler()

@app.get("/")
def root():
    return {
        "status": "running",
        "service": "EDAP"
    }

@app.get("/db-test")
def db_test():

    with engine.connect() as conn:

        result = conn.execute(
            text("SELECT current_database();")
        )

        return {
            "database": result.scalar()
        }