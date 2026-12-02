from openpyxl import load_workbook


class ExcelReader:

    @staticmethod
    def read_data(file_path, sheet_name):
        workbook = load_workbook(file_path, data_only=True)
        sheet = workbook[sheet_name]

        headers = [
            cell.value for cell in sheet[1]
        ]

        data = []

        for row in sheet.iter_rows(min_row=2, values_only=True):
            if not any(value is not None for value in row):
                continue

            data.append(dict(zip(headers, row)))

        workbook.close()
        return data
