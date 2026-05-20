🇺🇸 English version: [README.md](README.md)

# Python Excel Automation

Ferramenta de automação voltada para consolidação, limpeza, formatação e análise de planilhas Excel utilizando Python.

Este projeto demonstra como fluxos repetitivos de relatórios empresariais podem ser automatizados através de pipelines de processamento de dados, geração de arquivos Excel, dashboards de KPIs e análises automatizadas.

---

## Visão Geral

Muitas empresas ainda gastam horas realizando tarefas manuais como:
- consolidação de planilhas;
- remoção de duplicidades;
- formatação de relatórios;
- cálculo de KPIs;
- geração de análises empresariais.

Este projeto automatiza todo esse fluxo e gera relatórios Excel prontos para uso automaticamente.

---

## Funcionalidades

### Processamento de Dados
- Consolidação automática de múltiplas planilhas
- Remoção de registros duplicados
- Tratamento de dados inconsistentes
- Limpeza de registros inválidos e valores vazios
- Padronização de formatação
- Normalização de datasets empresariais
- Geração de datasets consolidados

### Automação Excel
- Geração automática de relatórios formatados
- Ajuste automático de colunas
- Formatação monetária
- Linhas alternadas
- Congelamento do cabeçalho
- Filtros automáticos
- Estilização profissional do Excel

### Dashboard & Analytics
- Dashboard com KPIs
- Métricas de vendas
- Cálculo de ticket médio
- Produtos mais vendidos
- Análise de desempenho regional
- Geração automática de gráficos
- Gráficos integrados ao Excel

### Logs & Monitoramento
- Sistema centralizado de logs
- Rastreamento da execução
- Tratamento de erros
- Monitoramento do processamento

### Funcionalidades para Desenvolvedores
- Interface via linha de comando (CLI)
- Configuração flexível de entrada/saída
- Arquivo externo de configuração
- Arquitetura modular em camadas
- Estrutura orientada a serviços
- Pipeline reutilizável
- Gerador de dados de exemplo
- Separação de responsabilidades
- Reutilização de regras de negócio

---

## Tecnologias Utilizadas

- Python
- Pandas
- OpenPyXL
- OpenPyXL Charts
- Argparse
- Logging
- Dataclasses

---

## Estrutura do Projeto

```text
python-excel-automation/
│
├── config/
│   └── config.json
│
├── data/
│   ├── raw/
│   └── processed/
│
├── logs/
│   └── app.log
│
├── output/
│   └── consolidated_report.xlsx
│
├── screenshots/
│   ├── dashboard.png
│   ├── charts.png
│   └── report.png
│
├── src/
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── logger.py
│   │
│   ├── models/
│   │   └── report_metrics.py
│   │
│   ├── services/
│   │   ├── cleaning_service.py
│   │   ├── processor_service.py
│   │   ├── dashboard_service.py
│   │   ├── chart_service.py
│   │   └── formatting_service.py
│   │
│   ├── utils/
│   │
│   └── main.py
│
├── generate_sample_data.py
├── requirements.txt
├── README.md
├── README_PTBR.md
└── .gitignore
```

---

## Arquitetura

O projeto segue uma arquitetura modular orientada a serviços.

### Core
Infraestrutura e configurações da aplicação.

### Services
Regras de negócio e fluxos de automação.

### Models
Estruturas de dados e métricas.

### Utils
Funções auxiliares reutilizáveis.

Essa estrutura melhora:
- escalabilidade;
- manutenção;
- legibilidade;
- reutilização de código.

---

## Pipeline de Dados

O projeto segue um fluxo completo inspirado em ETL:

```text
Arquivos Excel Brutos
        ↓
Limpeza de Dados
        ↓
Dados Processados
        ↓
Relatório Consolidado
        ↓
Dashboard & Gráficos
```

### Operações de Limpeza

O pipeline realiza automaticamente:
- remoção de duplicidades;
- limpeza de espaços extras;
- tratamento de valores vazios;
- padronização de capitalização;
- remoção de registros inválidos;
- normalização de dados empresariais.

---

## Configuração

A aplicação utiliza um arquivo externo de configuração:

```text
config/config.json
```

Exemplo:

```json
{
  "input_folder": "data/processed",
  "output_file": "output/consolidated_report.xlsx",
  "sheet_name": "Sales_Data",
  "dashboard_sheet": "Dashboard",
  "top_products_limit": 5
}
```

Essa abordagem melhora:
- manutenção;
- configurabilidade;
- escalabilidade;
- separação de responsabilidades.

---

## Problema Resolvido

Equipes empresariais frequentemente dependem de operações manuais em planilhas para:
- relatórios de vendas;
- consolidação financeira;
- dashboards operacionais;
- controle de estoque;
- geração de KPIs.

