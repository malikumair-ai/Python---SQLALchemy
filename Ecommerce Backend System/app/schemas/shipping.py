from datetime import date
from pydantic import BaseModel, ConfigDict, Field

class ShippingCreate(BaseModel):
    order_id: int = Field(gt=0)
    address: str = Field(min_length=3, max_length=500)
    delivery_date: date | None = None

class ShippingUpdate(BaseModel):
    address: str | None = Field(default=None, min_length=3, max_length=500)
    delivery_date: date | None = None
    status: str | None = Field(default=None, min_length=2, max_length=50)
    
class ShippingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    order_id: int
    address: str
    delivery_date: date | None
    status: str
