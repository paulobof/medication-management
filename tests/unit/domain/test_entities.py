"""Tests for domain entities."""

from datetime import date

import pytest

from app.domain.entities.location import Location
from app.domain.entities.medication import Medication
from app.domain.entities.prescription import Prescription
from app.domain.entities.stock import Stock
from app.domain.entities.user import User


class TestUser:
    def test_create_user(self):
        user = User(name="Paulo", nickname="Pa", phone="+5511999999999")
        assert user.name == "Paulo"
        assert user.nickname == "Pa"
        assert user.active is True
        assert len(user.id) == 36  # UUID

    def test_user_defaults(self):
        user = User(name="Ana", nickname="Ana", phone="11999999999")
        assert user.active is True


class TestMedication:
    def test_create_medication(self):
        med = Medication(name="Losartana")
        assert med.name == "Losartana"
        assert med.default_unit == "comprimido"
        assert med.delivery_lead_time_days == 0

    def test_medication_with_all_fields(self):
        med = Medication(
            name="Insulina",
            default_unit="ml",
            description="Refrigerar",
            purchase_location_id="loc-123",
            delivery_lead_time_days=3,
        )
        assert med.default_unit == "ml"
        assert med.delivery_lead_time_days == 3


class TestLocation:
    def test_create_storage_location(self):
        loc = Location(name="Gaveta 1", location_type="storage")
        assert loc.location_type == "storage"
        assert loc.active is True

    def test_create_purchase_location(self):
        loc = Location(name="Farmacia Popular", location_type="purchase")
        assert loc.location_type == "purchase"

    def test_invalid_location_type(self):
        with pytest.raises(ValueError, match=r"storage.*purchase"):
            Location(name="X", location_type="invalid")


class TestPrescription:
    def test_daily_prescription(self):
        p = Prescription(
            user_id="u1",
            medication_id="m1",
            dosage_value=1,
            dosage_unit="comprimido",
            schedule={"type": "daily"},
            time_slots="08:00,20:00",
        )
        assert p.get_daily_doses() == 2.0
        assert p.get_daily_consumption() == 2.0

    def test_interval_hours(self):
        p = Prescription(
            user_id="u1",
            medication_id="m1",
            dosage_value=1,
            dosage_unit="comprimido",
            schedule={"type": "interval_hours", "every": 8},
        )
        assert p.get_daily_doses() == 3.0

    def test_weekly_schedule(self):
        p = Prescription(
            user_id="u1",
            medication_id="m1",
            dosage_value=1,
            dosage_unit="comprimido",
            schedule={"type": "weekly", "days": [1, 3, 5]},
            time_slots="08:00",
        )
        assert p.get_daily_doses() == pytest.approx(3 / 7)

    def test_no_time_slots(self):
        p = Prescription(
            user_id="u1",
            medication_id="m1",
            dosage_value=50,
            dosage_unit="mg",
        )
        assert p.get_daily_doses() == 1.0
        assert p.get_daily_consumption() == 50.0


class TestStock:
    def test_increment(self):
        stock = Stock(medication_id="m1", current_quantity=10)
        stock.increment(5)
        assert stock.current_quantity == 15

    def test_decrement(self):
        stock = Stock(medication_id="m1", current_quantity=10)
        stock.decrement(3)
        assert stock.current_quantity == 7

    def test_decrement_below_zero(self):
        stock = Stock(medication_id="m1", current_quantity=2)
        stock.decrement(5)
        assert stock.current_quantity == 0

    def test_register_purchase(self):
        stock = Stock(medication_id="m1", current_quantity=5)
        stock.register_purchase(20, date(2026, 3, 28))
        assert stock.current_quantity == 25
        assert stock.last_purchase_quantity == 20
        assert stock.last_purchase_date == date(2026, 3, 28)

    def test_register_purchase_default_date(self):
        stock = Stock(medication_id="m1")
        stock.register_purchase(10)
        assert stock.current_quantity == 10
        assert stock.last_purchase_date == date.today()
