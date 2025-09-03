from __future__ import annotations
from pathlib import Path
from typing import List, Iterable
import uuid

from cookbookapi.domain.recipe import Recipe
from cookbookapi.repositories.base import RecipeRepository
from cookbookapi.utils.json_encoders import dumps, loads


class JsonFileRecipeRepository(RecipeRepository):
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self._recipes: List[Recipe] = []
        self._load()

    def _load(self) -> None:
        if not self.file_path.exists():
            self._recipes = []
            return
        text = self.file_path.read_text(encoding="utf-8")
        data = loads(text)
        self._recipes = [Recipe.from_dict(item) for item in data]

    def _save(self) -> None:
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        payload = [r.to_dict() for r in self._recipes]
        self.file_path.write_text(dumps(payload, indent=2), encoding="utf-8")

    # --- Interface methods ---

    def list(self) -> Iterable[Recipe]:
        return list(self._recipes)

    def get(self, recipe_id: uuid.UUID) -> Recipe:
        for r in self._recipes:
            if r.id == recipe_id:
                return r
        raise KeyError(str(recipe_id))

    def add(self, recipe: Recipe) -> Recipe:
        self._recipes.append(recipe)
        self._save()
        return recipe

    def update(self, recipe: Recipe) -> Recipe:
        for i, r in enumerate(self._recipes):
            if r.id == recipe.id:
                self._recipes[i] = recipe
                self._save()
                return recipe
        raise KeyError(str(recipe.id))

    def delete(self, recipe_id: uuid.UUID) -> None:
        before = len(self._recipes)
        self._recipes = [r for r in self._recipes if r.id != recipe_id]
        if len(self._recipes) == before:
            raise KeyError(str(recipe_id))
        self._save()
