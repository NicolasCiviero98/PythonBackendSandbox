from dataclasses import dataclass, field
from typing import List
from .ingredient import Ingredient


@dataclass
class Section:
    name: str
    ingredients: List[Ingredient] = field(default_factory=list)
    steps: List[str] = field(default_factory=list)