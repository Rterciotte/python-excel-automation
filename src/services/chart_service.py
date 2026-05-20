from openpyxl.chart import (
    BarChart,
    PieChart,
    Reference
)

def create_charts(workbook, df):
    
    data_sheet = workbook["Sales_Data"]
    dashboard = workbook["Dashboard"]

    # ==================
    # SALES BY REGION 
    # ==================
    region_data = (
        df.groupby("Region")["Total Amount"]
        .sum()
        .reset_index()
    )

    # We saved the support table at the end of the Sales_Data tab so as not to clutter it
    start_row = 1000

    for index, row in region_data.iterrows():
        data_sheet.cell(
            row=start_row + index,
            column=15, # Coluna O
            value=row["Region"]
        )
        data_sheet.cell(
            row=start_row + index,
            column=16, # Coluna P
            value=float(row["Total Amount"])
        )

    bar_chart = BarChart()
    data = Reference(
        data_sheet,
        min_col=16,
        min_row=start_row,
        max_row=start_row + len(region_data) - 1
    )
    categories = Reference(
        data_sheet,
        min_col=15,
        min_row=start_row,
        max_row=start_row + len(region_data) - 1
    )

    bar_chart.add_data(data)
    bar_chart.set_categories(categories)
    bar_chart.title = "Sales by Region"
    bar_chart.height = 14
    bar_chart.width = 17.5 # Lightly adjusted to balance central space
    bar_chart.legend = None # Removes unnecessary legend

    # ==================================================
    # TOP PRODUCTS (Dados salvos na aba Sales_Data)
    # ==================================================
    product_data = (
        df.groupby("Product")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
        .reset_index()
    )

    product_start_row = 1020

    for index, row in product_data.iterrows():
        data_sheet.cell(
            row=product_start_row + index,
            column=15, # Coluna O
            value=row["Product"]
        )
        data_sheet.cell(
            row=product_start_row + index,
            column=16, # Coluna P
            value=float(row["Quantity"])
        )

    pie_chart = PieChart()
    pie_data = Reference(
        data_sheet,
        min_col=16,
        min_row=product_start_row,
        max_row=product_start_row + len(product_data) - 1
    )
    pie_labels = Reference(
        data_sheet,
        min_col=15,
        min_row=product_start_row,
        max_row=product_start_row + len(product_data) - 1
    )

    pie_chart.add_data(pie_data)
    pie_chart.set_categories(pie_labels)
    pie_chart.title = "Top Products"

    # Keep the caption below to optimize horizontal space
    pie_chart.legend.position = "b"

    # Resize to fit the new space without overflowing to the right
    pie_chart.height = 14
    pie_chart.width = 17.5

    # ==========================
    # ADD CHARTS TO DASHBOARD 
    # =========================
    dashboard.add_chart(bar_chart, "B16")
    dashboard.add_chart(pie_chart, "L16")