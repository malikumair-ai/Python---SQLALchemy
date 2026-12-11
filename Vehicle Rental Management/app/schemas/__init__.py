from app.schemas.customer import (
    CustomerBase,
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse,
)

from app.schemas.vehicle import (
    VehicleBase,
    VehicleCreate,
    VehicleUpdate,
    VehicleResponse,
)

from app.schemas.rental import (
    RentalBase,
    RentalCreate,
    RentalUpdate,
    RentalResponse,
)

from app.schemas.payment import (
    PaymentBase,
    PaymentCreate,
    PaymentUpdate,
    PaymentResponse,
)

from app.schemas.maintenance import (
    MaintenanceBase,
    MaintenanceCreate,
    MaintenanceUpdate,
    MaintenanceResponse,
)

__all__ = [
    "CustomerBase",
    "CustomerCreate",
    "CustomerUpdate",
    "CustomerResponse",
    "VehicleBase",
    "VehicleCreate",
    "VehicleUpdate",
    "VehicleResponse",
    "RentalBase",
    "RentalCreate",
    "RentalUpdate",
    "RentalResponse",
    "PaymentBase",
    "PaymentCreate",
    "PaymentUpdate",
    "PaymentResponse",
    "MaintenanceBase",
    "MaintenanceCreate",
    "MaintenanceUpdate",
    "MaintenanceResponse",
]