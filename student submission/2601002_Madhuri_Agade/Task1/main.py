from fastapi import FastAPI
# from pydantic import BaseModel
app = FastAPI()

@app.get("/health")
def health():
    return {
        "message":"Everything is fine"
    }
