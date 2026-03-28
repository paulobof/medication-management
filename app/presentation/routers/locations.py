"""Locations CRUD router."""

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse

from app.application.dtos.location_dto import CreateLocationDTO, UpdateLocationDTO
from app.application.use_cases.locations import (
    CreateLocation,
    DeleteLocation,
    ListLocations,
    UpdateLocation,
)
from app.presentation.dependencies import LocationRepoDep
from app.presentation.template_engine import templates

router = APIRouter(prefix="/locations", tags=["locations"])


@router.get("/", response_class=HTMLResponse)
def list_locations(request: Request, repo: LocationRepoDep):
    use_case = ListLocations(repo)
    locations = use_case.execute()
    return templates.TemplateResponse(request, "locations/list.html", {"locations": locations})


@router.get("/new", response_class=HTMLResponse)
def new_location_form(request: Request):
    return templates.TemplateResponse(request, "locations/form.html", {})


@router.post("/", response_class=HTMLResponse)
def create_location(
    request: Request,
    repo: LocationRepoDep,
    name: str = Form(...),
    location_type: str = Form("storage"),
    address: str = Form(""),
    website: str = Form(""),
    phone: str = Form(""),
):
    dto = CreateLocationDTO(
        name=name,
        location_type=location_type,
        address=address,
        website=website,
        phone=phone,
    )
    use_case = CreateLocation(repo)
    use_case.execute(dto)
    locations = ListLocations(repo).execute()
    return templates.TemplateResponse(
        request,
        "locations/list.html",
        {"locations": locations},
        headers={"HX-Trigger": "locationChanged"},
    )


@router.get("/{loc_id}/edit", response_class=HTMLResponse)
def edit_location_form(request: Request, loc_id: str, repo: LocationRepoDep):
    location = repo.get_by_id(loc_id)
    return templates.TemplateResponse(request, "locations/form.html", {"location": location})


@router.put("/{loc_id}", response_class=HTMLResponse)
def update_location(
    request: Request,
    loc_id: str,
    repo: LocationRepoDep,
    name: str = Form(...),
    location_type: str = Form("storage"),
    address: str = Form(""),
    website: str = Form(""),
    phone: str = Form(""),
):
    dto = UpdateLocationDTO(
        name=name,
        location_type=location_type,
        address=address,
        website=website,
        phone=phone,
    )
    use_case = UpdateLocation(repo)
    use_case.execute(loc_id, dto)
    locations = ListLocations(repo).execute()
    return templates.TemplateResponse(
        request,
        "locations/list.html",
        {"locations": locations},
        headers={"HX-Trigger": "locationChanged"},
    )


@router.delete("/{loc_id}", response_class=HTMLResponse)
def delete_location(loc_id: str, repo: LocationRepoDep):
    use_case = DeleteLocation(repo)
    use_case.execute(loc_id)
    return HTMLResponse(content="", headers={"HX-Trigger": "locationChanged"})
