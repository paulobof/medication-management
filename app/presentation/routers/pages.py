"""Home/dashboard page router."""

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from app.application.use_cases.stock import CheckStockAlerts
from app.presentation.dependencies import (
    MedicationRepoDep,
    PrescriptionRepoDep,
    StockRepoDep,
    UserRepoDep,
)
from app.presentation.template_engine import templates

router = APIRouter(tags=["pages"])


@router.get("/", response_class=HTMLResponse)
def home(
    request: Request,
    user_repo: UserRepoDep,
    medication_repo: MedicationRepoDep,
    prescription_repo: PrescriptionRepoDep,
    stock_repo: StockRepoDep,
):
    """Dashboard showing per-user medications, stock overview, and alerts."""
    users = user_repo.list_active()
    medications = medication_repo.list_all()
    med_map = {m.id: m for m in medications}

    user_prescriptions = {}
    for user in users:
        prescriptions = prescription_repo.list_by_user(user.id)
        user_prescriptions[user.id] = [
            {
                "prescription": p,
                "medication": med_map.get(p.medication_id),
            }
            for p in prescriptions
            if p.medication_id in med_map
        ]

    check_alerts = CheckStockAlerts(stock_repo, medication_repo, prescription_repo)
    forecasts = check_alerts.execute()

    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "users": users,
            "user_prescriptions": user_prescriptions,
            "forecasts": forecasts,
            "medications": medications,
        },
    )
