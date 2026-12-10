from fastapi import FastAPI

app = FastAPI(title="Robinhood Clone API")


@app.get("/health")
def health():
    return {"status": "ok"}