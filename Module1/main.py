from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def hello():
    return "Hello World"

@app.get("/about")
def about():
    return "Hello from about page"

@app.get("/Noob")
def Noob():
    return "Hello From Noob" 