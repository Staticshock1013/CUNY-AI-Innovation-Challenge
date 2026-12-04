from fastapi import FastAPI

app = FastAPI(title="CUNY AI Service")

@app.get("/health")
def health():
    return {"status": "ok"}
