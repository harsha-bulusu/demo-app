from fastapi import FastAPI

app = FastAPI()

@app.get("/v1/hello")
def hello():
    return "hello"