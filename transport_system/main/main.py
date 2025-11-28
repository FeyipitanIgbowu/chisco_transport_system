# main.py
from fastapi import FastAPI
from transport_system.router.ticket_router import router as ticket_router
from transport_system.router.vehicle_router import router as vehicle_router

app = FastAPI(title="Chisco Transport System API")

@app.get("/")
def home():
    return {"message": "API is running successfully"}

app.include_router(ticket_router, prefix="/tickets", tags=["Tickets"])
app.include_router(vehicle_router, prefix="/vehicles", tags=["Vehicles"])
