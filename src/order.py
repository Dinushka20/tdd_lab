from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class Order:
    line_items: list
    total: float
    timestamp: datetime
