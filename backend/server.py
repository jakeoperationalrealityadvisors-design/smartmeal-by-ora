from fastapi import FastAPI, APIRouter, HTTPException, Request, Response, Depends
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime, timezone, timedelta
import httpx
import re

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Create the main app
app = FastAPI(title="SmartMeal API")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ==================== PYDANTIC MODELS ====================

# Auth Models
class User(BaseModel):
    user_id: str
    email: str
    name: str
    picture: Optional[str] = None
    subscription_status: str = "free"
    household_id: Optional[str] = None
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class UserSession(BaseModel):
    user_id: str
    session_token: str
    expires_at: datetime
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class SessionRequest(BaseModel):
    session_id: str

# Household Models
class Household(BaseModel):
    household_id: str = Field(default_factory=lambda: f"hh_{uuid.uuid4().hex[:12]}")
    name: str
    owner_id: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class HouseholdMember(BaseModel):
    household_id: str
    user_id: str
    role: str = "member"

class HouseholdCreate(BaseModel):
    name: str

# Recipe Models
class RecipeIngredient(BaseModel):
    ingredient_name: str
    quantity: float
    unit: str

class RecipeStep(BaseModel):
    step_number: int
    instruction: str
    timer_seconds: Optional[int] = None  # Optional timer for this step

class Recipe(BaseModel):
    recipe_id: str = Field(default_factory=lambda: f"recipe_{uuid.uuid4().hex[:12]}")
    title: str
    description: str
    image_url: str
    prep_time: int
    cook_time: int
    servings: int
    difficulty: str
    category: str
    cuisine: str
    # New taxonomy fields
    origin: Optional[str] = None  # e.g., "American", "Italian", "Asian"
    meal_type: Optional[str] = None  # e.g., "breakfast", "lunch", "dinner", "snack"
    item_type: Optional[str] = None  # e.g., "main course", "side dish", "appetizer", "dessert"
    diet_tags: List[str] = []
    instructions: List[str]  # Legacy support
    steps: List[RecipeStep] = []  # New step-by-step with timers
    ingredients: List[RecipeIngredient]
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# Meal Plan Models
class MealPlan(BaseModel):
    meal_plan_id: str = Field(default_factory=lambda: f"mp_{uuid.uuid4().hex[:12]}")
    household_id: str
    recipe_id: str
    date: str
    meal_type: str = "dinner"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class MealPlanCreate(BaseModel):
    recipe_id: str
    date: str
    meal_type: str = "dinner"

# Grocery List Models
class GroceryItem(BaseModel):
    item_id: str = Field(default_factory=lambda: f"gi_{uuid.uuid4().hex[:12]}")
    ingredient_name: str
    quantity: float
    unit: str
    section: str = "other"
    checked: bool = False

class GroceryList(BaseModel):
    grocery_list_id: str = Field(default_factory=lambda: f"gl_{uuid.uuid4().hex[:12]}")
    household_id: str
    items: List[GroceryItem]
    week_start: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

# Pantry Models
class PantryItem(BaseModel):
    pantry_id: str = Field(default_factory=lambda: f"pantry_{uuid.uuid4().hex[:12]}")
    household_id: str
    ingredient_name: str
    quantity: float
    unit: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class PantryItemCreate(BaseModel):
    ingredient_name: str
    quantity: float
    unit: str

# Collection Models
class Collection(BaseModel):
    collection_id: str = Field(default_factory=lambda: f"col_{uuid.uuid4().hex[:12]}")
    user_id: str
    title: str
    recipe_ids: List[str] = []
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class CollectionCreate(BaseModel):
    title: str

# Ingredient Substitution Models
class IngredientSubstitution(BaseModel):
    original: str
    substitutes: List[str]

# Ingredient Alias Model (for normalization)
class IngredientAlias(BaseModel):
    alias: str
    canonical_name: str

# Ingredient Section Mapping Model
class IngredientSection(BaseModel):
    ingredient: str
    section: str

# SmartShop Integration
class SmartShopPayload(BaseModel):
    items: List[dict]

# Recipe Import
class RecipeImportRequest(BaseModel):
    text: str

# ==================== AUTH HELPERS ====================

async def get_current_user(request: Request) -> User:
    """Get current user from session token"""
    session_token = request.cookies.get("session_token")
    if not session_token:
        auth_header = request.headers.get("Authorization")
        if auth_header and auth_header.startswith("Bearer "):
            session_token = auth_header.split(" ")[1]
    
    if not session_token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    session = await db.user_sessions.find_one(
        {"session_token": session_token},
        {"_id": 0}
    )
    
    if not session:
        raise HTTPException(status_code=401, detail="Invalid session")
    
    expires_at = session["expires_at"]
    if isinstance(expires_at, str):
        expires_at = datetime.fromisoformat(expires_at)
    if expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)
    if expires_at < datetime.now(timezone.utc):
        raise HTTPException(status_code=401, detail="Session expired")
    
    user = await db.users.find_one(
        {"user_id": session["user_id"]},
        {"_id": 0}
    )
    
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    
    return User(**user)

async def get_user_household(user: User) -> Optional[str]:
    """Get user's household ID"""
    if user.household_id:
        return user.household_id
    
    member = await db.household_members.find_one(
        {"user_id": user.user_id},
        {"_id": 0}
    )
    return member["household_id"] if member else None

# ==================== AUTH ENDPOINTS ====================

