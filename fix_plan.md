# MedControl — Restructuring Plan

## Current State
The project has a flat MVP structure with:
- `app/models.py` — SQLModel models (Medication, DoseLog) with int IDs
- `app/database.py` — Direct SQLite connection
- `app/routers/medications.py` — CRUD directly using SQLModel in routes
- `app/routers/doses.py` — Dose tracking directly in routes
- `app/templates/` — Only base.html, index.html, medications/list.html (missing form/card/edit templates)
- No static CSS file
- No tests, no Docker, no CI, no pre-commit

## Target State
Full Clean Architecture with 4 layers as defined in CLAUDE.md.

---

## Phase 1: Foundation & Tooling
- [x] Create fix_plan.md
- [x] Update pyproject.toml (add all deps, ruff config, pytest config)
- [x] Update .gitignore (add Python/env/DB patterns)
- [x] Create .env.example
- [x] Create .pre-commit-config.yaml

## Phase 2: Domain Layer
- [x] Create `app/domain/entities/` (User, Medication, Location, Prescription, Stock)
- [x] Create `app/domain/value_objects/` (Dosage, TimeSlot, PhoneNumber)
- [x] Create `app/domain/exceptions.py`
- [x] Create `app/domain/repositories/` (Protocols for all entities)
- [x] Create `app/domain/services/` (StockForecastService, NotificationService protocol)

## Phase 3: Application Layer
- [x] Create `app/application/dtos/` (Pydantic DTOs for all entities)
- [x] Create `app/application/use_cases/users/`
- [x] Create `app/application/use_cases/medications/`
- [x] Create `app/application/use_cases/locations/`
- [x] Create `app/application/use_cases/prescriptions/`
- [x] Create `app/application/use_cases/stock/`
- [x] Create `app/application/use_cases/notifications/`

## Phase 4: Infrastructure Layer
- [x] Create `app/infrastructure/database/connection.py`
- [x] Create `app/infrastructure/database/models/` (SQLModel with UUIDs)
- [x] Create `app/infrastructure/repositories/` (SQLModel implementations)
- [x] Create `app/infrastructure/mappers/` (DB model ↔ domain entity)
- [x] Create `app/infrastructure/services/waha_notification_service.py`
- [x] Create `app/infrastructure/scheduler/reminder_scheduler.py`

## Phase 5: Presentation Layer
- [x] Create `app/presentation/dependencies.py` (DI wiring)
- [x] Migrate routers to use use cases (pages, users, medications, locations, prescriptions, stock, settings)
- [x] Create/update all templates (base, index, users, medications, locations, prescriptions, stock, settings)
- [x] Create `app/static/css/style.css` (mobile-first, dark mode ready)

## Phase 6: Integration & Features
- [x] Dashboard with per-user medication summary + stock overview
- [x] Stock management UI (adjust +/-, alerts, purchase registration)
- [x] Settings page (WhatsApp group ID)
- [x] WAHA integration (send dose reminders, stock alerts)
- [x] APScheduler integration (dose reminders, stock check)

## Phase 7: Quality & DevOps
- [x] Unit tests (domain entities, value objects, use cases) — 50 tests
- [x] Integration tests (API with TestClient) — 13 tests
- [x] Dockerfile (multi-stage with uv)
- [x] docker-compose.yml (app + waha for dev)
- [x] GitHub Actions CI workflow
- [x] Update README with setup instructions

---

## Priority Order
Implement in phase order. Within each phase, entities and their dependencies come first.
