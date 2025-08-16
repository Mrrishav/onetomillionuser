from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from auth import router as auth_router
import socket

app = FastAPI()

# @app.get("/")
# def read_root():
#     return {"message": "Welcome to the FastAPI application!"}

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the FastAPI application!",
        "container": socket.gethostname()  # to identify which replica responded
    }


app.include_router(auth_router, prefix="")
