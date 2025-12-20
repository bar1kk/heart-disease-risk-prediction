from enum import Enum
from dataclasses import dataclass

class FeatureType(Enum):
    INT = "int"
    FLOAT = "float"
    BOOL = "bool"
    STRING = "string"


@dataclass
class Feature:
    name: str
    type: FeatureType
    label: str
    min: float | None = None
    max: float | None = None
    mean: float | None = None
    values: list[str] | None = None

