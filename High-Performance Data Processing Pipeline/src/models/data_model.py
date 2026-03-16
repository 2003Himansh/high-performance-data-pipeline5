from dataclasses import dataclass
from typing import Any


@dataclass
class DataItem:

    id: int
    value: Any
    timestamp: float