@api_router.post("/auth/session")
async def exchange_session(request: SessionRequest, response: Response):
    """Exchange session_id for session_token"""
    try:
        async with httpx.AsyncClient() as client_http:
            resp = await client_http.get(
                "https://demobackend.emergentagent.com/auth/v1/env/oauth/session-data",
                headers={"X-Session-ID": request.session_id}
            )
            
            if resp.status_code != 200:
                raise HTTPException(status_code=401, detail="Invalid session ID")
            
            data = resp.json()
            
            user_id = f"user_{uuid.uuid4().hex[:12]}"
            existing_user = await db.users.find_one(
                {"email": data["email"]},
                {"_id": 0}
            )
            
            if existing_user:
                user_id = existing_user["user_id"]
                await db.users.update_one(
                    {"user_id": user_id},
                    {"$set": {
                        "name": data.get("name", ""),
                        "picture": data.get("picture", "")
                    }}
                )
            else:
                new_user = {
                    "user_id": user_id,
                    "email": data["email"],
                    "name": data.get("name", ""),
                    "picture": data.get("picture", ""),
                    "subscription_status": "free",
                    "household_id": None,
                    "created_at": datetime.now(timezone.utc).isoformat()
                }
                await db.users.insert_one(new_user)
            
            session_token = data.get("session_token", f"st_{uuid.uuid4().hex}")
            expires_at = datetime.now(timezone.utc) + timedelta(days=7)
            
            await db.user_sessions.delete_many({"user_id": user_id})
            await db.user_sessions.insert_one({
                "user_id": user_id,
                "session_token": session_token,
                "expires_at": expires_at.isoformat(),
                "created_at": datetime.now(timezone.utc).isoformat()
            })
            
            response.set_cookie(
                key="session_token",
                value=session_token,
                httponly=True,
                secure=True,
                samesite="none",
                path="/",
                max_age=7*24*60*60
            )
            
            user = await db.users.find_one(
                {"user_id": user_id},
                {"_id": 0}
            )
            
            return {"success": True, "user": user}
            
    except httpx.RequestError as e:
        logger.error(f"Auth request error: {e}")
        raise HTTPException(status_code=500, detail="Authentication service error")

@api_router.get("/auth/me")
async def get_me(user: User = Depends(get_current_user)):
    """Get current authenticated user"""
    return user.model_dump()

@api_router.post("/auth/logout")
async def logout(request: Request, response: Response):
    """Logout user"""
    session_token = request.cookies.get("session_token")
    if session_token:
        await db.user_sessions.delete_many({"session_token": session_token})
    
    response.delete_cookie(key="session_token", path="/")
    return {"success": True}

# ==================== HOUSEHOLD ENDPOINTS ====================

@api_router.post("/households", response_model=dict)
async def create_household(data: HouseholdCreate, user: User = Depends(get_current_user)):
    """Create a new household"""
    household = Household(
        name=data.name,
        owner_id=user.user_id
    )
    
    await db.households.insert_one(household.model_dump())
    
    await db.household_members.insert_one({
        "household_id": household.household_id,
        "user_id": user.user_id,
        "role": "owner"
    })
    
    await db.users.update_one(
        {"user_id": user.user_id},
        {"$set": {"household_id": household.household_id}}
    )
    
    return {"household_id": household.household_id, "name": household.name}

@api_router.get("/households/me")
async def get_my_household(user: User = Depends(get_current_user)):
    """Get current user's household"""
    household_id = await get_user_household(user)
    if not household_id:
        return None
    
    household = await db.households.find_one(
        {"household_id": household_id},
        {"_id": 0}
    )
    return household

# ==================== RECIPE ENDPOINTS ====================

@api_router.get("/recipes")
async def get_recipes(
    search: Optional[str] = None,
    category: Optional[str] = None,
    cuisine: Optional[str] = None,
    diet: Optional[str] = None,
    max_time: Optional[int] = None,
    difficulty: Optional[str] = None,
    origin: Optional[str] = None,
    meal_type: Optional[str] = None,
    item_type: Optional[str] = None,
    limit: int = 50,
    skip: int = 0
):
    """Get recipes with filters including new taxonomy"""
    query = {}
    
    if search:
        query["$or"] = [
            {"title": {"$regex": search, "$options": "i"}},
            {"description": {"$regex": search, "$options": "i"}}
        ]
    
    if category:
        query["category"] = {"$regex": category, "$options": "i"}
    
    if cuisine:
        query["cuisine"] = {"$regex": cuisine, "$options": "i"}
    
    if diet:
        query["diet_tags"] = diet
    
    if max_time:
        query["$expr"] = {"$lte": [{"$add": ["$prep_time", "$cook_time"]}, max_time]}
    
    if difficulty:
        query["difficulty"] = difficulty
    
    # New taxonomy filters
    if origin:
        query["origin"] = {"$regex": origin, "$options": "i"}
    
    if meal_type:
        query["meal_type"] = {"$regex": meal_type, "$options": "i"}
    
    if item_type:
        query["item_type"] = {"$regex": item_type, "$options": "i"}
    
    recipes = await db.recipes.find(query, {"_id": 0}).skip(skip).limit(limit).to_list(limit)
    total = await db.recipes.count_documents(query)
    
    return {"recipes": recipes, "total": total}

@api_router.get("/recipes/{recipe_id}")
async def get_recipe(recipe_id: str):
    """Get single recipe by ID"""
    recipe = await db.recipes.find_one(
        {"recipe_id": recipe_id},
        {"_id": 0}
    )
    
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    
    # OPTIMIZED: Batch fetch substitutions instead of N+1 queries
    ingredient_names = [ing["ingredient_name"].lower() for ing in recipe.get("ingredients", [])]
    all_subs = await db.ingredient_substitutions.find(
        {"original": {"$regex": "|".join(ingredient_names), "$options": "i"}},
        {"_id": 0}
    ).to_list(100)
    
    # Create lookup map for O(1) access
    subs_map = {sub["original"].lower(): sub["substitutes"] for sub in all_subs}
    
    substitutions = []
    for ing in recipe.get("ingredients", []):
        ing_lower = ing["ingredient_name"].lower()
        # Check for exact or partial match
        for original, subs in subs_map.items():
            if ing_lower in original or original in ing_lower:
                substitutions.append({
                    "original": ing["ingredient_name"],
                    "substitutes": subs
                })
                break
    
    return {"recipe": recipe, "substitutions": substitutions}

