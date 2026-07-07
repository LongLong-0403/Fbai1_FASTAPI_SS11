from sqlalchemy import Session 
from models import ParkingSlotModel
from schemas import ParkingSlotCreate

from fastapi import HTTPException 

def create_parking_slot(db :Session ,parking_slot = ParkingSlotCreate): 
    existed  = db.query(ParkingSlotModel).filter(ParkingSlotModel.slot_code ==parking_slot.slot_code).fist()

    if existed : 
        raise HTTPException(
            status_code=400,
            detail="Slot code already exists"
        )
    new_slot = ParkingSlotModel(slot_code = parking_slot.slot_code)

    db.add(new_slot)
    db.commit()
    db.refresh(new_slot)

    return new_slot