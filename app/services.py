import random
from datetime import datetime
from sqlalchemy.orm import Session
from .models import Currency

def seed_currencies(db: Session):
    codes = ["USD", "EUR", "UZS", "RUB"]
    for code in codes:
        existing = db.query(Currency).filter(Currency.code == code).first()
        if not existing:
            currency = Currency(code=code, rate=random.uniform(1000, 15000))
            db.add(currency)
    db.commit()

def update_rates(db: Session):
    currencies = db.query(Currency).all()
    for currency in currencies:
        currency.rate = random.uniform(1000, 15000)
        currency.updated_at = datetime.utcnow()
    db.commit()

def convert_currency(db: Session, from_code: str, to_code: str, amount: float):
    from_currency = db.query(Currency).filter(Currency.code == from_code).first()
    to_currency = db.query(Currency).filter(Currency.code == to_code).first()

    if not from_currency or not to_currency:
        return None

    result = (amount * from_currency.rate) / to_currency.rate
    return result
