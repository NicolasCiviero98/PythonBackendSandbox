import uvicorn
from fastapi import FastAPI, HTTPException
from typing import List
from uuid import UUID

from cookbookapi.api.base import RecipeAPI
from cookbookapi.domain.recipe import Recipe
from cookbookapi.repositories.base import RecipeRepository


class FastAPICookbookAPI(RecipeAPI):
    def __init__(self, repository: RecipeRepository):
        self.repository = repository
        self.app = FastAPI(title="CookbookAPI")

        @self.app.get("/recipes", response_model=List[Recipe])
        def list_recipes():
            return self.repository.list()

        @self.app.get("/recipes/{recipe_id}", response_model=Recipe)
        def get_recipe(recipe_id: UUID):
            recipe = self.repository.get(recipe_id)
            if not recipe:
                raise HTTPException(status_code=404, detail="Recipe not found")
            return recipe

        @self.app.post("/recipes", response_model=Recipe)
        def add_recipe(recipe: Recipe):
            return self.repository.add(recipe)

        @self.app.put("/recipes/{recipe_id}", response_model=Recipe)
        def update_recipe(recipe_id: UUID, recipe: Recipe):
            if recipe.id != recipe_id:
                raise HTTPException(status_code=400, detail="ID mismatch")
            return self.repository.update(recipe)

        @self.app.delete("/recipes/{recipe_id}")
        def delete_recipe(recipe_id: UUID):
            self.repository.delete(recipe_id)
            return {"status": "deleted"}

    def run(self, host: str, port: int) -> None:
        uvicorn.run(self.app, host=host, port=port)
