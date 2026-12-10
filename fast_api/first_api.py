from fastapi import FastAPI
app=FastAPI()

@app.get("/")
def home():
    return {"Message ":"Hello, Himanshu "}

@app.get("/hello/{name}")
def hello(name:str):
    return {"message":f"Hello {name}"}

@app.get("/add/{a}/{b}")
def sum(a:int,b:int):
    return a+b

@app.get("/square")
def square(n:float):
    return n*n
