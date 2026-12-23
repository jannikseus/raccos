from fastapi import FastAPI

app = FastAPI(title="RaccOS AI Service")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
