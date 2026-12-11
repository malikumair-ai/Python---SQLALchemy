from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field
from app.models.payment import PaymentMethod, PaymentStatus

class PaymentBase(BaseModel):
    rental_id: int
    amount: Decimal = Field(gt=0)
    status: PaymentStatus = PaymentStatus.PENDING
    payment_method: PaymentMethod

class PaymentCreate(PaymentBase):
    pass

class PaymentUpdate(BaseModel):
    amount: Decimal | None = Field(default=None, gt=0)
    status: PaymentStatus | None = None
    payment_method: PaymentMethod | None = None

class PaymentResponse(PaymentBase):
    payment_id: int
    payment_date: datetime
    model_config = ConfigDict(from_attributes=True)