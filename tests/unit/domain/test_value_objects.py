"""Tests for domain value objects."""

import pytest

from app.domain.value_objects.dosage import Dosage
from app.domain.value_objects.phone_number import PhoneNumber
from app.domain.value_objects.time_slot import TimeSlot


class TestDosage:
    def test_create_dosage(self):
        d = Dosage(value=50, unit="mg")
        assert d.value == 50
        assert d.unit == "mg"

    def test_str_integer(self):
        assert str(Dosage(value=1, unit="comprimido")) == "1 comprimido"

    def test_str_float(self):
        assert str(Dosage(value=2.5, unit="ml")) == "2.5 ml"

    def test_zero_value_raises(self):
        with pytest.raises(ValueError, match="positive"):
            Dosage(value=0, unit="mg")

    def test_negative_value_raises(self):
        with pytest.raises(ValueError, match="positive"):
            Dosage(value=-1, unit="mg")

    def test_empty_unit_raises(self):
        with pytest.raises(ValueError, match="empty"):
            Dosage(value=1, unit="  ")

    def test_immutable(self):
        d = Dosage(value=1, unit="mg")
        with pytest.raises(AttributeError):
            d.value = 2


class TestTimeSlot:
    def test_create_time_slot(self):
        ts = TimeSlot(hour=8, minute=30)
        assert ts.hour == 8
        assert ts.minute == 30

    def test_from_string(self):
        ts = TimeSlot.from_string("14:30")
        assert ts.hour == 14
        assert ts.minute == 30

    def test_str(self):
        assert str(TimeSlot(hour=8, minute=0)) == "08:00"
        assert str(TimeSlot(hour=23, minute=59)) == "23:59"

    def test_invalid_hour(self):
        with pytest.raises(ValueError, match="Hour"):
            TimeSlot(hour=24, minute=0)

    def test_invalid_minute(self):
        with pytest.raises(ValueError, match="Minute"):
            TimeSlot(hour=8, minute=60)

    def test_invalid_format(self):
        with pytest.raises(ValueError, match="Invalid time format"):
            TimeSlot.from_string("8h30")

    def test_ordering(self):
        ts1 = TimeSlot(hour=8, minute=0)
        ts2 = TimeSlot(hour=14, minute=30)
        assert ts1 < ts2
        assert ts1 <= ts2
        assert not ts2 < ts1


class TestPhoneNumber:
    def test_valid_phone(self):
        pn = PhoneNumber(number="+5511999999999")
        assert pn.whatsapp_id == "5511999999999@c.us"

    def test_valid_phone_no_plus(self):
        pn = PhoneNumber(number="5511999999999")
        assert pn.whatsapp_id == "5511999999999@c.us"

    def test_str(self):
        pn = PhoneNumber(number="+5511999999999")
        assert str(pn) == "+5511999999999"

    def test_invalid_short(self):
        with pytest.raises(ValueError, match="Invalid phone"):
            PhoneNumber(number="123")

    def test_invalid_format(self):
        with pytest.raises(ValueError, match="Invalid phone"):
            PhoneNumber(number="abc")