@api_router.get("/recipes/categories/list")
async def get_categories():
    """Get unique recipe categories and taxonomy options"""
    categories = await db.recipes.distinct("category")
    cuisines = await db.recipes.distinct("cuisine")
    diets = await db.recipes.distinct("diet_tags")
    difficulties = await db.recipes.distinct("difficulty")
    # New taxonomy fields
    origins = await db.recipes.distinct("origin")
    meal_types = await db.recipes.distinct("meal_type")
    item_types = await db.recipes.distinct("item_type")
    
    return {
        "categories": categories,
        "cuisines": cuisines,
        "diets": diets,
        "difficulties": difficulties,
        "origins": [o for o in origins if o],  # Filter out None values
        "meal_types": [m for m in meal_types if m],
        "item_types": [i for i in item_types if i]
    }

# ==================== MEAL PLAN ENDPOINTS ====================

@api_router.get("/meal-plans")
async def get_meal_plans(
    week_start: Optional[str] = None,
    user: User = Depends(get_current_user)
):
    """Get meal plans for the week"""
    household_id = await get_user_household(user)
    if not household_id:
        return {"meal_plans": []}
    
    query = {"household_id": household_id}
    
    if week_start:
        start = datetime.fromisoformat(week_start)
        end = start + timedelta(days=7)
        query["date"] = {
            "$gte": week_start,
            "$lt": end.strftime("%Y-%m-%d")
        }
    
    meal_plans = await db.meal_plans.find(query, {"_id": 0}).to_list(100)
    
    for mp in meal_plans:
        recipe = await db.recipes.find_one(
            {"recipe_id": mp["recipe_id"]},
            {"_id": 0, "title": 1, "image_url": 1, "prep_time": 1, "cook_time": 1}
        )
        mp["recipe"] = recipe
    
    return {"meal_plans": meal_plans}

@api_router.post("/meal-plans")
async def add_to_meal_plan(data: MealPlanCreate, user: User = Depends(get_current_user)):
    """Add recipe to meal plan"""
    household_id = await get_user_household(user)
    if not household_id:
        household = Household(name=f"{user.name}'s Household", owner_id=user.user_id)
        await db.households.insert_one(household.model_dump())
        await db.household_members.insert_one({
            "household_id": household.household_id,
            "user_id": user.user_id,
            "role": "owner"
        })
        await db.users.update_one(
            {"user_id": user.user_id},
            {"$set": {"household_id": household.household_id}}
        )
        household_id = household.household_id
    
    meal_plan = MealPlan(
        household_id=household_id,
        recipe_id=data.recipe_id,
        date=data.date,
        meal_type=data.meal_type
    )
    
    await db.meal_plans.insert_one(meal_plan.model_dump())
    return {"meal_plan_id": meal_plan.meal_plan_id}

@api_router.delete("/meal-plans/{meal_plan_id}")
async def remove_from_meal_plan(meal_plan_id: str, user: User = Depends(get_current_user)):
    """Remove recipe from meal plan"""
    household_id = await get_user_household(user)
    
    result = await db.meal_plans.delete_one({
        "meal_plan_id": meal_plan_id,
        "household_id": household_id
    })
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Meal plan not found")
    
    return {"success": True}

# ==================== GROCERY LIST ENDPOINTS ====================

STORE_SECTIONS = {
    "produce": ["lettuce", "tomato", "onion", "garlic", "pepper", "carrot", "broccoli", "spinach", "cucumber", "celery", "mushroom", "zucchini", "potato", "avocado", "lemon", "lime", "apple", "banana", "orange", "berry", "grape", "melon", "basil", "cilantro", "parsley", "thyme", "rosemary", "oregano", "ginger", "shallot", "scallion", "green onion", "kale", "cabbage", "cauliflower", "eggplant", "squash", "asparagus", "corn", "peas", "beans", "snap peas"],
    "meat": ["chicken", "beef", "pork", "turkey", "lamb", "bacon", "sausage", "ground", "steak", "fish", "salmon", "shrimp", "tuna", "prosciutto", "ham", "duck", "veal", "ribs", "brisket", "meatball", "clam", "crab", "lobster", "scallop", "guanciale", "pancetta"],
    "dairy": ["milk", "cheese", "butter", "cream", "yogurt", "egg", "sour cream", "mozzarella", "parmesan", "cheddar", "feta", "ricotta", "gruyere", "pecorino", "brie", "goat cheese", "cream cheese", "mascarpone", "half and half", "whipping cream", "cottage cheese"],
    "pantry": ["rice", "pasta", "flour", "sugar", "salt", "pepper", "oil", "vinegar", "sauce", "broth", "stock", "beans", "lentil", "spice", "herb", "soy sauce", "fish sauce", "honey", "maple syrup", "molasses", "cornstarch", "baking powder", "baking soda", "yeast", "vanilla", "cocoa", "chocolate", "nut", "seed", "tahini", "hummus", "olive oil", "vegetable oil", "sesame oil", "coconut oil", "wine", "vodka", "breadcrumb", "panko", "cracker", "oat", "cereal", "granola", "canned", "tomato paste", "tomato sauce", "crushed tomato", "diced tomato", "chickpea", "black bean", "kidney bean", "curry", "garam masala", "cumin", "paprika", "turmeric", "cinnamon", "nutmeg", "clove", "allspice", "cayenne", "chili", "hot sauce", "mustard", "ketchup", "mayonnaise", "relish", "pickle", "olive", "caper", "sun-dried tomato", "artichoke", "anchovy", "pesto", "sriracha", "hoisin", "teriyaki", "worcestershire"],
    "frozen": ["frozen", "ice cream", "sorbet", "frozen vegetable", "frozen fruit", "frozen pizza", "frozen dinner"],
    "bakery": ["bread", "roll", "bun", "tortilla", "pita", "naan", "bagel", "croissant", "baguette", "ciabatta", "sourdough", "english muffin", "wrap", "flatbread", "crouton"],
    "beverages": ["juice", "soda", "water", "coffee", "tea", "lemonade", "smoothie", "wine", "beer", "sparkling water", "coconut water", "almond milk", "oat milk", "soy milk"]
}

