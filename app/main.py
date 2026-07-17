from fastapi import FastAPI
from app.api.routes import router
from app.api.retrieval import router as retrieval_router
from app.api.search import router as search_router
from app.api.selection import router as selection_router
from app.api.generate import router as generate_router
from app.api.staleness import router as staleness_router

app = FastAPI(
    title="CT200 Assignment"
)

app.include_router(router)
app.include_router(retrieval_router)
app.include_router(search_router)
app.include_router(selection_router)
app.include_router(generate_router)
app.include_router(staleness_router)