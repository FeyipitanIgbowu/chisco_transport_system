from fastapi import FastAPI

from transport_system.router import test_router

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Chisco Transport System API is running"}

app.include_router(test_router)