# Ingredient aliases for normalization
INGREDIENT_ALIASES = {
    "garlic cloves": "garlic",
    "garlic clove": "garlic",
    "minced garlic": "garlic",
    "crushed garlic": "garlic",
    "fresh garlic": "garlic",
    "onions": "onion",
    "yellow onion": "onion",
    "white onion": "onion",
    "red onions": "red onion",
    "green onions": "green onion",
    "scallions": "green onion",
    "spring onions": "green onion",
    "tomatoes": "tomato",
    "roma tomato": "tomato",
    "plum tomato": "tomato",
    "cherry tomatoes": "cherry tomato",
    "grape tomatoes": "cherry tomato",
    "potatoes": "potato",
    "russet potato": "potato",
    "yukon gold potato": "potato",
    "sweet potatoes": "sweet potato",
    "carrots": "carrot",
    "baby carrots": "carrot",
    "bell peppers": "bell pepper",
    "red bell pepper": "bell pepper",
    "green bell pepper": "bell pepper",
    "yellow bell pepper": "bell pepper",
    "lemons": "lemon",
    "lemon juice": "lemon",
    "fresh lemon juice": "lemon",
    "limes": "lime",
    "lime juice": "lime",
    "fresh lime juice": "lime",
    "eggs": "egg",
    "large eggs": "egg",
    "large egg": "egg",
    "whole egg": "egg",
    "chicken breasts": "chicken breast",
    "boneless chicken breast": "chicken breast",
    "skinless chicken breast": "chicken breast",
    "chicken thighs": "chicken thigh",
    "boneless chicken thigh": "chicken thigh",
    "ground beef": "ground beef",
    "lean ground beef": "ground beef",
    "minced beef": "ground beef",
    "olive oil": "olive oil",
    "extra virgin olive oil": "olive oil",
    "evoo": "olive oil",
    "unsalted butter": "butter",
    "salted butter": "butter",
    "fresh parsley": "parsley",
    "flat leaf parsley": "parsley",
    "italian parsley": "parsley",
    "fresh cilantro": "cilantro",
    "coriander leaves": "cilantro",
    "fresh basil": "basil",
    "thai basil": "thai basil",
    "fresh thyme": "thyme",
    "dried thyme": "thyme",
    "fresh rosemary": "rosemary",
    "dried rosemary": "rosemary",
    "fresh oregano": "oregano",
    "dried oregano": "oregano",
    "fresh dill": "dill",
    "dried dill": "dill",
    "fresh ginger": "ginger",
    "ginger root": "ginger",
    "minced ginger": "ginger",
    "ground ginger": "ginger powder",
    "all-purpose flour": "flour",
    "ap flour": "flour",
    "plain flour": "flour",
    "bread flour": "flour",
    "whole wheat flour": "whole wheat flour",
    "kosher salt": "salt",
    "sea salt": "salt",
    "table salt": "salt",
    "black pepper": "pepper",
    "ground black pepper": "pepper",
    "freshly ground pepper": "pepper",
    "white pepper": "white pepper",
    "heavy cream": "heavy cream",
    "heavy whipping cream": "heavy cream",
    "whipping cream": "heavy cream",
    "sour cream": "sour cream",
    "light sour cream": "sour cream",
    "greek yogurt": "yogurt",
    "plain yogurt": "yogurt",
    "parmesan cheese": "parmesan",
    "parmigiano reggiano": "parmesan",
    "grated parmesan": "parmesan",
    "shredded parmesan": "parmesan",
    "mozzarella cheese": "mozzarella",
    "fresh mozzarella": "fresh mozzarella",
    "shredded mozzarella": "mozzarella",
    "cheddar cheese": "cheddar",
    "sharp cheddar": "cheddar",
    "shredded cheddar": "cheddar",
    "feta cheese": "feta",
    "crumbled feta": "feta",
    "ricotta cheese": "ricotta",
    "whole milk ricotta": "ricotta",
    "pecorino romano": "pecorino",
    "grated pecorino": "pecorino",
    "gruyere cheese": "gruyere",
    "shredded gruyere": "gruyere",
    "vegetable broth": "vegetable broth",
    "veggie broth": "vegetable broth",
    "vegetable stock": "vegetable broth",
    "chicken broth": "chicken broth",
    "chicken stock": "chicken broth",
    "beef broth": "beef broth",
    "beef stock": "beef broth",
    "low sodium broth": "broth",
    "spaghetti": "spaghetti",
    "spaghetti pasta": "spaghetti",
    "penne pasta": "penne",
    "fettuccine": "fettuccine",
    "linguine": "linguine",
    "angel hair pasta": "angel hair",
    "lasagna noodles": "lasagna noodles",
    "egg noodles": "egg noodles",
    "white rice": "rice",
    "long grain rice": "rice",
    "jasmine rice": "jasmine rice",
    "basmati rice": "basmati rice",
    "brown rice": "brown rice",
    "arborio rice": "arborio rice",
    "soy sauce": "soy sauce",
    "low sodium soy sauce": "soy sauce",
    "tamari": "soy sauce",
    "fish sauce": "fish sauce",
    "oyster sauce": "oyster sauce",
    "hoisin sauce": "hoisin sauce",
    "sriracha": "sriracha",
    "hot sauce": "hot sauce",
    "tobasco": "hot sauce",
    "franks hot sauce": "hot sauce",
    "marinara sauce": "marinara",
    "tomato sauce": "tomato sauce",
    "canned tomatoes": "crushed tomatoes",
    "crushed tomatoes": "crushed tomatoes",
    "diced tomatoes": "diced tomatoes",
    "canned diced tomatoes": "diced tomatoes",
    "tomato paste": "tomato paste",
    "sun-dried tomatoes": "sun-dried tomatoes",
    "sundried tomatoes": "sun-dried tomatoes",
    "coconut milk": "coconut milk",
    "full fat coconut milk": "coconut milk",
    "lite coconut milk": "coconut milk",
    "coconut cream": "coconut cream",
    "red wine": "red wine",
    "dry red wine": "red wine",
    "white wine": "white wine",
    "dry white wine": "white wine",
    "cooking wine": "white wine",
}

