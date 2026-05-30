from fastapi import FastAPI

app = FastAPI(title="jani-render-probe")


@app.get("/")
def root():
    return {"status": "ok", "service": "jani-render-probe"}


@app.get("/health")
def health():
    return {"ok": True}
