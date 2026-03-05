import os

# Google Sheets config
SPREADSHEET_NAME = "ApartmentApp"
SERVICE_ACCOUNT_JSON = os.path.join(os.path.dirname(__file__), "../service_account.json")

# Other settings
INVOICE_FOLDER = os.path.join(os.path.dirname(__file__), "../invoices")