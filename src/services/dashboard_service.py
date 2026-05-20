from openpyxl.styles import (
    Font,
    PatternFill,
    Alignment,
    Border,
    Side
)

from openpyxl.utils import get_column_letter


TITLE_FILL = PatternFill(
    start_color="111111",
    end_color="111111",
    fill_type="solid"
)

CARD_FILL = PatternFill(
    start_color="1F4E78",
    end_color="1F4E78",
    fill_type="solid"
)

WHITE_FONT = Font(
    color="FFFFFF",
    bold=True
)

TITLE_FONT = Font(
    color="FFFFFF",
    bold=True,
    size=20
)

LABEL_FONT = Font(
    color="FFFFFF",
    bold=True,
    size=12
)

VALUE_FONT = Font(
    color="FFFFFF",
    bold=True,
    size=18
)

THIN_BORDER = Border(
    left=Side(style="thin", color="D9D9D9"),
    right=Side(style="thin", color="D9D9D9"),
    top=Side(style="thin", color="D9D9D9"),
    bottom=Side(style="thin", color="D9D9D9")
)


def create_dashboard(workbook, df):

    if "Dashboard" in workbook.sheetnames:
        del workbook["Dashboard"]

    dashboard = workbook.create_sheet("Dashboard")

    # ==================================================
    # BACKGROUND GRID / WIDTHS
    # ==================================================

    for column in range(1, 30):

        column_letter = get_column_letter(column)

        dashboard.column_dimensions[
            column_letter
        ].width = 14

    # ==================================================
    # TITLE (ALTERADO DE B2:N4 PARA B2:R4 PARA ALINHAR)
    # ==================================================

    dashboard.merge_cells("B2:R4")

    title_cell = dashboard["B2"]

    title_cell.value = "SALES PERFORMANCE DASHBOARD"

    title_cell.fill = TITLE_FILL
    title_cell.font = TITLE_FONT

    title_cell.alignment = Alignment(
        horizontal="center",
        vertical="center"
    )

    # Preenche todas as células do novo intervalo expandido com preto
    for row in dashboard["B2:R4"]:
        for cell in row:
            cell.fill = TITLE_FILL

    # ==================================================
    # METRICS
    # ==================================================

    total_sales = round(df["Total Amount"].sum(), 2)

    total_orders = len(df)

    average_ticket = round(
        df["Total Amount"].mean(),
        2
    )

    top_region = (
        df.groupby("Region")["Total Amount"]
        .sum()
        .idxmax()
    )

    top_product = (
        df.groupby("Product")["Quantity"]
        .sum()
        .idxmax()
    )

    metrics = [
        ("Total Sales", f"${total_sales:,.2f}"),
        ("Total Orders", f"{total_orders:,}"),
        ("Average Ticket", f"${average_ticket:,.2f}"),
        ("Top Region", top_region),
        ("Top Product", top_product),
    ]

    positions = [
        ("B6", "F9"),
        ("H6", "L9"),
        ("N6", "R9"),
        ("B11", "F14"),
        ("H11", "L14"),
    ]

    # ==================================================
    # KPI CARDS
    # ==================================================

    for (label, value), (start, end) in zip(metrics, positions):

        dashboard.merge_cells(f"{start}:{end}")

        cell = dashboard[start]

        cell.value = f"{label}\n\n{value}"

        cell.fill = CARD_FILL
        cell.font = VALUE_FONT

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
            wrap_text=True
        )

        cell.border = THIN_BORDER

        # fill merged area
        for row in dashboard[f"{start}:{end}"]:
            for merged_cell in row:
                merged_cell.fill = CARD_FILL
                merged_cell.border = THIN_BORDER

    # ==================================================
    # ROW HEIGHTS
    # ==================================================

    dashboard.row_dimensions[2].height = 35
    dashboard.row_dimensions[3].height = 35
    dashboard.row_dimensions[4].height = 35

    for row in range(6, 15):
        dashboard.row_dimensions[row].height = 32

    # ==================================================
    # REMOVE GRIDLINES
    # ==================================================

    dashboard.sheet_view.showGridLines = False