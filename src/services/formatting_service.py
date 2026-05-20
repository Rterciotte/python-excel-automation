from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

HEADER_FILL = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
HEADER_FONT = Font(color="FFFFFF", bold=True)
THIN_BORDER = Border(
    left=Side(style="thin", color="D9D9D9"),
    right=Side(style="thin", color="D9D9D9"),
    top=Side(style="thin", color="D9D9D9"),
    bottom=Side(style="thin", color="D9D9D9")
)
ALT_ROW_FILL = PatternFill(start_color="F8F9FA", end_color="F8F9FA", fill_type="solid")

def format_excel(file_path):
    workbook = load_workbook(file_path)

    for sheet in workbook.worksheets:
        # IGNORA COMPLETAMENTE A ABA DASHBOARD
        if sheet.title.lower() == "dashboard":
            continue

        # Freeze Panes na aba de dados
        sheet.freeze_panes = "A2"

        # Cabeçalho
        for cell in sheet[1]:
            cell.fill = HEADER_FILL
            cell.font = HEADER_FONT
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = THIN_BORDER

        # Zebra e Linhas
        for row in sheet.iter_rows(min_row=2):
            for cell in row:
                cell.border = THIN_BORDER
                cell.alignment = Alignment(vertical="center")
            if row[0].row % 2 == 0:
                for cell in row:
                    cell.fill = ALT_ROW_FILL

        # Ajuste de largura das colunas automáticas
        for column_cells in sheet.columns:
            max_length = 0
            try:
                column = column_cells[0].column
                column_letter = get_column_letter(column)
            except:
                continue

            for cell in column_cells:
                if cell.row > 950: # Ignora as tabelas de apoio ocultas no cálculo de tamanho
                    continue
                try:
                    if cell.value:
                        max_length = max(max_length, len(str(cell.value)))
                except:
                    pass

            adjusted_width = min(max_length + 5, 40)
            sheet.column_dimensions[column_letter].width = adjusted_width

        # Auto filtro
        sheet.auto_filter.ref = "A1:I" + str(sheet.max_row if sheet.max_row < 950 else 500)

    workbook.save(file_path)