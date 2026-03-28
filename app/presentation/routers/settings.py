"""Settings router — general app configuration."""

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse

from app.presentation.dependencies import SessionDep
from app.presentation.template_engine import templates

router = APIRouter(prefix="/settings", tags=["settings"])


@router.get("/", response_class=HTMLResponse)
def settings_page(request: Request, session: SessionDep):
    stock_alert_group_id = _get_setting(session, "stock_alert_group_id") or ""
    return templates.TemplateResponse(
        request,
        "settings/general.html",
        {"stock_alert_group_id": stock_alert_group_id},
    )


@router.post("/", response_class=HTMLResponse)
def update_settings(
    request: Request,
    session: SessionDep,
    stock_alert_group_id: str = Form(""),
):
    _set_setting(session, "stock_alert_group_id", stock_alert_group_id)
    return templates.TemplateResponse(
        request,
        "settings/general.html",
        {"stock_alert_group_id": stock_alert_group_id, "saved": True},
    )


def _get_setting(session, key: str) -> str | None:
    """Get a setting value from the app_settings table."""
    from sqlmodel import text

    try:
        result = session.execute(
            text("SELECT value FROM app_settings WHERE key = :key"), {"key": key}
        ).first()
        return result[0] if result else None
    except Exception:
        return None


def _set_setting(session, key: str, value: str) -> None:
    """Set a setting value in the app_settings table."""
    from sqlmodel import text

    try:
        session.execute(
            text("CREATE TABLE IF NOT EXISTS app_settings (key TEXT PRIMARY KEY, value TEXT)")
        )
        session.execute(
            text("INSERT OR REPLACE INTO app_settings (key, value) VALUES (:key, :value)"),
            {"key": key, "value": value},
        )
        session.commit()
    except Exception:
        session.rollback()
