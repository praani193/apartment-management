import pandas as pd
from ..sheets_client import get_sheet

users_sheet = get_sheet("Users")

def get_user_by_email(email):
    data = users_sheet.get_all_records()
    df = pd.DataFrame(data)
    user = df[df['email'] == email]
    return user

def add_user(email, name, apartment_id):
    user = get_user_by_email(email)
    if user.empty:
        users_sheet.append_row([len(users_sheet.get_all_records())+1, name, email, apartment_id])
    else:
        row_index = user.index[0] + 2
        apartments = user.iloc[0]['apartments'].split(',') if user.iloc[0]['apartments'] else []
        if apartment_id not in apartments:
            apartments.append(apartment_id)
            users_sheet.update_cell(row_index, 4, ','.join(apartments))