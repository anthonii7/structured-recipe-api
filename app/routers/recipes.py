from fastapi import APIRouter, HTTPException

from app.schemas.recipe import RecipeCreate, RecipeResponse

# prefix and tags are added in main.py when the router gets included
router = APIRouter()

# in-memory storage (no database yet) - resets every time the server restarts
recipes_db: list[dict] = [
    {
        "id": 1,
        "title": "Chicken Tacos",
        "cuisine": "Mexican",
        "servings": 4,
        "ingredients": ["chicken", "tortillas", "onion", "cilantro", "lime"],
    },
    {
        "id": 2,
        "title": "Spaghetti Carbonara",
        "cuisine": "Italian",
        "servings": 2,
        "ingredients": ["spaghetti", "eggs", "pecorino", "guanciale", "black pepper"],
    },
]
next_id: int = 3


@router.get("", response_model=list[RecipeResponse])
def list_recipes():
    return recipes_db


@router.get("/{recipe_id}", response_model=RecipeResponse)
def get_recipe(recipe_id: int):
    for recipe in recipes_db:
        if recipe["id"] == recipe_id:
            return recipe
    raise HTTPException(status_code=404, detail="Recipe not found")


@router.post("", response_model=RecipeResponse, status_code=201)
def create_recipe(recipe: RecipeCreate):
    global next_id
    new_recipe = {"id": next_id, **recipe.model_dump()}
    recipes_db.append(new_recipe)
    next_id += 1
    return new_recipe
