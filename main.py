from fastapi import FastAPI, Depends, Request, status
from sqlalchemy.orm import Session
from datetime import datetime

from database import get_db

from crud import (
    create_parking_slot,
    get_all_parking_slots,
    get_parking_slot
)

from schemas import ParkingSlotCreate

app = FastAPI()

@app.post("/parking-slots",status_code = status.HTTP_201_CREATED)
def create(parking_slot : ParkingSlotCreate ,  request: Request , db: Session = Depends(get_db) ):
    data = create_parking_slot(db, parking_slot)

    return {
        "statusCode": 201,
        "message": "Thêm vị trí đỗ xe thành công",
        "error": None,
        "data": data,
        "path": request.url.path,
        "timestamp": datetime
    }

@app.get("/parking-slots")
def get_all(request: Request , db: Session = Depends(get_db)): 

    data = get_all_parking_slots(db)

    return {
        "statusCode": 200,
        "message": "Success",
        "error": None,
        "data": data,
        "path": request.url.path,
        "timestamp": datetime.utcnow()
    }

@app.get("/parking-slots/{slot_id}")
def get_one(
    slot_id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    data = get_parking_slot(db, slot_id)

    return {
        "statusCode": 200,
        "message": "Success",
        "error": None,
        "data": data,
        "path": request.url.path,
        "timestamp": datetime.utcnow()
    }
