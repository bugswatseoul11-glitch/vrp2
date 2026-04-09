from fastapi import FastAPI

app = FastAPI()

@app.get("/{path:path}")
def root():
    return HTMLResponse(content="Hello!")

