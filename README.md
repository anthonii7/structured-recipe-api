# Structured Recipe API

Module 5 exercise: a FastAPI project with the recipe endpoints in their own router instead of all in `main.py`.

```
recipe-api/
├── app/
│   ├── __init__.py
│   ├── main.py              ← creates the app, includes the router
│   ├── routers/
│   │   ├── __init__.py
│   │   └── recipes.py       ← GET /recipes, GET /recipes/{id}, POST /recipes
│   └── schemas/
│       ├── __init__.py
│       └── recipe.py        ← RecipeCreate and RecipeResponse (Pydantic)
└── requirements.txt
```

## Run it

```
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs. The endpoints show up under the **recipes** section.

| Method | Path | Does |
|---|---|---|
| GET | `/recipes` | List all recipes |
| GET | `/recipes/{recipe_id}` | One recipe, or 404 if it doesn't exist |
| POST | `/recipes` | Create a recipe (title, cuisine, servings, ingredients), returns it with a new id and status 201 |

Recipes are stored in a list in memory, so anything you add is gone when the server restarts.
