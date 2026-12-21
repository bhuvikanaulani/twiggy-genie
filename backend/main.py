from fastapi import FastAPI

app = FastAPI(title="Twiggy Genie API")

@app.get("/api/health")
def health_check():
    return {"status": "ok"}