def normalize_ingredient(name: str) -> str:
    """Normalize ingredient name using aliases"""
    lower_name = name.lower().strip()
    return INGREDIENT_ALIASES.get(lower_name, lower_name)

def get_store_section(ingredient_name: str) -> str:
    """Determine store section for ingredient"""
    lower_name = ingredient_name.lower()
    for section, keywords in STORE_SECTIONS.items():
        for keyword in keywords:
            if keyword in lower_name:
                return section
    return "other"

def normalize_unit(unit: str, quantity: float) -> tuple:
    """Normalize units for aggregation"""
    unit_lower = unit.lower().strip()
    
    unit_map = {
        "tbsp": "tablespoons",
        "tablespoon": "tablespoons",
        "tsp": "teaspoons",
        "teaspoon": "teaspoons",
        "c": "cups",
        "cup": "cups",
        "lb": "lbs",
        "pound": "lbs",
        "oz": "oz",
        "ounce": "oz",
        "g": "grams",
        "gram": "grams",
        "kg": "kg",
        "kilogram": "kg",
        "ml": "ml",
        "milliliter": "ml",
        "l": "liters",
        "liter": "liters",
        "clove": "cloves",
        "piece": "pieces",
        "slice": "slices",
        "can": "cans",
        "jar": "jars",
        "bottle": "bottles",
        "package": "packages",
        "bunch": "bunches",
        "head": "heads"
    }
    
    normalized = unit_map.get(unit_lower, unit_lower)
    if not normalized.endswith('s') and quantity > 1 and normalized not in ['oz', 'ml', 'kg']:
        normalized += 's'
    
    return normalized

@api_router.post("/grocery-lists/generate")
async def generate_grocery_list(
    week_start: str,
    user: User = Depends(get_current_user)
):
    """Generate grocery list from meal plans"""
    household_id = await get_user_household(user)
    if not household_id:
        return {"items": [], "message": "No household found"}
    
    start = datetime.fromisoformat(week_start)
    end = start + timedelta(days=7)
    
    meal_plans = await db.meal_plans.find({
        "household_id": household_id,
        "date": {
            "$gte": week_start,
            "$lt": end.strftime("%Y-%m-%d")
        }
    }).to_list(100)
    
    # OPTIMIZED: Batch fetch all recipes instead of N+1 queries
    recipe_ids = [mp["recipe_id"] for mp in meal_plans]
    recipes_list = await db.recipes.find(
        {"recipe_id": {"$in": recipe_ids}},
        {"_id": 0}
    ).to_list(100)
    
    # Create lookup map for O(1) access
    recipes_map = {r["recipe_id"]: r for r in recipes_list}
    
    ingredients_map = {}
    
    for mp in meal_plans:
        recipe = recipes_map.get(mp["recipe_id"])
        
        if recipe:
            for ing in recipe.get("ingredients", []):
                # Normalize ingredient name using aliases
                original_name = ing["ingredient_name"]
                normalized_name = normalize_ingredient(original_name)
                key = normalized_name.lower().strip()
                
                if key in ingredients_map:
                    if ingredients_map[key]["unit"] == ing["unit"]:
                        ingredients_map[key]["quantity"] += ing["quantity"]
                    else:
                        # Different units - still add, let user decide
                        ingredients_map[key]["quantity"] += ing["quantity"]
                else:
                    ingredients_map[key] = {
                        "ingredient_name": normalized_name.title(),
                        "quantity": ing["quantity"],
                        "unit": ing["unit"],
                        "section": get_store_section(normalized_name)
                    }
    
    pantry_items = await db.pantry_items.find(
        {"household_id": household_id},
        {"_id": 0}
    ).to_list(1000)
    
    # Also normalize pantry items for comparison
    pantry_names = {normalize_ingredient(p["ingredient_name"]).lower().strip() for p in pantry_items}
    
    grocery_items = []
    for key, ing in ingredients_map.items():
        if key not in pantry_names:
            grocery_items.append(GroceryItem(
                ingredient_name=ing["ingredient_name"],
                quantity=ing["quantity"],
                unit=normalize_unit(ing["unit"], ing["quantity"]),
                section=ing["section"]
            ).model_dump())
    
    grocery_items.sort(key=lambda x: x["section"])
    
    grocery_list = GroceryList(
        household_id=household_id,
        items=grocery_items,
        week_start=week_start
    )
    
    await db.grocery_lists.update_one(
        {"household_id": household_id, "week_start": week_start},
        {"$set": grocery_list.model_dump()},
        upsert=True
    )
    
    return {"grocery_list_id": grocery_list.grocery_list_id, "items": grocery_items}

@api_router.get("/grocery-lists")
async def get_grocery_list(
    week_start: Optional[str] = None,
    user: User = Depends(get_current_user)
):
    """Get current grocery list"""
    household_id = await get_user_household(user)
    if not household_id:
        return {"items": []}
    
    query = {"household_id": household_id}
    if week_start:
        query["week_start"] = week_start
    
    grocery_list = await db.grocery_lists.find_one(query, {"_id": 0})
    return grocery_list or {"items": []}

