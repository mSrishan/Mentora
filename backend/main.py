from fastapi import FastAPI

app = FastAPI(title="Online Learning Platform - Mentora")

@app.get("/")
async def root():
    return {"message": "Welcome to MENTORA - Your Online Learning Platform"}