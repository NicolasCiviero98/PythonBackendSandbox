from cookbookapi.api.fastapi_cookbook import FastAPICookbookAPI
from cookbookapi.api.flask_cookbook import FlaskAPI
from cookbookapi.domain.ingredient import Ingredient
from cookbookapi.domain.recipe import Recipe
from cookbookapi.domain.section import Section
from cookbookapi.repositories.json_file import JsonFileRecipeRepository
from cookbookapi import config

def main():
    # Pick repository
    repo = JsonFileRecipeRepository(file_path=config.JSON_RECIPE_FILE)

    # Pick API
    # api = FastAPICookbookAPI(repo)
    api = FlaskAPI(repo)

    # Run (delegates to the implementation)
    api.run(config.API_HOST, config.API_PORT)

if __name__ == "__main__":
    main()
