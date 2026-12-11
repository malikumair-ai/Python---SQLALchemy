from datetime import date
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field

class PaymentCreate(BaseModel):
    order_id: int = Field(gt=0)
    payment_date: date
    amount: Decimal = Field(gt=0)

class PaymentUpdate(BaseModel):
    payment_date: date | None = None
    amount: Decimal | None = Field(default=None, gt=0)
    status: str | None = Field(default=None, min_length=2, max_length=50)

class PaymentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    order_id: int
    payment_date: date
    amount: Decimal
    status: str
    