"""Stock management router."""

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse

from app.application.dtos.stock_dto import AdjustStockDTO, RegisterPurchaseDTO
from app.application.use_cases.stock import AdjustStock, CheckStockAlerts, RegisterPurchase
from app.presentation.dependencies import (
    MedicationRepoDep,
    PrescriptionRepoDep,
    StockRepoDep,
)
from app.presentation.template_engine import templates

router = APIRouter(prefix="/stock", tags=["stock"])


@router.get("/", response_class=HTMLResponse)
def stock_overview(
    request: Request,
    stock_repo: StockRepoDep,
    med_repo: MedicationRepoDep,
    presc_repo: PrescriptionRepoDep,
):
    check_alerts = CheckStockAlerts(stock_repo, med_repo, presc_repo)
    forecasts = check_alerts.execute()
    medications = {m.id: m for m in med_repo.list_all()}
    return templates.TemplateResponse(
        request,
        "stock/overview.html",
        {"forecasts": forecasts, "medications": medications},
    )


@router.get("/alerts", response_class=HTMLResponse)
def stock_alerts(
    request: Request,
    stock_repo: StockRepoDep,
    med_repo: MedicationRepoDep,
    presc_repo: PrescriptionRepoDep,
):
    check_alerts = CheckStockAlerts(stock_repo, med_repo, presc_repo)
    forecasts = check_alerts.execute(only_alerts=True)
    return templates.TemplateResponse(request, "stock/alerts.html", {"forecasts": forecasts})


@router.post("/adjust", response_class=HTMLResponse)
def adjust_stock(
    request: Request,
    stock_repo: StockRepoDep,
    med_repo: MedicationRepoDep,
    presc_repo: PrescriptionRepoDep,
    medication_id: str = Form(...),
    amount: float = Form(...),
):
    dto = AdjustStockDTO(medication_id=medication_id, amount=amount)
    use_case = AdjustStock(stock_repo)
    use_case.execute(dto)
    check_alerts = CheckStockAlerts(stock_repo, med_repo, presc_repo)
    forecasts = check_alerts.execute()
    medications = {m.id: m for m in med_repo.list_all()}
    return templates.TemplateResponse(
        request,
        "stock/overview.html",
        {"forecasts": forecasts, "medications": medications},
        headers={"HX-Trigger": "stockChanged"},
    )


@router.post("/purchase", response_class=HTMLResponse)
def register_purchase(
    request: Request,
    stock_repo: StockRepoDep,
    med_repo: MedicationRepoDep,
    presc_repo: PrescriptionRepoDep,
    medication_id: str = Form(...),
    quantity: float = Form(...),
):
    dto = RegisterPurchaseDTO(medication_id=medication_id, quantity=quantity)
    use_case = RegisterPurchase(stock_repo)
    use_case.execute(dto)
    check_alerts = CheckStockAlerts(stock_repo, med_repo, presc_repo)
    forecasts = check_alerts.execute()
    medications = {m.id: m for m in med_repo.list_all()}
    return templates.TemplateResponse(
        request,
        "stock/overview.html",
        {"forecasts": forecasts, "medications": medications},
        headers={"HX-Trigger": "stockChanged"},
    )