@api_router.patch("/grocery-lists/items/{item_id}")
async def update_grocery_item(
    item_id: str,
    checked: bool,
    user: User = Depends(get_current_user)
):
    """Toggle grocery item checked status"""
    household_id = await get_user_household(user)
    
    await db.grocery_lists.update_one(
        {"household_id": household_id, "items.item_id": item_id},
        {"$set": {"items.$.checked": checked}}
    )
    
    return {"success": True}

# ==================== PANTRY ENDPOINTS ====================

@api_router.get("/pantry")
async def get_pantry(user: User = Depends(get_current_user)):
    """Get pantry items"""
    household_id = await get_user_household(user)
    if not household_id:
        return {"items": []}
    
    items = await db.pantry_items.find(
        {"household_id": household_id},
        {"_id": 0}
    ).to_list(1000)
    
    return {"items": items}

@api_router.post("/pantry")
async def add_pantry_item(data: PantryItemCreate, user: User = Depends(get_current_user)):
    """Add item to pantry"""
    household_id = await get_user_household(user)
    if not household_id:
        raise HTTPException(status_code=400, detail="No household found")
    
    item = PantryItem(
        household_id=household_id,
        ingredient_name=data.ingredient_name,
        quantity=data.quantity,
        unit=data.unit
    )
    
    await db.pantry_items.insert_one(item.model_dump())
    return {"pantry_id": item.pantry_id}

@api_router.delete("/pantry/{pantry_id}")
async def remove_pantry_item(pantry_id: str, user: User = Depends(get_current_user)):
    """Remove item from pantry"""
    household_id = await get_user_household(user)
    
    result = await db.pantry_items.delete_one({
        "pantry_id": pantry_id,
        "household_id": household_id
    })
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    
    return {"success": True}

# ==================== COLLECTIONS ENDPOINTS ====================

@api_router.get("/collections")
async def get_collections(user: User = Depends(get_current_user)):
    """Get user's recipe collections"""
    collections = await db.collections.find(
        {"user_id": user.user_id},
        {"_id": 0}
    ).to_list(100)
    
    return {"collections": collections}

@api_router.post("/collections")
async def create_collection(data: CollectionCreate, user: User = Depends(get_current_user)):
    """Create a new collection"""
    collection = Collection(
        user_id=user.user_id,
        title=data.title
    )
    
    await db.collections.insert_one(collection.model_dump())
    return {"collection_id": collection.collection_id}

