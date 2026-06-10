from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def get_something():
    return {"message": "Key working "}



