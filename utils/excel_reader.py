from openpyxl import load_workbook
from pathlib import Path

def get_login_data():

    project_root = Path(__file__).resolve().parent.parent

    excel_path = project_root / "test_data" / "login_data.xlsx"

    print("Excel Path:", excel_path)

    workbook = load_workbook(excel_path)

    sheet = workbook.active

    data = []

    for row in sheet.iter_rows(
        min_row=2,
        values_only=True
    ):

        data.append(row)

    return data