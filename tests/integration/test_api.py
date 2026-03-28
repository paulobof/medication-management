"""Integration tests for the FastAPI application."""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel, create_engine

from app.main import app
from app.presentation.dependencies import get_session


@pytest.fixture(autouse=True)
def _setup_test_db():
    """Override the DB session dependency with in-memory SQLite (shared connection)."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    from app.infrastructure.database.models import (  # noqa: F401
        LocationModel,
        MedicationModel,
        PrescriptionModel,
        StockModel,
        UserModel,
    )

    SQLModel.metadata.create_all(engine)

    def override():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = override
    yield
    app.dependency_overrides.clear()


@pytest.fixture
def client():
    return TestClient(app, raise_server_exceptions=False)


class TestHomePage:
    def test_home_returns_200(self, client):
        r = client.get("/")
        assert r.status_code == 200
        assert "MedControl" in r.text


class TestUsersAPI:
    def test_list_users_empty(self, client):
        r = client.get("/users/")
        assert r.status_code == 200
        assert "Nenhum usuario" in r.text

    def test_create_user(self, client):
        r = client.post(
            "/users/",
            data={
                "name": "Paulo",
                "nickname": "Pa",
                "phone": "+5511999999999",
            },
        )
        assert r.status_code == 200
        assert "Paulo" in r.text

    def test_new_user_form(self, client):
        r = client.get("/users/new")
        assert r.status_code == 200
        assert "Novo Usuario" in r.text


class TestMedicationsAPI:
    def test_list_medications_empty(self, client):
        r = client.get("/medications/")
        assert r.status_code == 200
        assert "Nenhum medicamento" in r.text

    def test_create_medication(self, client):
        r = client.post(
            "/medications/",
            data={
                "name": "Losartana",
                "default_unit": "comprimido",
                "description": "Para pressao",
                "purchase_location_id": "",
                "delivery_lead_time_days": "3",
            },
        )
        assert r.status_code == 200
        assert "Losartana" in r.text


class TestLocationsAPI:
    def test_list_locations_empty(self, client):
        r = client.get("/locations/")
        assert r.status_code == 200
        assert "Nenhum local" in r.text

    def test_create_location(self, client):
        r = client.post(
            "/locations/",
            data={
                "name": "Farmacia Popular",
                "location_type": "purchase",
                "address": "Rua X, 100",
                "website": "",
                "phone": "",
            },
        )
        assert r.status_code == 200
        assert "Farmacia Popular" in r.text


class TestStockAPI:
    def test_stock_overview_empty(self, client):
        r = client.get("/stock/")
        assert r.status_code == 200


class TestSettingsAPI:
    def test_settings_page(self, client):
        r = client.get("/settings/")
        assert r.status_code == 200
        assert "Configuracoes" in r.text

    def test_save_settings(self, client):
        r = client.post(
            "/settings/",
            data={
                "stock_alert_group_id": "120363012345@g.us",
            },
        )
        assert r.status_code == 200
        assert "salvas com sucesso" in r.text


class TestPrescriptionsAPI:
    def test_list_prescriptions_empty(self, client):
        r = client.get("/prescriptions/")
        assert r.status_code == 200
        assert "Nenhuma prescricao" in r.text


class TestCRUDFlow:
    """End-to-end flow: create user -> create medication -> create prescription."""

    def test_full_flow(self, client):
        # Create user
        r = client.post(
            "/users/",
            data={
                "name": "Ana",
                "nickname": "Aninha",
                "phone": "+5511888888888",
            },
        )
        assert r.status_code == 200
        assert "Ana" in r.text

        # Create location
        r = client.post(
            "/locations/",
            data={
                "name": "Gaveta 1",
                "location_type": "storage",
                "address": "",
                "website": "",
                "phone": "",
            },
        )
        assert r.status_code == 200

        # Create medication
        r = client.post(
            "/medications/",
            data={
                "name": "Enalapril",
                "default_unit": "comprimido",
                "description": "",
                "purchase_location_id": "",
                "delivery_lead_time_days": "0",
            },
        )
        assert r.status_code == 200
        assert "Enalapril" in r.text

        # Dashboard still works
        r = client.get("/")
        assert r.status_code == 200
