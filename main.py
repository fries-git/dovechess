import chess
from fastapi import *
from fastapi.responses import *
import uvicorn
import asyncio
from tinydb import TinyDB, Query

userdb = TinyDB("users.json")

app = FastAPI()

apiversion = "v1"

@app.get("/")
async def home():
    return(apiversion)

@app.post("/register")
async def register(request: Request):
    data = await request.json()

    username = data.get("username")
    password = data.get("password")
    identifier = data.get("identifier")

@app.post("/login")
async def login(request: Request):
    data = await request.json()

    username = data.get("username")
    password = data.get("password")

@app.get("/docs")
async def docs(request: Request):
    

@app.get("/favicon.ico")
async def favicon():
    return FileResponse("dovechess.ico")

if __name__ == "__main__":
    uvicorn.run(app,host="0.0.0.0",port=8000)