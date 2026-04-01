from dataclasses import dataclass
from typing import List

@dataclass
class Dessert:
    title: str
    ingredients: List[str]
    steps: List[str]
    url: str

    def __str__(self):
        return f"{self.title} ({len(self.ingredients)} інгредієнтів, {len(self.steps)} кроків) - {self.url}"