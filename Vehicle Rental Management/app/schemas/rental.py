from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, model_validator
from app.models.rental import RentalStatus

class RentalBase(BaseModel):
    customer_id: int
    vehicle_id: int
    start_date: datetime
    end_date: datetime
    pickup_location: str
    drop_location: str
    amount: Decimal = Field(gt=0)
    status: RentalStatus = RentalStatus.PENDING

    @model_validator(mode="after")
    def validate_dates(self):
        if self.end_date <= self.start_date:
            raise ValueError("End date must be greater than start date.")
        return self

class RentalCreate(RentalBase):
    pass

class RentalUpdate(BaseModel):
    start_date: datetime | None = None
    end_date: datetime | None = None
    pickup_location: str | None = None
    drop_location: str | None = None
    amount: Decimal | None = Field(default=None, gt=0)
    status: RentalStatus | None = None


class RentalResponse(RentalBase):
    rental_id: int
    model_config = ConfigDict(from_attributes=True)