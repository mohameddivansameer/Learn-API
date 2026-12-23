from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI application!"}
@app.get("/item")

def show_item():
    return {"item":"This is an endpoint"}