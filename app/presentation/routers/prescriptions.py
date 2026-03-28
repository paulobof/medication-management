"""Prescriptions CRUD router."""

import json

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse

from app.application.dtos.prescription_dto import (
    CreatePrescriptionDTO,
    UpdatePrescriptionDTO,
)
from app.application.use_cases.prescriptions import (
    CreatePrescription,
    DeletePrescription,
    ListPrescriptions,
    UpdatePrescription,
)
from app.presentation.dependencies import (
    LocationRepoDep,
    MedicationRepoDep,
    PrescriptionRepoDep,
    UserRepoDep,
)
from app.presentation.template_engine import templates

router = APIRouter(prefix="/prescriptions", tags=["prescriptions"])


@router.get("/", response_class=HTMLResponse)
def list_prescriptions(
    request: Request,
    repo: PrescriptionRepoDep,
    user_repo: UserRepoDep,
    med_repo: MedicationRepoDep,
):
    use_case = ListPrescriptions(repo)
    prescriptions = use_case.execute()
    users = {u.id: u for u in user_repo.list_active()}
    medications = {m.id: m for m in med_repo.list_all()}
    return templates.TemplateResponse(
        request,
        "prescriptions/list.html",
        {"prescriptions": prescriptions, "users": users, "medications": medications},
    )


@router.get("/new", response_class=HTMLResponse)
def new_prescription_form(
    request: Request,
    user_repo: UserRepoDep,
    med_repo: MedicationRepoDep,
    loc_repo: LocationRepoDep,
):
    users = user_repo.list_active()
    medications = med_repo.list_all()
    locations = loc_repo.list_by_type("storage")
    return templates.TemplateResponse(
        request,
        "prescriptions/form.html",
        {"users": users, "medications": medications, "locations": locations},
    )


@router.post("/", response_class=HTMLResponse)
def create_prescription(
    request: Request,
    repo: PrescriptionRepoDep,
    user_repo: UserRepoDep,
    med_repo: MedicationRepoDep,
    user_id: str = Form(...),
    medication_id: str = Form(...),
    dosage_value: float = Form(...),
    dosage_unit: str = Form("comprimido"),
    schedule_type: str = Form("daily"),
    schedule_extra: str = Form(""),
    time_slots: str = Form(""),
    instructions: str = Form(""),
    storage_location_id: str = Form(""),
):
    schedule = _build_schedule(schedule_type, schedule_extra)
    dto = CreatePrescriptionDTO(
        user_id=user_id,
        medication_id=medication_id,
        dosage_value=dosage_value,
        dosage_unit=dosage_unit,
        schedule=schedule,
        time_slots=time_slots,
        instructions=instructions,
        storage_location_id=storage_location_id or None,
    )
    use_case = CreatePrescription(repo, user_repo, med_repo)
    use_case.execute(dto)
    prescriptions = ListPrescriptions(repo).execute()
    users = {u.id: u for u in user_repo.list_active()}
    medications = {m.id: m for m in med_repo.list_all()}
    return templates.TemplateResponse(
        request,
        "prescriptions/list.html",
        {"prescriptions": prescriptions, "users": users, "medications": medications},
        headers={"HX-Trigger": "prescriptionChanged"},
    )


@router.get("/{presc_id}/edit", response_class=HTMLResponse)
def edit_prescription_form(
    request: Request,
    presc_id: str,
    repo: PrescriptionRepoDep,
    user_repo: UserRepoDep,
    med_repo: MedicationRepoDep,
    loc_repo: LocationRepoDep,
):
    prescription = repo.get_by_id(presc_id)
    users = user_repo.list_active()
    medications = med_repo.list_all()
    locations = loc_repo.list_by_type("storage")
    return templates.TemplateResponse(
        request,
        "prescriptions/form.html",
        {
            "prescription": prescription,
            "users": users,
            "medications": medications,
            "locations": locations,
        },
    )


@router.put("/{presc_id}", response_class=HTMLResponse)
def update_prescription(
    request: Request,
    presc_id: str,
    repo: PrescriptionRepoDep,
    user_repo: UserRepoDep,
    med_repo: MedicationRepoDep,
    dosage_value: float = Form(...),
    dosage_unit: str = Form("comprimido"),
    schedule_type: str = Form("daily"),
    schedule_extra: str = Form(""),
    time_slots: str = Form(""),
    instructions: str = Form(""),
    storage_location_id: str = Form(""),
    active: bool = Form(True),
):
    schedule = _build_schedule(schedule_type, schedule_extra)
    dto = UpdatePrescriptionDTO(
        dosage_value=dosage_value,
        dosage_unit=dosage_unit,
        schedule=schedule,
        time_slots=time_slots,
        instructions=instructions,
        storage_location_id=storage_location_id or None,
        active=active,
    )
    use_case = UpdatePrescription(repo)
    use_case.execute(presc_id, dto)
    prescriptions = ListPrescriptions(repo).execute()
    users = {u.id: u for u in user_repo.list_active()}
    medications = {m.id: m for m in med_repo.list_all()}
    return templates.TemplateResponse(
        request,
        "prescriptions/list.html",
        {"prescriptions": prescriptions, "users": users, "medications": medications},
        headers={"HX-Trigger": "prescriptionChanged"},
    )


@router.delete("/{presc_id}", response_class=HTMLResponse)
def delete_prescription(presc_id: str, repo: PrescriptionRepoDep):
    use_case = DeletePrescription(repo)
    use_case.execute(presc_id)
    return HTMLResponse(content="", headers={"HX-Trigger": "prescriptionChanged"})


def _build_schedule(schedule_type: str, schedule_extra: str) -> dict:
    """Build schedule dict from form inputs."""
    if schedule_type == "daily":
        return {"type": "daily"}
    elif schedule_type == "interval_hours":
        return {"type": "interval_hours", "every": int(schedule_extra or "8")}
    elif schedule_type == "weekly":
        days = [int(d) for d in schedule_extra.split(",") if d.strip()]
        return {"type": "weekly", "days": days}
    elif schedule_type == "monthly":
        days = [int(d) for d in schedule_extra.split(",") if d.strip()]
        return {"type": "monthly", "days": days}
    elif schedule_type == "interval_days":
        return {"type": "interval_days", "every": int(schedule_extra or "1")}
    elif schedule_type == "custom":
        try:
            return {"type": "custom", "entries": json.loads(schedule_extra)}
        except (json.JSONDecodeError, TypeError):
            return {"type": "daily"}
    return {"type": "daily"}
