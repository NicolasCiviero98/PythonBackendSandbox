from typing import Protocol, List
from uuid import UUID
from cookbookapi.domain.recipe import Recipe


class RecipeAPI(Protocol):
    """Defines how external clients (REST, CLI, etc.) interact with recipes."""

    def run(self, host: str, port: int) -> None:
        ...

    def list_recipes(self) -> List[Recipe]:
        ...

    def get_recipe(self, recipe_id: UUID) -> Recipe:
        ...

    def add_recipe(self, recipe: Recipe) -> Recipe:
        ...

    def update_recipe(self, recipe: Recipe) -> Recipe:
        ...

    def delete_recipe(self, recipe_id: UUID) -> None:
        ...
