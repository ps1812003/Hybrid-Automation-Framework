from pathlib import Path
from openpyxl import load_workbook

project_root = Path(__file__).resolve().parent

excel_path = project_root / "test_data" / "login_data.xlsx"

print("Checking Path:")
print(excel_path)

print("File Exists:")
print(excel_path.exists())

workbook = load_workbook(excel_path)

print("Excel Loaded Successfully")