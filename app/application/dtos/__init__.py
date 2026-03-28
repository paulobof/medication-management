from app.application.dtos.location_dto import (
    CreateLocationDTO,
    LocationOutputDTO,
    UpdateLocationDTO,
)
from app.application.dtos.medication_dto import (
    CreateMedicationDTO,
    MedicationOutputDTO,
    UpdateMedicationDTO,
)
from app.application.dtos.prescription_dto import (
    CreatePrescriptionDTO,
    PrescriptionOutputDTO,
    UpdatePrescriptionDTO,
)
from app.application.dtos.stock_dto import (
    AdjustStockDTO,
    RegisterPurchaseDTO,
    StockForecastOutputDTO,
    StockOutputDTO,
)
from app.application.dtos.user_dto import CreateUserDTO, UpdateUserDTO, UserOutputDTO

__all__ = [
    "AdjustStockDTO",
    "CreateLocationDTO",
    "CreateMedicationDTO",
    "CreatePrescriptionDTO",
    "CreateUserDTO",
    "LocationOutputDTO",
    "MedicationOutputDTO",
    "PrescriptionOutputDTO",
    "RegisterPurchaseDTO",
    "StockForecastOutputDTO",
    "StockOutputDTO",
    "UpdateLocationDTO",
    "UpdateMedicationDTO",
    "UpdatePrescriptionDTO",
    "UpdateUserDTO",
    "UserOutputDTO",
]
