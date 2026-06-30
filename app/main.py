from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Estate AI Backend is running"}