from fastapi import APIRouter
from transport_system.config.database import db

router = APIRouter(prefix="/test", tags=["Test"])

@router.get("/insert")
def test_db_insert():
    data = {"message": "Database connected!"}
    db.test.insert_one(data)
    return {"status": "inserted"}
