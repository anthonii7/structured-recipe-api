from pydantic import BaseModel


class RecipeCreate(BaseModel):
    """What the client sends to make a recipe."""
    title: str
    cuisine: str
    servings: int
    ingredients: list[str]


class RecipeResponse(BaseModel):
    """What the API sends back - same fields plus the id."""
    id: int
    title: str
    cuisine: str
    servings: int
    ingredients: list[str]
