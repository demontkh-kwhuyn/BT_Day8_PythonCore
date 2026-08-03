from fastapi import FastAPI
from app.database import engine, Base
from app.api.v1.routers.book import router as book_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management System")

app.include_router(book_router)