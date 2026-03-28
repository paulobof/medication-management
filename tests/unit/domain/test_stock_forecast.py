"""Tests for StockForecastService."""

from datetime import date

from app.domain.entities.medication import Medication
from app.domain.entities.prescription import Prescription
from app.domain.entities.stock import Stock
from app.domain.services.stock_forecast_service import StockForecastService


class TestStockForecastService:
    def setup_method(self):
        self.service = StockForecastService()
        self.today = date(2026, 3, 28)

    def test_no_prescriptions(self):
        stock = Stock(medication_id="m1", current_quantity=30)
        med = Medication(name="Losartana")
        forecast = self.service.forecast(stock, med, [], today=self.today)
        assert forecast.daily_consumption_rate == 0.0
        assert forecast.days_until_empty == float("inf")
        assert forecast.needs_reorder is False

    def test_daily_consumption(self):
        stock = Stock(medication_id="m1", current_quantity=30)
        med = Medication(name="Losartana", delivery_lead_time_days=2)
        presc = Prescription(
            user_id="u1",
            medication_id="m1",
            dosage_value=1,
            dosage_unit="comprimido",
            schedule={"type": "daily"},
            time_slots="08:00",
        )
        forecast = self.service.forecast(stock, med, [presc], today=self.today)
        assert forecast.daily_consumption_rate == 1.0
        assert forecast.days_until_empty == 30.0
        assert forecast.needs_reorder is False

    def test_needs_reorder(self):
        stock = Stock(medication_id="m1", current_quantity=3)
        med = Medication(name="Losartana", delivery_lead_time_days=5)
        presc = Prescription(
            user_id="u1",
            medication_id="m1",
            dosage_value=1,
            dosage_unit="comprimido",
            schedule={"type": "daily"},
            time_slots="08:00",
        )
        forecast = self.service.forecast(stock, med, [presc], today=self.today)
        assert forecast.needs_reorder is True

    def test_multiple_prescriptions(self):
        p1 = Prescription(
            user_id="u1",
            medication_id="m1",
            dosage_value=1,
            dosage_unit="comprimido",
            schedule={"type": "daily"},
            time_slots="08:00",
        )
        p2 = Prescription(
            user_id="u2",
            medication_id="m1",
            dosage_value=1,
            dosage_unit="comprimido",
            schedule={"type": "daily"},
            time_slots="08:00,20:00",
        )
        rate = self.service.calculate_daily_consumption([p1, p2])
        assert rate == 3.0  # 1 + 2
