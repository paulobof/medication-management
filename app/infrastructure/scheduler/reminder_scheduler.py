"""APScheduler-based reminder and stock alert scheduler."""

import logging
from datetime import datetime

from apscheduler.schedulers.background import BackgroundScheduler

from app.infrastructure.database.connection import get_engine
from app.infrastructure.repositories import (
    SqlModelLocationRepository,
    SqlModelMedicationRepository,
    SqlModelPrescriptionRepository,
    SqlModelStockRepository,
    SqlModelUserRepository,
)
from app.infrastructure.services.waha_notification_service import WahaNotificationService

logger = logging.getLogger(__name__)

_scheduler: BackgroundScheduler | None = None


def _get_group_id() -> str:
    """Read the stock alert group ID from app_settings."""
    from sqlmodel import Session, text

    try:
        with Session(get_engine()) as session:
            result = session.exec(
                text("SELECT value FROM app_settings WHERE key = :key"),
                {"key": "stock_alert_group_id"},
            ).first()
            return result[0] if result else ""
    except Exception:
        return ""


def _run_dose_reminders() -> None:
    """Check active prescriptions and send due reminders."""
    from sqlmodel import Session

    from app.application.use_cases.notifications import SendDoseReminder

    now = datetime.now()
    current_time = now.strftime("%H:%M")
    logger.info("Checking dose reminders for %s", current_time)

    notification = WahaNotificationService()

    with Session(get_engine()) as session:
        user_repo = SqlModelUserRepository(session)
        med_repo = SqlModelMedicationRepository(session)
        presc_repo = SqlModelPrescriptionRepository(session)
        stock_repo = SqlModelStockRepository(session)
        loc_repo = SqlModelLocationRepository(session)

        use_case = SendDoseReminder(
            notification_service=notification,
            user_repository=user_repo,
            medication_repository=med_repo,
            prescription_repository=presc_repo,
            stock_repository=stock_repo,
            location_repository=loc_repo,
        )

        prescriptions = presc_repo.list_all()
        for presc in prescriptions:
            if not presc.active:
                continue
            slots = [s.strip() for s in presc.time_slots.split(",") if s.strip()]
            if current_time in slots:
                logger.info("Sending reminder for prescription %s", presc.id)
                use_case.execute(presc.id)


def _run_stock_alerts() -> None:
    """Check stock levels and send alerts for medications needing reorder."""
    from sqlmodel import Session

    from app.application.use_cases.notifications import SendStockAlert

    group_id = _get_group_id()
    if not group_id:
        logger.debug("No stock alert group configured, skipping.")
        return

    notification = WahaNotificationService()

    with Session(get_engine()) as session:
        stock_repo = SqlModelStockRepository(session)
        med_repo = SqlModelMedicationRepository(session)
        presc_repo = SqlModelPrescriptionRepository(session)

        use_case = SendStockAlert(
            notification_service=notification,
            stock_repository=stock_repo,
            medication_repository=med_repo,
            prescription_repository=presc_repo,
        )

        count = use_case.execute(group_id)
        if count:
            logger.info("Sent %d stock alert(s)", count)


def start_scheduler() -> None:
    """Start the background scheduler with dose reminders and stock alerts."""
    global _scheduler
    if _scheduler is not None:
        return

    _scheduler = BackgroundScheduler()

    # Check dose reminders every minute
    _scheduler.add_job(
        _run_dose_reminders,
        "cron",
        minute="*",
        id="dose_reminders",
        replace_existing=True,
    )

    # Check stock alerts daily at 09:00
    _scheduler.add_job(
        _run_stock_alerts,
        "cron",
        hour=9,
        minute=0,
        id="stock_alerts",
        replace_existing=True,
    )

    _scheduler.start()
    logger.info("Scheduler started: dose reminders (every min), stock alerts (09:00)")


def stop_scheduler() -> None:
    """Stop the background scheduler."""
    global _scheduler
    if _scheduler is not None:
        _scheduler.shutdown(wait=False)
        _scheduler = None
        logger.info("Scheduler stopped")