@api_router.post("/collections/{collection_id}/recipes/{recipe_id}")
async def add_recipe_to_collection(
    collection_id: str,
    recipe_id: str,
    user: User = Depends(get_current_user)
):
    """Add recipe to collection"""
    result = await db.collections.update_one(
        {"collection_id": collection_id, "user_id": user.user_id},
        {"$addToSet": {"recipe_ids": recipe_id}}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Collection not found")
    
    return {"success": True}

@api_router.delete("/collections/{collection_id}/recipes/{recipe_id}")
async def remove_recipe_from_collection(
    collection_id: str,
    recipe_id: str,
    user: User = Depends(get_current_user)
):
    """Remove recipe from collection"""
    await db.collections.update_one(
        {"collection_id": collection_id, "user_id": user.user_id},
        {"$pull": {"recipe_ids": recipe_id}}
    )
    
    return {"success": True}

@api_router.get("/collections/{collection_id}")
async def get_collection(collection_id: str, user: User = Depends(get_current_user)):
    """Get collection with recipes"""
    collection = await db.collections.find_one(
        {"collection_id": collection_id, "user_id": user.user_id},
        {"_id": 0}
    )
    
    if not collection:
        raise HTTPException(status_code=404, detail="Collection not found")
    
    recipes = await db.recipes.find(
        {"recipe_id": {"$in": collection.get("recipe_ids", [])}},
        {"_id": 0}
    ).to_list(100)
    
    return {"collection": collection, "recipes": recipes}

# ==================== SMARTSHOP INTEGRATION ====================

@api_router.post("/smartshop/import")
async def push_to_smartshop(payload: SmartShopPayload, user: User = Depends(get_current_user)):
    """Push grocery list to SmartShop (Mock endpoint)"""
    # This is a mock endpoint - in production, this would call the real SmartShop API
    logger.info(f"SmartShop import request from user {user.user_id}: {len(payload.items)} items")
    
    # Simulate SmartShop response
    return {
        "success": True,
        "message": "Items successfully sent to SmartShop",
        "smartshop_list_id": f"ss_{uuid.uuid4().hex[:12]}",
        "items_imported": len(payload.items),
        "estimated_total": sum(item.get("quantity", 1) * 2.99 for item in payload.items)
    }

# ==================== RECIPE IMPORT ====================

def parse_recipe_text(text: str) -> dict:
    """Parse recipe text using rule-based logic"""
    lines = text.strip().split('\n')
    
    title = ""
    description = ""
    ingredients = []
    instructions = []
    
    section = "title"
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        lower_line = line.lower()
        
        if "ingredient" in lower_line and ":" in line:
            section = "ingredients"
            continue
        elif "instruction" in lower_line or "direction" in lower_line or "step" in lower_line:
            section = "instructions"
            continue
        elif "description" in lower_line:
            section = "description"
            continue
        
        if section == "title" and not title:
            title = line
            section = "description"
        elif section == "description":
            if line.startswith("-") or line[0].isdigit():
                section = "ingredients"
            else:
                description += line + " "
        
        if section == "ingredients":
            match = re.match(r'^[-•*]?\s*(\d+\.?\d*)\s*(\w+)?\s+(.+)$', line)
            if match:
                qty = float(match.group(1))
                unit = match.group(2) or "piece"
                name = match.group(3)
                ingredients.append({
                    "ingredient_name": name.strip(),
                    "quantity": qty,
                    "unit": unit
                })
            elif line.startswith("-") or line.startswith("•"):
                clean_line = line.lstrip("-•* ").strip()
                ingredients.append({
                    "ingredient_name": clean_line,
                    "quantity": 1,
                    "unit": "piece"
                })
        
        if section == "instructions":
            clean_line = re.sub(r'^[\d.)\-•*]+\s*', '', line).strip()
            if clean_line:
                instructions.append(clean_line)
    
    return {
        "title": title or "Imported Recipe",
        "description": description.strip() or "Imported from text",
        "ingredients": ingredients,
        "instructions": instructions if instructions else ["See original recipe for instructions"]
    }

@api_router.post("/recipes/import")
async def import_recipe(data: RecipeImportRequest, user: User = Depends(get_current_user)):
    """Import recipe from text"""
    parsed = parse_recipe_text(data.text)
    
    recipe = Recipe(
        title=parsed["title"],
        description=parsed["description"],
        image_url="https://images.unsplash.com/photo-1631880383152-f29099b0fd16?auto=format&fit=crop&q=80",
        prep_time=15,
        cook_time=30,
        servings=4,
        difficulty="Medium",
        category="Imported",
        cuisine="Various",
        diet_tags=[],
        instructions=parsed["instructions"],
        ingredients=[RecipeIngredient(**ing) for ing in parsed["ingredients"]]
    )
    
    await db.recipes.insert_one(recipe.model_dump())
    
    return {"recipe_id": recipe.recipe_id, "recipe": recipe.model_dump()}

# ==================== PUBLIC SHARING ====================

@api_router.get("/shared/meal-plan/{share_id}")
async def get_shared_meal_plan(share_id: str):
    """Get publicly shared meal plan"""
    shared = await db.shared_meal_plans.find_one(
        {"share_id": share_id},
        {"_id": 0}
    )
    
    if not shared:
        raise HTTPException(status_code=404, detail="Shared meal plan not found")
    
    meal_plans = await db.meal_plans.find(
        {"household_id": shared["household_id"], "date": {"$in": shared["dates"]}},
        {"_id": 0}
    ).to_list(100)
    
    for mp in meal_plans:
        recipe = await db.recipes.find_one(
            {"recipe_id": mp["recipe_id"]},
            {"_id": 0}
        )
        mp["recipe"] = recipe
    
    return {"meal_plans": meal_plans, "title": shared.get("title", "Shared Meal Plan")}

@api_router.post("/meal-plans/share")
async def share_meal_plan(
    week_start: str,
    title: str = "My Meal Plan",
    user: User = Depends(get_current_user)
):
    """Create shareable link for meal plan"""
    household_id = await get_user_household(user)
    if not household_id:
        raise HTTPException(status_code=400, detail="No household found")
    
    start = datetime.fromisoformat(week_start)
    dates = [(start + timedelta(days=i)).strftime("%Y-%m-%d") for i in range(7)]
    
    share_id = uuid.uuid4().hex[:12]
    
    await db.shared_meal_plans.insert_one({
        "share_id": share_id,
        "household_id": household_id,
        "dates": dates,
        "title": title,
        "created_at": datetime.now(timezone.utc).isoformat()
    })
    
    return {"share_id": share_id, "share_url": f"/shared/meal-plan/{share_id}"}

# ==================== SUBSTITUTIONS ====================

@api_router.get("/substitutions/{ingredient}")
async def get_substitutions(ingredient: str):
    """Get substitutions for an ingredient"""
    sub = await db.ingredient_substitutions.find_one(
        {"original": {"$regex": ingredient, "$options": "i"}},
        {"_id": 0}
    )
    
    if sub:
        return {"original": sub["original"], "substitutes": sub["substitutes"]}
    
    return {"original": ingredient, "substitutes": []}

# ==================== INGREDIENT INTELLIGENCE ====================

@api_router.get("/ingredients/normalize/{ingredient}")
async def normalize_ingredient_endpoint(ingredient: str):
    """Get normalized ingredient name"""
    normalized = normalize_ingredient(ingredient)
    section = get_store_section(normalized)
    return {
        "original": ingredient,
        "normalized": normalized,
        "section": section
    }

@api_router.get("/ingredients/sections")
async def get_all_sections():
    """Get all store sections with their keywords"""
    return {
        "sections": list(STORE_SECTIONS.keys()),
        "section_icons": {
            "produce": "🥬",
            "meat": "🥩",
            "dairy": "🧀",
            "bakery": "🍞",
            "pantry": "🥫",
            "frozen": "🧊",
            "beverages": "🥤",
            "other": "📦"
        }
    }

@api_router.get("/ingredients/aliases")
async def get_ingredient_aliases():
    """Get ingredient alias mappings for normalization"""
    # Return grouped by canonical name
    canonical_groups = {}
    for alias, canonical in INGREDIENT_ALIASES.items():
        if canonical not in canonical_groups:
            canonical_groups[canonical] = []
        canonical_groups[canonical].append(alias)
    return {"aliases": canonical_groups}

# ==================== HEALTH CHECK ====================

@api_router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.now(timezone.utc).isoformat()}

# ==================== DASHBOARD SUMMARY ====================

