from __future__ import annotations
from typing import Protocol, Iterable
import uuid
from cookbookapi.domain.recipe import Recipe


class RecipeRepository(Protocol):
    def list(self) -> Iterable[Recipe]:
        ...

    def get(self, recipe_id: uuid.UUID) -> Recipe:
        ...

    def add(self, recipe: Recipe) -> Recipe:
        ...

    def update(self, recipe: Recipe) -> Recipe:
        ...

    def delete(self, recipe_id: uuid.UUID) -> None:
        ...
