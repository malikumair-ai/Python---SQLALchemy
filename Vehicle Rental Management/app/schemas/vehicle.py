from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field

class VehicleBase(BaseModel):
    name: str
    model: str
    features: str | None = None
    availability: bool = True
    rental_rate: Decimal = Field(gt=0)

class VehicleCreate(VehicleBase):
    pass

class VehicleUpdate(BaseModel):
    name: str | None = None
    model: str | None = None
    features: str | None = None
    availability: bool | None = None
    rental_rate: Decimal | None = Field(default=None, gt=0)

class VehicleResponse(VehicleBase):
    vehicle_id: int
    model_config = ConfigDict(from_attributes=True)