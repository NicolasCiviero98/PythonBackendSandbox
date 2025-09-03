from typing import Protocol, List
from uuid import UUID
from flask import Flask, request
#from flask_cors import CORS

from cookbookapi.api.base import RecipeAPI
from cookbookapi.domain.recipe import Recipe
from cookbookapi.repositories.base import RecipeRepository


class FlaskAPI(RecipeAPI):

    def __init__(self, repository: RecipeRepository):
        self.repository = repository
        self.app = Flask(__name__)
        #CORS(app)

        def list_recipes(self) -> List[Recipe]:
            pass

        def get_recipe(self, recipe_id: UUID) -> Recipe:
            pass

        def add_recipe(self, recipe: Recipe) -> Recipe:
            pass

        def update_recipe(self, recipe: Recipe) -> Recipe:
            pass

        def delete_recipe(self, recipe_id: UUID) -> None:
            pass
