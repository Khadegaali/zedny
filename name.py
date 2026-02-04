from fastapi import FastAPI
app=FastAPI(title="hello khadega")
@app.get("/hello")
def hello_user(name: str):
    return {"message":f"hello,{name}!"}