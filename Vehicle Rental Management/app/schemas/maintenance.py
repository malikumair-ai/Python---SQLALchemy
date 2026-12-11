from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field
from app.models.maintenance import MaintenanceStatus

class MaintenanceBase(BaseModel):
    vehicle_id: int
    maintenance_type: str
    description: str | None = None
    scheduled_date: datetime
    completed_date: datetime | None = None
    status: MaintenanceStatus = MaintenanceStatus.SCHEDULED
    cost: Decimal = Field(default=0, ge=0)

class MaintenanceCreate(MaintenanceBase):
    pass

class MaintenanceUpdate(BaseModel):
    maintenance_type: str | None = None
    description: str | None = None
    scheduled_date: datetime | None = None
    completed_date: datetime | None = None
    status: MaintenanceStatus | None = None
    cost: Decimal | None = Field(default=None, ge=0)

class MaintenanceResponse(MaintenanceBase):
    maintenance_id: int
    model_config = ConfigDict(from_attributes=True)