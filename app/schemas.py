from pydantic import BaseModel

class CurrencyResponse(BaseModel):
    id: int
    code: str
    rate: float

    class Config:
        from_attributes = True

class ConvertRequest(BaseModel):
    from_currency: str
    to_currency: str
    amount: float

class ConvertResponse(BaseModel):
    result: float

