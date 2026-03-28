"""Tests for application use cases using in-memory fakes."""

from datetime import date

from app.application.dtos.medication_dto import CreateMedicationDTO
from app.application.dtos.stock_dto import AdjustStockDTO, RegisterPurchaseDTO
from app.application.dtos.user_dto import CreateUserDTO, UpdateUserDTO
from app.application.use_cases.medications import CreateMedication, ListMedications
from app.application.use_cases.stock import AdjustStock, CheckStockAlerts, RegisterPurchase
from app.application.use_cases.users import CreateUser, ListUsers, UpdateUser
from app.domain.entities.medication import Medication
from app.domain.entities.prescription import Prescription
from app.domain.entities.stock import Stock
from app.domain.entities.user import User

# --- In-memory fake repositories ---


class FakeUserRepository:
    def __init__(self):
        self._store: dict[str, User] = {}

    def get_by_id(self, user_id: str) -> User | None:
        return self._store.get(user_id)

    def list_active(self) -> list[User]:
        return [u for u in self._store.values() if u.active]

    def list_all(self) -> list[User]:
        return list(self._store.values())

    def save(self, user: User) -> User:
        self._store[user.id] = user
        return user

    def delete(self, user_id: str) -> None:
        self._store.pop(user_id, None)


class FakeMedicationRepository:
    def __init__(self):
        self._store: dict[str, Medication] = {}

    def get_by_id(self, medication_id: str) -> Medication | None:
        return self._store.get(medication_id)

    def list_all(self) -> list[Medication]:
        return list(self._store.values())

    def save(self, medication: Medication) -> Medication:
        self._store[medication.id] = medication
        return medication

    def delete(self, medication_id: str) -> None:
        self._store.pop(medication_id, None)


class FakeStockRepository:
    def __init__(self):
        self._store: dict[str, Stock] = {}

    def get_by_id(self, stock_id: str) -> Stock | None:
        return self._store.get(stock_id)

    def get_by_medication(self, medication_id: str) -> Stock | None:
        for s in self._store.values():
            if s.medication_id == medication_id:
                return s
        return None

    def list_all(self) -> list[Stock]:
        return list(self._store.values())

    def save(self, stock: Stock) -> Stock:
        self._store[stock.id] = stock
        return stock

    def delete(self, stock_id: str) -> None:
        self._store.pop(stock_id, None)


class FakePrescriptionRepository:
    def __init__(self):
        self._store: dict[str, Prescription] = {}

    def get_by_id(self, prescription_id: str) -> Prescription | None:
        return self._store.get(prescription_id)

    def list_all(self) -> list[Prescription]:
        return list(self._store.values())

    def list_active(self) -> list[Prescription]:
        return [p for p in self._store.values() if p.active]

    def list_by_user(self, user_id: str) -> list[Prescription]:
        return [p for p in self._store.values() if p.user_id == user_id]

    def list_by_medication(self, medication_id: str) -> list[Prescription]:
        return [p for p in self._store.values() if p.medication_id == medication_id]

    def list_active_by_medication(self, medication_id: str) -> list[Prescription]:
        return [p for p in self._store.values() if p.medication_id == medication_id and p.active]

    def save(self, prescription: Prescription) -> Prescription:
        self._store[prescription.id] = prescription
        return prescription

    def delete(self, prescription_id: str) -> None:
        self._store.pop(prescription_id, None)


# --- Tests ---


class TestCreateUser:
    def test_creates_user(self):
        repo = FakeUserRepository()
        uc = CreateUser(repo)
        result = uc.execute(CreateUserDTO(name="Paulo", nickname="Pa", phone="+5511999999999"))
        assert result.name == "Paulo"
        assert result.nickname == "Pa"
        assert result.active is True
        assert repo.get_by_id(result.id) is not None


