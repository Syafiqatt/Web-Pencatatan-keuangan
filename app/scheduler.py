from datetime import date, timedelta
from flask import current_app
from app.models import Bill

def remind_bills():
    today = date.today()
    due_soon = Bill.query.filter(
        (Bill.due_date - timedelta(days=Bill.remind_before_days)) == today
    ).all()
    for b in due_soon:
        current_app.logger.info(
            f"[Reminder] Tagihan '{b.name}' jatuh tempo pada {b.due_date}"
        )
