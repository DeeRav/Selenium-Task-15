from openpyxl import load_workbook
from datetime import datetime

EXCEL_PATH = "testdata/login_data.xlsx"

def get_test_data():
    wb = load_workbook(EXCEL_PATH)
    sheet = wb.active

    data = []
    for row in range(2, sheet.max_row + 1):
        test_id = sheet.cell(row, 1).value
        username = sheet.cell(row, 2).value
        password = sheet.cell(row, 3).value
        data.append((row, test_id, username, password))

    wb.close()
    return data


def write_result(row, result):
    wb = load_workbook(EXCEL_PATH)
    sheet = wb.active

    now = datetime.now()
    sheet.cell(row, 4).value = now.date().isoformat()
    sheet.cell(row, 5).value = now.strftime("%H:%M:%S")
    sheet.cell(row, 7).value = result

    wb.save(EXCEL_PATH)
    wb.close()
