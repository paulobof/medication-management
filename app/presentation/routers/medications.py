"""Medications CRUD router."""

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse

from app.application.dtos.medication_dto import CreateMedicationDTO, UpdateMedicationDTO
from app.application.use_cases.medications import (
    CreateMedication,
    DeleteMedication,
    ListMedications,
    UpdateMedication,
)
from app.presentation.dependencies import LocationRepoDep, MedicationRepoDep
from app.presentation.template_engine import templates

router = APIRouter(prefix="/medications", tags=["medications"])


@router.get("/", response_class=HTMLResponse)
def list_medications(request: Request, repo: MedicationRepoDep, loc_repo: LocationRepoDep):
    use_case = ListMedications(repo)
    medications = use_case.execute()
    locations = loc_repo.list_by_type("purchase")
    return templates.TemplateResponse(
        request,
        "medications/list.html",
        {"medications": medications, "locations": locations},
    )


@router.get("/new", response_class=HTMLResponse)
def new_medication_form(request: Request, loc_repo: LocationRepoDep):
    locations = loc_repo.list_by_type("purchase")
    return templates.TemplateResponse(request, "medications/form.html", {"locations": locations})


@router.post("/", response_class=HTMLResponse)
def create_medication(
    request: Request,
    repo: MedicationRepoDep,
    loc_repo: LocationRepoDep,
    name: str = Form(...),
    default_unit: str = Form("comprimido"),
    description: str = Form(""),
    purchase_location_id: str = Form(""),
    delivery_lead_time_days: int = Form(0),
):
    dto = CreateMedicationDTO(
        name=name,
        default_unit=default_unit,
        description=description,
        purchase_location_id=purchase_location_id or None,
        delivery_lead_time_days=delivery_lead_time_days,
    )
    use_case = CreateMedication(repo)
    use_case.execute(dto)
    medications = ListMedications(repo).execute()
    locations = loc_repo.list_by_type("purchase")
    return templates.TemplateResponse(
        request,
        "medications/list.html",
        {"medications": medications, "locations": locations},
        headers={"HX-Trigger": "medicationChanged"},
    )


@router.get("/{med_id}/edit", response_class=HTMLResponse)
def edit_medication_form(
    request: Request, med_id: str, repo: MedicationRepoDep, loc_repo: LocationRepoDep
):
    medication = repo.get_by_id(med_id)
    locations = loc_repo.list_by_type("purchase")
    return templates.TemplateResponse(
        request,
        "medications/form.html",
        {"medication": medication, "locations": locations},
    )


@router.put("/{med_id}", response_class=HTMLResponse)
def update_medication(
    request: Request,
    med_id: str,
    repo: MedicationRepoDep,
    loc_repo: LocationRepoDep,
    name: str = Form(...),
    default_unit: str = Form("comprimido"),
    description: str = Form(""),
    purchase_location_id: str = Form(""),
    delivery_lead_time_days: int = Form(0),
):
    dto = UpdateMedicationDTO(
        name=name,
        default_unit=default_unit,
        description=description,
        purchase_location_id=purchase_location_id or None,
        delivery_lead_time_days=delivery_lead_time_days,
    )
    use_case = UpdateMedication(repo)
    use_case.execute(med_id, dto)
    medications = ListMedications(repo).execute()
    locations = loc_repo.list_by_type("purchase")
    return templates.TemplateResponse(
        request,
        "medications/list.html",
        {"medications": medications, "locations": locations},
        headers={"HX-Trigger": "medicationChanged"},
    )


@router.delete("/{med_id}", response_class=HTMLResponse)
def delete_medication(med_id: str, repo: MedicationRepoDep):
    use_case = DeleteMedication(repo)
    use_case.execute(med_id)
    return HTMLResponse(content="", headers={"HX-Trigger": "medicationChanged"})
