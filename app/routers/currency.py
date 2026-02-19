from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import schemas
from ..services import convert_currency
from ..models import Currency

router = APIRouter(prefix="/currency", tags=["Currency"])

@router.get("/", response_model=list[schemas.CurrencyResponse])
def get_currencies(db: Session = Depends(get_db)):
    return db.query(Currency).all()

@router.post("/convert", response_model=schemas.ConvertResponse)
def convert(data: schemas.ConvertRequest, db: Session = Depends(get_db)):
    result = convert_currency(
        db,
        data.from_currency,
        data.to_currency,
        data.amount
    )

    if result is None:
        raise HTTPException(status_code=404, detail="Currency not found")

    return {"result": result}
