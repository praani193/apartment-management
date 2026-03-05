from ..sheets_client import get_sheet
import pandas as pd
from datetime import datetime

expenses_sheet = get_sheet("Expenses")
participants_sheet = get_sheet("ExpenseParticipants")


def add_expense(apartment_id, payer_email, total_amount, description, participants):
    expense_id = len(expenses_sheet.get_all_records()) + 1
    date = datetime.now().strftime("%Y-%m-%d")
    expenses_sheet.append_row([expense_id, apartment_id, payer_email, total_amount, description, date])

    share = float(total_amount) / len(participants)
    for user_email in participants:
        participants_sheet.append_row([expense_id, user_email, share, "NO"])
    return expense_id