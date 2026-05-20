from dataclasses import dataclass


@dataclass
class ReportMetrics:
    total_sales: float
    total_orders: int
    average_ticket: float
    top_product: str
    top_region: str