class TestUpdateUser:
    def test_updates_user(self):
        repo = FakeUserRepository()
        user = User(name="Paulo", nickname="Pa", phone="+5511999999999")
        repo.save(user)

        uc = UpdateUser(repo)
        dto = UpdateUserDTO(name="Paulo B", nickname="PB", phone="+5511999999999", active=True)
        result = uc.execute(user.id, dto)
        assert result.name == "Paulo B"
        assert result.nickname == "PB"


class TestListUsers:
    def test_list_active(self):
        repo = FakeUserRepository()
        repo.save(User(name="A", nickname="A", phone="11999999999"))
        repo.save(User(name="B", nickname="B", phone="11999999998", active=False))

        uc = ListUsers(repo)
        users = uc.execute()
        assert len(users) == 1
        assert users[0].name == "A"


class TestCreateMedication:
    def test_creates_medication(self):
        repo = FakeMedicationRepository()
        uc = CreateMedication(repo)
        result = uc.execute(CreateMedicationDTO(name="Losartana"))
        assert result.name == "Losartana"
        assert result.default_unit == "comprimido"


class TestListMedications:
    def test_list_all(self):
        repo = FakeMedicationRepository()
        repo.save(Medication(name="A"))
        repo.save(Medication(name="B"))
        uc = ListMedications(repo)
        assert len(uc.execute()) == 2


class TestAdjustStock:
    def test_increment_new_stock(self):
        repo = FakeStockRepository()
        uc = AdjustStock(repo)
        result = uc.execute(AdjustStockDTO(medication_id="m1", amount=10))
        assert result.current_quantity == 10

    def test_decrement_existing(self):
        repo = FakeStockRepository()
        repo.save(Stock(medication_id="m1", current_quantity=20))
        uc = AdjustStock(repo)
        result = uc.execute(AdjustStockDTO(medication_id="m1", amount=-5))
        assert result.current_quantity == 15


class TestRegisterPurchase:
    def test_register_new(self):
        repo = FakeStockRepository()
        uc = RegisterPurchase(repo)
        result = uc.execute(
            RegisterPurchaseDTO(medication_id="m1", quantity=30, purchase_date=date(2026, 3, 28))
        )
        assert result.current_quantity == 30
        assert result.last_purchase_quantity == 30

    def test_register_adds_to_existing(self):
        repo = FakeStockRepository()
        repo.save(Stock(medication_id="m1", current_quantity=10))
        uc = RegisterPurchase(repo)
        result = uc.execute(RegisterPurchaseDTO(medication_id="m1", quantity=20))
        assert result.current_quantity == 30


class TestCheckStockAlerts:
    def test_no_alert_when_plenty(self):
        stock_repo = FakeStockRepository()
        med_repo = FakeMedicationRepository()
        presc_repo = FakePrescriptionRepository()

        med = Medication(name="Losartana", id="m1")
        med_repo.save(med)
        stock_repo.save(Stock(medication_id="m1", current_quantity=60))
        presc_repo.save(
            Prescription(
                user_id="u1",
                medication_id="m1",
                dosage_value=1,
                dosage_unit="comprimido",
                schedule={"type": "daily"},
                time_slots="08:00",
            )
        )

        uc = CheckStockAlerts(stock_repo, med_repo, presc_repo)
        forecasts = uc.execute()
        assert len(forecasts) == 1
        assert forecasts[0].needs_reorder is False

    def test_alert_when_low(self):
        stock_repo = FakeStockRepository()
        med_repo = FakeMedicationRepository()
        presc_repo = FakePrescriptionRepository()

        med = Medication(name="Losartana", id="m1", delivery_lead_time_days=5)
        med_repo.save(med)
        stock_repo.save(Stock(medication_id="m1", current_quantity=3))
        presc_repo.save(
            Prescription(
                user_id="u1",
                medication_id="m1",
                dosage_value=1,
                dosage_unit="comprimido",
                schedule={"type": "daily"},
                time_slots="08:00",
            )
        )

        uc = CheckStockAlerts(stock_repo, med_repo, presc_repo)
        forecasts = uc.execute(only_alerts=True)
        assert len(forecasts) == 1
        assert forecasts[0].needs_reorder is True
