from fastapi import FastAPI
from app.api.api_router import router

app = FastAPI(
    title="Emotional Attachment Photobooth API"
)

app.include_router(router)

@app.get("/")
def root():
    return {"status": "API is running"}
