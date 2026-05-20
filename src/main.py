import argparse
from pathlib import Path
from openpyxl import load_workbook

from core.config import INPUT_FOLDER, OUTPUT_FILE
from core.logger import setup_logger

from services.processor_service import process_files
from services.dashboard_service import create_dashboard
from services.chart_service import create_charts
from services.formatting_service import format_excel

logger = setup_logger()

def parse_arguments():
    parser = argparse.ArgumentParser(description="Excel automation tool")
    parser.add_argument("--input", type=str, default=str(INPUT_FOLDER), help="Input folder")
    parser.add_argument("--output", type=str, default=str(OUTPUT_FILE), help="Output report")
    return parser.parse_args()

def main():
    args = parse_arguments()
    input_folder = Path(args.input)
    output_file = Path(args.output)

    logger.info("Starting automation process")

    try:
        # 1. Consolida os dados brutos
        df = process_files(input_folder, logger)

        output_file.parent.mkdir(parents=True, exist_ok=True)

        # 2. Salva a planilha de dados originais
        df.to_excel(output_file, index=False, sheet_name="Sales_Data")

        # 3. Abre o arquivo para construir o Dashboard por cima
        workbook = load_workbook(output_file)

        # 4. Cria a aba Dashboard com os KPIs limpos
        create_dashboard(workbook, df)

        # 5. Adiciona os gráficos
        create_charts(workbook, df)

        # 6. Salva as modificações do workbook antes da estilização global
        workbook.save(output_file)

        # 7. Aplica a formatação geral (zebras, colunas, filtros) apenas nas abas de dados
        format_excel(output_file)

        logger.info("Report generated successfully!")

    except Exception as error:
        logger.exception(error)

if __name__ == "__main__":
    main()