from ..sheets_client import get_sheet
import pandas as pd

apartments_sheet = get_sheet("Apartments")

def check_apartment_exists(apartment_id):
    data = apartments_sheet.get_all_records()
    df = pd.DataFrame(data)
    return not df[df['apartment_id'] == int(apartment_id)].empty