Processos manuais são:
- demorados;
- sujeitos a erros;
- repetitivos;
- difíceis de escalar.

Este projeto automatiza esses fluxos utilizando automação Excel com Python.

---

## Exemplo de Entrada

O sistema processa múltiplas planilhas Excel contendo dados empresariais.

### Exemplo de colunas

| Order ID | Date | Customer Name | Product | Category | Quantity | Unit Price | Total Amount | Region |
|---|---|---|---|---|---|---|---|---|

---

## Exemplo de Saída

O relatório Excel gerado inclui:

### Planilha Consolidada
- unificação de planilhas
- limpeza de dados
- remoção de duplicidades
- formatação automática
- tabelas organizadas

### Dashboard de KPIs
- total de vendas
- total de pedidos
- ticket médio
- produtos mais vendidos
- desempenho regional

### Gráficos
- vendas por região
- vendas por categoria
- análise de produtos

---

## Demonstração

![Demo](screenshots/demo.gif)

---

## Screenshots

### Relatório Consolidado

![Relatório Consolidado](screenshots/report.png)

### Dashboard de KPIs

![Dashboard](screenshots/dashboard.png)

### Gráficos Automatizados

![Charts](screenshots/charts.png)

---

## Instalação

Clone o repositório:

```bash
git clone https://github.com/yourusername/python-excel-automation.git
```

Entre na pasta do projeto:

```bash
cd python-excel-automation
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

---

## Gerar Dados de Exemplo

Gerar planilhas empresariais brutas realistas:

```bash
python generate_sample_data.py
```

Esse comando cria automaticamente planilhas empresariais realistas e intencionalmente inconsistentes para testes e demonstrações.

---

## Executar o Projeto

### Execução básica

```bash
python src/main.py
```

### Execução personalizada com argumentos CLI

```bash
python src/main.py --input data/processed --output output/report.xlsx
```

---

## Fluxo de Processamento

O pipeline de automação irá:

1. carregar arquivos Excel brutos;
2. limpar dados inconsistentes;
3. remover registros duplicados;
4. padronizar campos empresariais;
5. consolidar datasets;
6. gerar dashboards e gráficos;
7. exportar um relatório Excel pronto para uso.

---

## Argumentos Disponíveis

| Argumento | Descrição |
|---|---|
| --input | Pasta contendo arquivos Excel |
| --output | Caminho do relatório Excel gerado |

---

## Exemplo de Saída no Terminal

```text
2026-05-19 22:14:11 - INFO - Starting Excel automation process
2026-05-19 22:14:11 - INFO - Found 3 Excel files
2026-05-19 22:14:11 - INFO - Processing file: sales_january.xlsx
2026-05-19 22:14:12 - INFO - Duplicates removed: 12
2026-05-19 22:14:12 - INFO - Creating dashboard
2026-05-19 22:14:13 - INFO - Creating charts
2026-05-19 22:14:13 - INFO - Report generated successfully
```

---

## Funcionalidades do Excel Gerado

O relatório exportado possui:
- cabeçalhos formatados
- ajuste automático de colunas
- filtros automáticos
- congelamento do cabeçalho
- formatação monetária
- linhas alternadas
- dashboard de KPIs
- gráficos integrados
- visual corporativo

---

## Logs

Os logs de execução são armazenados automaticamente em:

```text
logs/app.log
```

Exemplo:

```text
2026-05-19 22:14:11 - INFO - Processing file sales_january.xlsx
2026-05-19 22:14:12 - INFO - Removed 12 duplicate rows
2026-05-19 22:14:13 - INFO - Report exported successfully
```

---

## Práticas de Engenharia de Software

- Arquitetura modular
- Separação de responsabilidades
- Sistema centralizado de logs
- Serviços reutilizáveis
- Execução configurável
- Tratamento de erros
- Organização limpa do código

---

## Melhorias Futuras

- Exportação PDF
- Envio automático por email
- Dashboard interativo
- Interface web
- Execução agendada
- Integração com cloud storage
- Integração com banco de dados
- Suporte Docker
- Integração REST API
- Integração com BI dashboards
- Testes automatizados
- Pipelines CI/CD
- Suporte a variáveis de ambiente

---

## Possíveis Aplicações

Este projeto pode ser adaptado para:
- relatórios financeiros
- controle de estoque
- rotinas contábeis
- dashboards operacionais
- consolidação de vendas
- pipelines de Business Intelligence
- automação analítica
- relatórios empresariais

---

## Autor

Desenvolvido por Rogério Terciotte

Desenvolvedor backend e automação com foco em:
- automação com Python
- extração de dados
- APIs
- sistemas backend
- automação de processos empresariais

---

## Licença

Projeto disponível para fins educacionais e de portfólio.