import gspread
from oauth2client.service_account import ServiceAccountCredentials
from .config import SPREADSHEET_NAME, SERVICE_ACCOUNT_JSON

scope = ["https://spreadsheets.google.com/feeds",'https://www.googleapis.com/auth/drive']

creds = ServiceAccountCredentials.from_json_keyfile_name(SERVICE_ACCOUNT_JSON, scope)
client = gspread.authorize(creds)

# Access sheets
def get_sheet(sheet_name):
    return client.open(SPREADSHEET_NAME).worksheet(sheet_name)