@api_router.get("/dashboard/summary")
async def get_dashboard_summary(user: User = Depends(get_current_user)):
    """Get dashboard summary with today's meals and quick stats"""
    household_id = await get_user_household(user)
    
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    week_start = datetime.now(timezone.utc)
    week_start = week_start - timedelta(days=week_start.weekday())
    week_start_str = week_start.strftime("%Y-%m-%d")
    week_end = week_start + timedelta(days=7)
    week_end_str = week_end.strftime("%Y-%m-%d")
    
    # Today's meals
    today_meals = []
    if household_id:
        today_plans = await db.meal_plans.find({
            "household_id": household_id,
            "date": today
        }, {"_id": 0}).to_list(10)
        
        # OPTIMIZED: Batch fetch all recipes instead of N+1 queries
        if today_plans:
            recipe_ids = [mp["recipe_id"] for mp in today_plans]
            recipes_list = await db.recipes.find(
                {"recipe_id": {"$in": recipe_ids}},
                {"_id": 0, "title": 1, "image_url": 1, "prep_time": 1, "cook_time": 1, "recipe_id": 1}
            ).to_list(10)
            
            # Create lookup map for O(1) access
            recipes_map = {r["recipe_id"]: r for r in recipes_list}
            
            for mp in today_plans:
                recipe = recipes_map.get(mp["recipe_id"])
                if recipe:
                    today_meals.append({
                        "meal_plan_id": mp["meal_plan_id"],
                        "meal_type": mp.get("meal_type", "dinner"),
                        "recipe": recipe
                    })
    
    # Week stats
    week_meal_count = 0
    if household_id:
        week_meal_count = await db.meal_plans.count_documents({
            "household_id": household_id,
            "date": {"$gte": week_start_str, "$lt": week_end_str}
        })
    
    # Pantry count
    pantry_count = 0
    if household_id:
        pantry_count = await db.pantry_items.count_documents({"household_id": household_id})
    
    # Grocery list items
    grocery_items = []
    if household_id:
        grocery_list = await db.grocery_lists.find_one(
            {"household_id": household_id, "week_start": week_start_str},
            {"_id": 0}
        )
        if grocery_list:
            grocery_items = grocery_list.get("items", [])[:5]  # Top 5 items
    
    # Total recipes
    total_recipes = await db.recipes.count_documents({})
    
    return {
        "today_meals": today_meals,
        "week_meal_count": week_meal_count,
        "pantry_count": pantry_count,
        "grocery_items": grocery_items,
        "total_recipes": total_recipes,
        "today_date": today,
        "week_start": week_start_str
    }

# ==================== COOK MODE ENDPOINTS ====================

@api_router.get("/recipes/{recipe_id}/cook-mode")
async def get_cook_mode_data(recipe_id: str):
    """Get recipe data optimized for cook mode"""
    recipe = await db.recipes.find_one(
        {"recipe_id": recipe_id},
        {"_id": 0}
    )
    
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    
    # Convert instructions to steps with optional timers if not already done
    steps = recipe.get("steps", [])
    if not steps and recipe.get("instructions"):
        steps = []
        for i, instruction in enumerate(recipe["instructions"]):
            timer = None
            # Extract timer from instruction text (e.g., "Cook for 8 minutes")
            timer_match = re.search(r'(\d+)\s*(minute|min|second|sec|hour|hr)', instruction.lower())
            if timer_match:
                value = int(timer_match.group(1))
                unit = timer_match.group(2)
                if 'hour' in unit or 'hr' in unit:
                    timer = value * 3600
                elif 'second' in unit or 'sec' in unit:
                    timer = value
                else:  # minutes
                    timer = value * 60
            
            steps.append({
                "step_number": i + 1,
                "instruction": instruction,
                "timer_seconds": timer
            })
    
    # OPTIMIZED: Batch fetch substitutions instead of N+1 queries
    ingredient_names = [ing["ingredient_name"].lower() for ing in recipe.get("ingredients", [])]
    all_subs = await db.ingredient_substitutions.find(
        {"original": {"$regex": "|".join(ingredient_names), "$options": "i"}},
        {"_id": 0}
    ).to_list(100)
    
    # Create lookup map for O(1) access
    subs_map = {sub["original"].lower(): sub["substitutes"] for sub in all_subs}
    
    substitutions = []
    for ing in recipe.get("ingredients", []):
        ing_lower = ing["ingredient_name"].lower()
        for original, subs in subs_map.items():
            if ing_lower in original or original in ing_lower:
                substitutions.append({
                    "original": ing["ingredient_name"],
                    "substitutes": subs
                })
                break
    
    return {
        "recipe_id": recipe["recipe_id"],
        "title": recipe["title"],
        "image_url": recipe.get("image_url"),
        "prep_time": recipe["prep_time"],
        "cook_time": recipe["cook_time"],
        "servings": recipe["servings"],
        "ingredients": recipe["ingredients"],
        "steps": steps,
        "total_steps": len(steps),
        "substitutions": substitutions
    }

# ==================== CONSTANTS ====================
MAX_QUERY_LIMIT = 100
DEFAULT_PAGE_SIZE = 50
SESSION_EXPIRY_DAYS = 7

# ==================== RATE LIMITING ====================
from collections import defaultdict
import time

class RateLimiter:
    def __init__(self, requests_per_minute: int = 60):
        self.requests_per_minute = requests_per_minute
        self.requests = defaultdict(list)
    
    def is_allowed(self, client_id: str) -> bool:
        now = time.time()
        minute_ago = now - 60
        
        # Clean old requests
        self.requests[client_id] = [
            req_time for req_time in self.requests[client_id] 
            if req_time > minute_ago
        ]
        
        # Check limit
        if len(self.requests[client_id]) >= self.requests_per_minute:
            return False
        
        self.requests[client_id].append(now)
        return True

rate_limiter = RateLimiter(requests_per_minute=120)

@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    # Skip rate limiting for health check
    if request.url.path == "/api/health":
        return await call_next(request)
    
    # Get client identifier (IP or user)
    client_id = request.client.host if request.client else "unknown"
    
    if not rate_limiter.is_allowed(client_id):
        return JSONResponse(
            status_code=429,
            content={"detail": "Too many requests. Please try again later."}
        )
    
    return await call_next(request)

# Include the router in the main app
app.include_router(api_router)

# CORS Configuration - Restrict origins in production
# Note: allow_origin_regex handles dynamic subdomains, explicit origins for known domains
ALLOWED_ORIGINS = [
    "https://smart-grocery-hub-4.preview.emergentagent.com",
    "http://localhost:3000",  # For local development
]

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization", "Cookie", "X-Requested-With"],
    allow_origin_regex=r"https://.*\.emergentagent\.com",  # Allow all emergentagent subdomains
)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
