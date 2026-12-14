from fastapi import FastAPI

from app.routers import recipes

app = FastAPI(
    title="Recipe API",
    description="A structured FastAPI project with a recipes router",
    version="0.1.0",
)

# every route in recipes.py gets /recipes in front of it,
# and shows up under its own "recipes" section in /docs
app.include_router(recipes.router, prefix="/recipes", tags=["recipes"])


@app.get("/")
def root():
    return {"app": "Recipe API", "docs": "/docs"}
