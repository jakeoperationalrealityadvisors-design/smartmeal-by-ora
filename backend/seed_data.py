"""
Seed data for SmartMeal - 200 realistic recipes with ingredients
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path
import uuid

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Recipe images from Unsplash
RECIPE_IMAGES = [
    "https://images.unsplash.com/photo-1631880383152-f29099b0fd16?auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1697898108745-bd718dcf41b2?auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1473093295043-cdd812d0e601?auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&q=80",
    "https://images.unsplash.com/photo-1476224203421-9ac39bcb3327?auto=format&fit=crop&q=80",
]

# Ingredient substitutions database
SUBSTITUTIONS = [
    {"original": "milk", "substitutes": ["almond milk", "oat milk", "soy milk", "coconut milk"]},
    {"original": "butter", "substitutes": ["olive oil", "coconut oil", "margarine", "ghee"]},
    {"original": "sour cream", "substitutes": ["greek yogurt", "cottage cheese", "crème fraîche"]},
    {"original": "eggs", "substitutes": ["applesauce", "mashed banana", "flax egg", "chia egg"]},
    {"original": "brown sugar", "substitutes": ["maple syrup", "honey", "coconut sugar", "molasses"]},
    {"original": "all-purpose flour", "substitutes": ["whole wheat flour", "almond flour", "oat flour"]},
    {"original": "heavy cream", "substitutes": ["coconut cream", "cashew cream", "evaporated milk"]},
    {"original": "chicken broth", "substitutes": ["vegetable broth", "mushroom broth", "water with bouillon"]},
    {"original": "beef", "substitutes": ["mushrooms", "jackfruit", "tempeh", "seitan"]},
    {"original": "chicken", "substitutes": ["tofu", "tempeh", "seitan", "chickpeas"]},
    {"original": "parmesan cheese", "substitutes": ["nutritional yeast", "pecorino", "aged asiago"]},
    {"original": "mayonnaise", "substitutes": ["greek yogurt", "avocado", "hummus"]},
    {"original": "breadcrumbs", "substitutes": ["crushed crackers", "oats", "almond meal"]},
    {"original": "rice", "substitutes": ["quinoa", "cauliflower rice", "couscous", "bulgur"]},
    {"original": "pasta", "substitutes": ["zucchini noodles", "spaghetti squash", "rice noodles"]},
]

# Complete recipe database - 200 recipes
RECIPES = [
    # ========== CHICKEN RECIPES ==========
    {
        "title": "Classic Roasted Chicken",
        "description": "Juicy whole roasted chicken with herbs and crispy golden skin",
        "category": "chicken",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 90,
        "servings": 6,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Preheat oven to 425°F (220°C)",
            "Pat chicken dry and season generously with salt and pepper",
            "Stuff cavity with lemon halves and fresh herbs",
            "Rub butter under and over the skin",
            "Roast for 1.5 hours until internal temp reaches 165°F",
            "Let rest 15 minutes before carving"
        ],
        "ingredients": [
            {"ingredient_name": "whole chicken", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "lemon", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "fresh thyme", "quantity": 4, "unit": "sprigs"},
            {"ingredient_name": "fresh rosemary", "quantity": 2, "unit": "sprigs"},
            {"ingredient_name": "garlic", "quantity": 6, "unit": "cloves"},
            {"ingredient_name": "salt", "quantity": 2, "unit": "teaspoons"},
            {"ingredient_name": "black pepper", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Honey Garlic Chicken",
        "description": "Sweet and savory chicken thighs glazed with honey garlic sauce",
        "category": "chicken",
        "cuisine": "Asian-American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["dairy-free"],
        "instructions": [
            "Season chicken thighs with salt and pepper",
            "Sear in hot skillet until golden on both sides",
            "Mix honey, soy sauce, garlic, and ginger",
            "Pour sauce over chicken and simmer",
            "Cook until sauce thickens and chicken is cooked through",
            "Garnish with sesame seeds and green onions"
        ],
        "ingredients": [
            {"ingredient_name": "chicken thighs", "quantity": 2, "unit": "lbs"},
            {"ingredient_name": "honey", "quantity": 0.33, "unit": "cups"},
            {"ingredient_name": "soy sauce", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "ginger", "quantity": 1, "unit": "tablespoon"},
            {"ingredient_name": "sesame seeds", "quantity": 1, "unit": "tablespoon"},
            {"ingredient_name": "green onions", "quantity": 2, "unit": "stalks"}
        ]
    },
    {
        "title": "Chicken Stir Fry",
        "description": "Quick and healthy chicken stir fry with colorful vegetables",
        "category": "chicken",
        "cuisine": "Chinese",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["dairy-free", "high-protein"],
        "instructions": [
            "Cut chicken into bite-sized pieces",
            "Prepare all vegetables and set aside",
            "Stir-fry chicken in hot wok until cooked",
            "Add vegetables and stir-fry for 3-4 minutes",
            "Add sauce and toss to coat",
            "Serve over rice"
        ],
        "ingredients": [
            {"ingredient_name": "chicken breast", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "broccoli", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "bell pepper", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "soy sauce", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "garlic", "quantity": 3, "unit": "cloves"},
            {"ingredient_name": "vegetable oil", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "cornstarch", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Lemon Herb Grilled Chicken",
        "description": "Tender grilled chicken marinated in fresh lemon and herbs",
        "category": "chicken",
        "cuisine": "Mediterranean",
        "difficulty": "Easy",
        "prep_time": 120,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["gluten-free", "keto", "low-carb"],
        "instructions": [
            "Combine lemon juice, olive oil, garlic, and herbs",
            "Marinate chicken for at least 2 hours",
            "Preheat grill to medium-high",
            "Grill chicken 6-7 minutes per side",
            "Let rest 5 minutes before serving"
        ],
        "ingredients": [
            {"ingredient_name": "chicken breast", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "lemon juice", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "olive oil", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "fresh oregano", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "fresh thyme", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Creamy Tuscan Chicken",
        "description": "Pan-seared chicken in creamy sun-dried tomato and spinach sauce",
        "category": "chicken",
        "cuisine": "Italian",
        "difficulty": "Medium",
        "prep_time": 10,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["gluten-free", "keto"],
        "instructions": [
            "Season and sear chicken breasts until golden",
            "Remove chicken and sauté garlic",
            "Add sun-dried tomatoes and spinach",
            "Pour in heavy cream and parmesan",
            "Return chicken to pan and simmer until cooked"
        ],
        "ingredients": [
            {"ingredient_name": "chicken breast", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "heavy cream", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "sun-dried tomatoes", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "spinach", "quantity": 3, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"}
        ]
    },
    {
        "title": "Chicken Tikka Masala",
        "description": "Tender chicken in rich, spiced tomato cream sauce",
        "category": "chicken",
        "cuisine": "Indian",
        "difficulty": "Medium",
        "prep_time": 30,
        "cook_time": 40,
        "servings": 6,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Marinate chicken in yogurt and spices for 30 minutes",
            "Grill or broil chicken until charred",
            "Sauté onions, garlic, and ginger",
            "Add tomato sauce and spices",
            "Stir in cream and add chicken",
            "Simmer for 10 minutes"
        ],
        "ingredients": [
            {"ingredient_name": "chicken thighs", "quantity": 2, "unit": "lbs"},
            {"ingredient_name": "yogurt", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "tomato sauce", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "heavy cream", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "garam masala", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "large"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "ginger", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Buffalo Chicken Wings",
        "description": "Crispy fried wings tossed in spicy buffalo sauce",
        "category": "chicken",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 15,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["gluten-free", "keto"],
        "instructions": [
            "Pat wings dry and season with salt",
            "Fry wings at 375°F until crispy",
            "Melt butter and mix with hot sauce",
            "Toss wings in buffalo sauce",
            "Serve with celery and ranch"
        ],
        "ingredients": [
            {"ingredient_name": "chicken wings", "quantity": 3, "unit": "lbs"},
            {"ingredient_name": "hot sauce", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "celery", "quantity": 4, "unit": "stalks"},
            {"ingredient_name": "ranch dressing", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Chicken Parmesan",
        "description": "Breaded chicken cutlets topped with marinara and melted cheese",
        "category": "chicken",
        "cuisine": "Italian-American",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 30,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Pound chicken breasts to even thickness",
            "Dredge in flour, egg, then breadcrumbs",
            "Fry until golden brown",
            "Top with marinara and mozzarella",
            "Bake until cheese is melted and bubbly"
        ],
        "ingredients": [
            {"ingredient_name": "chicken breast", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "breadcrumbs", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "marinara sauce", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "mozzarella cheese", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Thai Basil Chicken",
        "description": "Spicy stir-fried chicken with Thai basil and chilies",
        "category": "chicken",
        "cuisine": "Thai",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["dairy-free"],
        "instructions": [
            "Mince chicken or cut into small pieces",
            "Stir-fry garlic and chilies",
            "Add chicken and cook through",
            "Season with fish sauce and soy sauce",
            "Toss in Thai basil until wilted"
        ],
        "ingredients": [
            {"ingredient_name": "ground chicken", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "Thai basil", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 6, "unit": "cloves"},
            {"ingredient_name": "Thai chilies", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "fish sauce", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "soy sauce", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Chicken Caesar Salad",
        "description": "Classic salad with grilled chicken and creamy Caesar dressing",
        "category": "chicken",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["low-carb"],
        "instructions": [
            "Season and grill chicken breasts",
            "Slice chicken and let cool slightly",
            "Toss romaine with Caesar dressing",
            "Top with chicken, croutons, and parmesan"
        ],
        "ingredients": [
            {"ingredient_name": "chicken breast", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "romaine lettuce", "quantity": 2, "unit": "heads"},
            {"ingredient_name": "caesar dressing", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "croutons", "quantity": 1, "unit": "cups"}
        ]
    },
    # ========== PASTA RECIPES ==========
    {
        "title": "Classic Spaghetti Bolognese",
        "description": "Traditional Italian meat sauce over perfectly cooked spaghetti",
        "category": "pasta",
        "cuisine": "Italian",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 60,
        "servings": 6,
        "diet_tags": [],
        "instructions": [
            "Brown ground beef with onion and garlic",
            "Add tomatoes, wine, and herbs",
            "Simmer for at least 45 minutes",
            "Cook spaghetti according to package",
            "Serve sauce over pasta with parmesan"
        ],
        "ingredients": [
            {"ingredient_name": "spaghetti", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "ground beef", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "crushed tomatoes", "quantity": 28, "unit": "oz"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "large"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "red wine", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Creamy Fettuccine Alfredo",
        "description": "Rich and creamy pasta with butter and parmesan",
        "category": "pasta",
        "cuisine": "Italian-American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Cook fettuccine until al dente",
            "Melt butter in large pan",
            "Add cream and bring to simmer",
            "Toss in pasta and parmesan",
            "Season with salt, pepper, and nutmeg"
        ],
        "ingredients": [
            {"ingredient_name": "fettuccine", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "butter", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "heavy cream", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "parmesan cheese", "quantity": 1.5, "unit": "cups"},
            {"ingredient_name": "nutmeg", "quantity": 0.25, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Penne alla Vodka",
        "description": "Penne in creamy tomato vodka sauce",
        "category": "pasta",
        "cuisine": "Italian-American",
        "difficulty": "Medium",
        "prep_time": 10,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Sauté garlic and red pepper flakes",
            "Add crushed tomatoes and vodka",
            "Simmer until reduced",
            "Stir in cream and parmesan",
            "Toss with cooked penne"
        ],
        "ingredients": [
            {"ingredient_name": "penne pasta", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "crushed tomatoes", "quantity": 28, "unit": "oz"},
            {"ingredient_name": "vodka", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "heavy cream", "quantity": 0.75, "unit": "cups"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"}
        ]
    },
    {
        "title": "Garlic Shrimp Pasta",
        "description": "Succulent shrimp in garlic butter sauce over linguine",
        "category": "pasta",
        "cuisine": "Italian",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["pescatarian"],
        "instructions": [
            "Cook linguine until al dente",
            "Sauté shrimp in butter until pink",
            "Add garlic, wine, and lemon juice",
            "Toss with pasta and parsley"
        ],
        "ingredients": [
            {"ingredient_name": "linguine", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "shrimp", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "garlic", "quantity": 6, "unit": "cloves"},
            {"ingredient_name": "white wine", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "lemon juice", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "parsley", "quantity": 0.25, "unit": "cups"}
        ]
    },
    {
        "title": "Pasta Primavera",
        "description": "Light pasta loaded with fresh spring vegetables",
        "category": "pasta",
        "cuisine": "Italian-American",
        "difficulty": "Easy",
        "prep_time": 20,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Cook pasta according to package",
            "Sauté vegetables until tender-crisp",
            "Add garlic and olive oil",
            "Toss pasta with vegetables",
            "Finish with parmesan and basil"
        ],
        "ingredients": [
            {"ingredient_name": "penne pasta", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "zucchini", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "bell pepper", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "cherry tomatoes", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "broccoli", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "olive oil", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Carbonara",
        "description": "Classic Roman pasta with eggs, cheese, and guanciale",
        "category": "pasta",
        "cuisine": "Italian",
        "difficulty": "Medium",
        "prep_time": 10,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Cook spaghetti in salted water",
            "Crisp guanciale or pancetta",
            "Whisk eggs with pecorino",
            "Toss hot pasta with pork fat",
            "Remove from heat, add egg mixture",
            "Toss quickly to create creamy sauce"
        ],
        "ingredients": [
            {"ingredient_name": "spaghetti", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "guanciale", "quantity": 8, "unit": "oz"},
            {"ingredient_name": "eggs", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "pecorino romano", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "black pepper", "quantity": 2, "unit": "teaspoons"}
        ]
    },
    {
        "title": "Baked Ziti",
        "description": "Comforting baked pasta with ricotta and mozzarella",
        "category": "pasta",
        "cuisine": "Italian-American",
        "difficulty": "Easy",
        "prep_time": 20,
        "cook_time": 45,
        "servings": 8,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Cook ziti until slightly underdone",
            "Mix ricotta with egg and herbs",
            "Layer pasta, ricotta, sauce, and mozzarella",
            "Bake until bubbly and golden"
        ],
        "ingredients": [
            {"ingredient_name": "ziti pasta", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "ricotta cheese", "quantity": 15, "unit": "oz"},
            {"ingredient_name": "mozzarella cheese", "quantity": 3, "unit": "cups"},
            {"ingredient_name": "marinara sauce", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Cacio e Pepe",
        "description": "Simple Roman pasta with cheese and black pepper",
        "category": "pasta",
        "cuisine": "Italian",
        "difficulty": "Medium",
        "prep_time": 5,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Cook spaghetti, reserving pasta water",
            "Toast black pepper in pan",
            "Add pasta water to create emulsion",
            "Toss pasta with pecorino",
            "Add more water as needed for creamy sauce"
        ],
        "ingredients": [
            {"ingredient_name": "spaghetti", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "pecorino romano", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "black pepper", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Pesto Pasta",
        "description": "Fresh basil pesto tossed with your favorite pasta",
        "category": "pasta",
        "cuisine": "Italian",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Blend basil, garlic, pine nuts, and parmesan",
            "Stream in olive oil while blending",
            "Cook pasta until al dente",
            "Toss with pesto and pasta water"
        ],
        "ingredients": [
            {"ingredient_name": "pasta", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "fresh basil", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "pine nuts", "quantity": 0.33, "unit": "cups"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 3, "unit": "cloves"},
            {"ingredient_name": "olive oil", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Lasagna",
        "description": "Classic layered pasta with meat sauce and béchamel",
        "category": "pasta",
        "cuisine": "Italian",
        "difficulty": "Hard",
        "prep_time": 45,
        "cook_time": 60,
        "servings": 10,
        "diet_tags": [],
        "instructions": [
            "Make bolognese sauce",
            "Prepare béchamel",
            "Layer noodles, meat sauce, béchamel, cheese",
            "Repeat layers",
            "Bake covered then uncovered until golden"
        ],
        "ingredients": [
            {"ingredient_name": "lasagna noodles", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "ground beef", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "crushed tomatoes", "quantity": 28, "unit": "oz"},
            {"ingredient_name": "ricotta cheese", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "mozzarella cheese", "quantity": 3, "unit": "cups"},
            {"ingredient_name": "parmesan cheese", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "milk", "quantity": 3, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "flour", "quantity": 0.25, "unit": "cups"}
        ]
    },
    # ========== VEGETARIAN RECIPES ==========
    {
        "title": "Vegetable Curry",
        "description": "Creamy coconut curry loaded with vegetables",
        "category": "vegetarian",
        "cuisine": "Indian",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 30,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "gluten-free", "dairy-free"],
        "instructions": [
            "Sauté onion, garlic, and ginger",
            "Add curry paste and cook until fragrant",
            "Add vegetables and coconut milk",
            "Simmer until vegetables are tender",
            "Serve over rice"
        ],
        "ingredients": [
            {"ingredient_name": "coconut milk", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "curry paste", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "potatoes", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "cauliflower", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "chickpeas", "quantity": 15, "unit": "oz"},
            {"ingredient_name": "spinach", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "large"},
            {"ingredient_name": "garlic", "quantity": 3, "unit": "cloves"}
        ]
    },
    {
        "title": "Black Bean Tacos",
        "description": "Spiced black beans with fresh toppings in corn tortillas",
        "category": "vegetarian",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Season and heat black beans with spices",
            "Warm tortillas",
            "Top with beans, salsa, and fresh toppings"
        ],
        "ingredients": [
            {"ingredient_name": "black beans", "quantity": 30, "unit": "oz"},
            {"ingredient_name": "corn tortillas", "quantity": 12, "unit": "pieces"},
            {"ingredient_name": "salsa", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "avocado", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "cilantro", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "lime", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "cumin", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Stuffed Bell Peppers",
        "description": "Bell peppers filled with rice, beans, and cheese",
        "category": "vegetarian",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 40,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Cut tops off peppers and remove seeds",
            "Mix cooked rice with beans, corn, and spices",
            "Stuff peppers with filling",
            "Top with cheese and bake until tender"
        ],
        "ingredients": [
            {"ingredient_name": "bell peppers", "quantity": 4, "unit": "large"},
            {"ingredient_name": "rice", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "black beans", "quantity": 15, "unit": "oz"},
            {"ingredient_name": "corn", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "cheddar cheese", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "tomato sauce", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "cumin", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Caprese Salad",
        "description": "Fresh tomatoes, mozzarella, and basil with balsamic",
        "category": "vegetarian",
        "cuisine": "Italian",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 0,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free", "keto"],
        "instructions": [
            "Slice tomatoes and mozzarella",
            "Arrange alternating on plate",
            "Top with fresh basil",
            "Drizzle with olive oil and balsamic"
        ],
        "ingredients": [
            {"ingredient_name": "tomatoes", "quantity": 4, "unit": "large"},
            {"ingredient_name": "fresh mozzarella", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "fresh basil", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "olive oil", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "balsamic vinegar", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Mushroom Risotto",
        "description": "Creamy arborio rice with sautéed mushrooms",
        "category": "vegetarian",
        "cuisine": "Italian",
        "difficulty": "Medium",
        "prep_time": 15,
        "cook_time": 35,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Sauté mushrooms until golden",
            "Toast arborio rice in butter",
            "Add wine and let absorb",
            "Gradually add warm broth, stirring constantly",
            "Finish with butter and parmesan"
        ],
        "ingredients": [
            {"ingredient_name": "arborio rice", "quantity": 1.5, "unit": "cups"},
            {"ingredient_name": "mushrooms", "quantity": 8, "unit": "oz"},
            {"ingredient_name": "vegetable broth", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "white wine", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "shallot", "quantity": 1, "unit": "large"}
        ]
    },
    {
        "title": "Eggplant Parmesan",
        "description": "Breaded eggplant slices baked with marinara and cheese",
        "category": "vegetarian",
        "cuisine": "Italian",
        "difficulty": "Medium",
        "prep_time": 30,
        "cook_time": 45,
        "servings": 6,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Slice and salt eggplant to remove moisture",
            "Bread slices and fry until golden",
            "Layer with marinara and mozzarella",
            "Bake until bubbly"
        ],
        "ingredients": [
            {"ingredient_name": "eggplant", "quantity": 2, "unit": "large"},
            {"ingredient_name": "marinara sauce", "quantity": 3, "unit": "cups"},
            {"ingredient_name": "mozzarella cheese", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "breadcrumbs", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Veggie Stir Fry",
        "description": "Colorful vegetables in savory sauce over rice",
        "category": "vegetarian",
        "cuisine": "Asian",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "dairy-free"],
        "instructions": [
            "Prepare all vegetables",
            "Heat oil in wok over high heat",
            "Stir-fry vegetables quickly",
            "Add sauce and toss to coat"
        ],
        "ingredients": [
            {"ingredient_name": "broccoli", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "bell pepper", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "snap peas", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "carrots", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "soy sauce", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "sesame oil", "quantity": 1, "unit": "tablespoon"},
            {"ingredient_name": "garlic", "quantity": 3, "unit": "cloves"}
        ]
    },
    {
        "title": "Greek Salad",
        "description": "Fresh Mediterranean salad with feta and olives",
        "category": "vegetarian",
        "cuisine": "Greek",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 0,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free", "keto"],
        "instructions": [
            "Chop cucumbers, tomatoes, and onion",
            "Add olives and feta cheese",
            "Dress with olive oil and oregano"
        ],
        "ingredients": [
            {"ingredient_name": "cucumber", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "tomatoes", "quantity": 3, "unit": "medium"},
            {"ingredient_name": "red onion", "quantity": 0.5, "unit": "medium"},
            {"ingredient_name": "kalamata olives", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "feta cheese", "quantity": 4, "unit": "oz"},
            {"ingredient_name": "olive oil", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "dried oregano", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Falafel Wraps",
        "description": "Crispy chickpea patties in warm pita with tahini",
        "category": "vegetarian",
        "cuisine": "Middle Eastern",
        "difficulty": "Medium",
        "prep_time": 30,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "dairy-free"],
        "instructions": [
            "Blend chickpeas with herbs and spices",
            "Form into patties and chill",
            "Fry until golden and crispy",
            "Serve in pita with vegetables and tahini"
        ],
        "ingredients": [
            {"ingredient_name": "chickpeas", "quantity": 2, "unit": "cans"},
            {"ingredient_name": "pita bread", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "tahini", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "parsley", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "cumin", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "cucumber", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "tomatoes", "quantity": 2, "unit": "medium"}
        ]
    },
    {
        "title": "Spinach and Ricotta Stuffed Shells",
        "description": "Jumbo pasta shells filled with spinach and cheese",
        "category": "vegetarian",
        "cuisine": "Italian",
        "difficulty": "Medium",
        "prep_time": 25,
        "cook_time": 35,
        "servings": 6,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Cook jumbo shells until al dente",
            "Mix ricotta, spinach, and seasonings",
            "Stuff shells with filling",
            "Cover with marinara and cheese, bake"
        ],
        "ingredients": [
            {"ingredient_name": "jumbo pasta shells", "quantity": 24, "unit": "pieces"},
            {"ingredient_name": "ricotta cheese", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "spinach", "quantity": 10, "unit": "oz"},
            {"ingredient_name": "mozzarella cheese", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "marinara sauce", "quantity": 3, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 1, "unit": "piece"}
        ]
    },
    # ========== SOUP RECIPES ==========
    {
        "title": "Chicken Noodle Soup",
        "description": "Comforting classic soup with tender chicken and noodles",
        "category": "soup",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 30,
        "servings": 6,
        "diet_tags": ["dairy-free"],
        "instructions": [
            "Sauté onion, celery, and carrots",
            "Add chicken broth and bring to boil",
            "Add chicken and simmer until cooked",
            "Add egg noodles and cook until tender"
        ],
        "ingredients": [
            {"ingredient_name": "chicken breast", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "chicken broth", "quantity": 8, "unit": "cups"},
            {"ingredient_name": "egg noodles", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "carrots", "quantity": 3, "unit": "medium"},
            {"ingredient_name": "celery", "quantity": 3, "unit": "stalks"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"}
        ]
    },
    {
        "title": "Tomato Basil Soup",
        "description": "Creamy tomato soup with fresh basil",
        "category": "soup",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Sauté onion and garlic",
            "Add tomatoes and broth",
            "Simmer for 20 minutes",
            "Blend until smooth",
            "Stir in cream and basil"
        ],
        "ingredients": [
            {"ingredient_name": "crushed tomatoes", "quantity": 28, "unit": "oz"},
            {"ingredient_name": "vegetable broth", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "heavy cream", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "fresh basil", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "garlic", "quantity": 3, "unit": "cloves"}
        ]
    },
    {
        "title": "Minestrone",
        "description": "Hearty Italian vegetable soup with pasta and beans",
        "category": "soup",
        "cuisine": "Italian",
        "difficulty": "Easy",
        "prep_time": 20,
        "cook_time": 45,
        "servings": 8,
        "diet_tags": ["vegetarian", "vegan"],
        "instructions": [
            "Sauté mirepoix vegetables",
            "Add tomatoes, broth, and beans",
            "Add pasta and cook until tender",
            "Serve with parmesan"
        ],
        "ingredients": [
            {"ingredient_name": "vegetable broth", "quantity": 8, "unit": "cups"},
            {"ingredient_name": "diced tomatoes", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "kidney beans", "quantity": 15, "unit": "oz"},
            {"ingredient_name": "small pasta", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "zucchini", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "carrots", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "celery", "quantity": 2, "unit": "stalks"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"}
        ]
    },
    {
        "title": "French Onion Soup",
        "description": "Caramelized onion soup with crusty bread and melted cheese",
        "category": "soup",
        "cuisine": "French",
        "difficulty": "Medium",
        "prep_time": 15,
        "cook_time": 60,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Slowly caramelize onions for 40 minutes",
            "Add wine and beef broth",
            "Simmer for 20 minutes",
            "Top with bread and cheese",
            "Broil until bubbly"
        ],
        "ingredients": [
            {"ingredient_name": "onions", "quantity": 4, "unit": "large"},
            {"ingredient_name": "beef broth", "quantity": 6, "unit": "cups"},
            {"ingredient_name": "white wine", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "french bread", "quantity": 4, "unit": "slices"},
            {"ingredient_name": "gruyere cheese", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 3, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Butternut Squash Soup",
        "description": "Velvety smooth soup with warm autumn spices",
        "category": "soup",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 35,
        "servings": 6,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Roast butternut squash until tender",
            "Sauté onion and garlic",
            "Add squash and broth",
            "Blend until smooth",
            "Season with nutmeg and cinnamon"
        ],
        "ingredients": [
            {"ingredient_name": "butternut squash", "quantity": 2, "unit": "lbs"},
            {"ingredient_name": "vegetable broth", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "garlic", "quantity": 2, "unit": "cloves"},
            {"ingredient_name": "coconut milk", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "nutmeg", "quantity": 0.25, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Beef Stew",
        "description": "Hearty slow-cooked beef with root vegetables",
        "category": "soup",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 25,
        "cook_time": 120,
        "servings": 6,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Brown beef cubes in batches",
            "Sauté vegetables",
            "Add wine, broth, and tomato paste",
            "Simmer for 2 hours until tender"
        ],
        "ingredients": [
            {"ingredient_name": "beef chuck", "quantity": 2, "unit": "lbs"},
            {"ingredient_name": "potatoes", "quantity": 4, "unit": "medium"},
            {"ingredient_name": "carrots", "quantity": 4, "unit": "medium"},
            {"ingredient_name": "beef broth", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "red wine", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "tomato paste", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "large"}
        ]
    },
    {
        "title": "Clam Chowder",
        "description": "Creamy New England style chowder with tender clams",
        "category": "soup",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 30,
        "servings": 6,
        "diet_tags": ["pescatarian"],
        "instructions": [
            "Cook bacon until crispy",
            "Sauté onion and celery",
            "Add potatoes and clam juice",
            "Add cream and clams",
            "Simmer until potatoes are tender"
        ],
        "ingredients": [
            {"ingredient_name": "clams", "quantity": 2, "unit": "cans"},
            {"ingredient_name": "bacon", "quantity": 4, "unit": "strips"},
            {"ingredient_name": "potatoes", "quantity": 3, "unit": "medium"},
            {"ingredient_name": "heavy cream", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "celery", "quantity": 2, "unit": "stalks"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"}
        ]
    },
    {
        "title": "Lentil Soup",
        "description": "Nutritious and warming lentil soup with vegetables",
        "category": "soup",
        "cuisine": "Mediterranean",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 40,
        "servings": 6,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Sauté mirepoix vegetables",
            "Add lentils and broth",
            "Add tomatoes and spices",
            "Simmer until lentils are tender"
        ],
        "ingredients": [
            {"ingredient_name": "brown lentils", "quantity": 1.5, "unit": "cups"},
            {"ingredient_name": "vegetable broth", "quantity": 6, "unit": "cups"},
            {"ingredient_name": "diced tomatoes", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "carrots", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "celery", "quantity": 2, "unit": "stalks"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "cumin", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Thai Coconut Soup",
        "description": "Fragrant soup with coconut milk and Thai spices",
        "category": "soup",
        "cuisine": "Thai",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Simmer coconut milk with lemongrass and galangal",
            "Add mushrooms and chicken",
            "Season with lime and fish sauce",
            "Garnish with cilantro"
        ],
        "ingredients": [
            {"ingredient_name": "coconut milk", "quantity": 2, "unit": "cans"},
            {"ingredient_name": "chicken breast", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "mushrooms", "quantity": 8, "unit": "oz"},
            {"ingredient_name": "lemongrass", "quantity": 2, "unit": "stalks"},
            {"ingredient_name": "fish sauce", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "lime juice", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "cilantro", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Tortilla Soup",
        "description": "Spiced Mexican soup with crispy tortilla strips",
        "category": "soup",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 25,
        "servings": 6,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Sauté onion and garlic",
            "Add tomatoes and spices",
            "Add broth and simmer",
            "Top with tortilla strips and toppings"
        ],
        "ingredients": [
            {"ingredient_name": "chicken broth", "quantity": 6, "unit": "cups"},
            {"ingredient_name": "diced tomatoes", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "chicken breast", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "corn tortillas", "quantity": 6, "unit": "pieces"},
            {"ingredient_name": "avocado", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "sour cream", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "lime", "quantity": 2, "unit": "pieces"}
        ]
    },
    # ========== QUICK MEALS ==========
    {
        "title": "Avocado Toast",
        "description": "Creamy avocado on toasted sourdough with toppings",
        "category": "quick-meals",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 5,
        "servings": 2,
        "diet_tags": ["vegetarian", "vegan"],
        "instructions": [
            "Toast bread until golden",
            "Mash avocado with lime and salt",
            "Spread on toast",
            "Top with red pepper flakes and everything seasoning"
        ],
        "ingredients": [
            {"ingredient_name": "sourdough bread", "quantity": 2, "unit": "slices"},
            {"ingredient_name": "avocado", "quantity": 1, "unit": "large"},
            {"ingredient_name": "lime", "quantity": 0.5, "unit": "piece"},
            {"ingredient_name": "red pepper flakes", "quantity": 0.25, "unit": "teaspoon"},
            {"ingredient_name": "everything seasoning", "quantity": 0.5, "unit": "teaspoon"}
        ]
    },
    {
        "title": "BLT Sandwich",
        "description": "Classic bacon, lettuce, and tomato sandwich",
        "category": "quick-meals",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 10,
        "servings": 2,
        "diet_tags": [],
        "instructions": [
            "Cook bacon until crispy",
            "Toast bread",
            "Spread mayo on bread",
            "Layer bacon, lettuce, and tomato"
        ],
        "ingredients": [
            {"ingredient_name": "bacon", "quantity": 8, "unit": "strips"},
            {"ingredient_name": "bread", "quantity": 4, "unit": "slices"},
            {"ingredient_name": "lettuce", "quantity": 4, "unit": "leaves"},
            {"ingredient_name": "tomato", "quantity": 1, "unit": "large"},
            {"ingredient_name": "mayonnaise", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Quesadilla",
        "description": "Crispy tortilla filled with cheese and toppings",
        "category": "quick-meals",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 10,
        "servings": 2,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Layer cheese on tortilla",
            "Add any desired fillings",
            "Fold and cook until golden on both sides",
            "Serve with salsa and sour cream"
        ],
        "ingredients": [
            {"ingredient_name": "flour tortillas", "quantity": 2, "unit": "large"},
            {"ingredient_name": "cheddar cheese", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "salsa", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "sour cream", "quantity": 0.25, "unit": "cups"}
        ]
    },
    {
        "title": "Fried Rice",
        "description": "Quick fried rice with vegetables and egg",
        "category": "quick-meals",
        "cuisine": "Chinese",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Scramble eggs and set aside",
            "Stir-fry vegetables",
            "Add cold rice and toss",
            "Season with soy sauce",
            "Mix in eggs"
        ],
        "ingredients": [
            {"ingredient_name": "cooked rice", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 3, "unit": "pieces"},
            {"ingredient_name": "frozen peas", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "carrots", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "soy sauce", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "green onions", "quantity": 3, "unit": "stalks"}
        ]
    },
    {
        "title": "Grilled Cheese",
        "description": "Buttery, crispy grilled cheese sandwich",
        "category": "quick-meals",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 10,
        "servings": 2,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Butter outside of bread slices",
            "Add cheese between bread",
            "Grill on medium until golden and cheese melts"
        ],
        "ingredients": [
            {"ingredient_name": "bread", "quantity": 4, "unit": "slices"},
            {"ingredient_name": "cheddar cheese", "quantity": 4, "unit": "slices"},
            {"ingredient_name": "butter", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Egg Salad Sandwich",
        "description": "Creamy egg salad on soft bread",
        "category": "quick-meals",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Hard boil eggs and cool",
            "Chop eggs and mix with mayo and mustard",
            "Season with salt and pepper",
            "Serve on bread with lettuce"
        ],
        "ingredients": [
            {"ingredient_name": "eggs", "quantity": 6, "unit": "pieces"},
            {"ingredient_name": "mayonnaise", "quantity": 0.33, "unit": "cups"},
            {"ingredient_name": "dijon mustard", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "bread", "quantity": 8, "unit": "slices"},
            {"ingredient_name": "lettuce", "quantity": 4, "unit": "leaves"}
        ]
    },
    {
        "title": "Tuna Melt",
        "description": "Open-faced tuna sandwich with melted cheese",
        "category": "quick-meals",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 10,
        "servings": 2,
        "diet_tags": ["pescatarian"],
        "instructions": [
            "Mix tuna with mayo and celery",
            "Spread on toasted bread",
            "Top with cheese and broil until melted"
        ],
        "ingredients": [
            {"ingredient_name": "canned tuna", "quantity": 2, "unit": "cans"},
            {"ingredient_name": "mayonnaise", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "celery", "quantity": 1, "unit": "stalk"},
            {"ingredient_name": "bread", "quantity": 2, "unit": "slices"},
            {"ingredient_name": "cheddar cheese", "quantity": 2, "unit": "slices"}
        ]
    },
    {
        "title": "Caprese Panini",
        "description": "Pressed sandwich with mozzarella, tomato, and basil",
        "category": "quick-meals",
        "cuisine": "Italian",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 5,
        "servings": 2,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Layer mozzarella, tomato, and basil on bread",
            "Drizzle with olive oil and balsamic",
            "Press in panini maker until golden"
        ],
        "ingredients": [
            {"ingredient_name": "ciabatta bread", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "fresh mozzarella", "quantity": 8, "unit": "oz"},
            {"ingredient_name": "tomato", "quantity": 1, "unit": "large"},
            {"ingredient_name": "fresh basil", "quantity": 8, "unit": "leaves"},
            {"ingredient_name": "balsamic glaze", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Shrimp Tacos",
        "description": "Quick seasoned shrimp tacos with slaw",
        "category": "quick-meals",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["pescatarian"],
        "instructions": [
            "Season shrimp and sauté until pink",
            "Mix cabbage with lime dressing",
            "Assemble tacos with shrimp and slaw",
            "Top with avocado and cilantro"
        ],
        "ingredients": [
            {"ingredient_name": "shrimp", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "corn tortillas", "quantity": 8, "unit": "pieces"},
            {"ingredient_name": "cabbage", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "avocado", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "lime", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "cilantro", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Hummus Veggie Wrap",
        "description": "Healthy wrap with hummus and fresh vegetables",
        "category": "quick-meals",
        "cuisine": "Mediterranean",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 0,
        "servings": 2,
        "diet_tags": ["vegetarian", "vegan"],
        "instructions": [
            "Spread hummus on tortilla",
            "Layer vegetables",
            "Roll up tightly and slice"
        ],
        "ingredients": [
            {"ingredient_name": "flour tortillas", "quantity": 2, "unit": "large"},
            {"ingredient_name": "hummus", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "cucumber", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "tomato", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "spinach", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "red onion", "quantity": 0.25, "unit": "medium"}
        ]
    },
    # ========== FAMILY DINNERS ==========
    {
        "title": "Meatloaf",
        "description": "Classic American meatloaf with tangy glaze",
        "category": "family-dinner",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 60,
        "servings": 8,
        "diet_tags": [],
        "instructions": [
            "Mix ground beef with breadcrumbs, egg, and seasonings",
            "Shape into loaf and place in pan",
            "Top with ketchup glaze",
            "Bake until internal temp reaches 160°F"
        ],
        "ingredients": [
            {"ingredient_name": "ground beef", "quantity": 2, "unit": "lbs"},
            {"ingredient_name": "breadcrumbs", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "ketchup", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "milk", "quantity": 0.25, "unit": "cups"}
        ]
    },
    {
        "title": "Pot Roast",
        "description": "Fork-tender beef roast with vegetables",
        "category": "family-dinner",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 180,
        "servings": 8,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Season and sear chuck roast",
            "Add vegetables and broth",
            "Cover and cook low and slow",
            "Cook until meat is fork-tender"
        ],
        "ingredients": [
            {"ingredient_name": "chuck roast", "quantity": 4, "unit": "lbs"},
            {"ingredient_name": "potatoes", "quantity": 6, "unit": "medium"},
            {"ingredient_name": "carrots", "quantity": 4, "unit": "medium"},
            {"ingredient_name": "onion", "quantity": 2, "unit": "large"},
            {"ingredient_name": "beef broth", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"}
        ]
    },
    {
        "title": "Shepherd's Pie",
        "description": "Savory meat filling topped with creamy mashed potatoes",
        "category": "family-dinner",
        "cuisine": "British",
        "difficulty": "Medium",
        "prep_time": 30,
        "cook_time": 45,
        "servings": 6,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Brown ground lamb with vegetables",
            "Add gravy and simmer",
            "Make creamy mashed potatoes",
            "Top filling with potatoes and bake until golden"
        ],
        "ingredients": [
            {"ingredient_name": "ground lamb", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "potatoes", "quantity": 3, "unit": "lbs"},
            {"ingredient_name": "frozen peas", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "carrots", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "beef broth", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "milk", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Baked Salmon",
        "description": "Herb-crusted salmon fillets with lemon",
        "category": "family-dinner",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": ["gluten-free", "keto", "pescatarian"],
        "instructions": [
            "Season salmon with herbs and lemon",
            "Bake at 400°F until flaky",
            "Serve with vegetables"
        ],
        "ingredients": [
            {"ingredient_name": "salmon fillets", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "lemon", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "garlic", "quantity": 2, "unit": "cloves"},
            {"ingredient_name": "fresh dill", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "olive oil", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Pork Chops",
        "description": "Pan-seared pork chops with apple cider glaze",
        "category": "family-dinner",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Season pork chops",
            "Sear until golden on both sides",
            "Add apple cider and reduce to glaze",
            "Serve with pan sauce"
        ],
        "ingredients": [
            {"ingredient_name": "pork chops", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "apple cider", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 2, "unit": "cloves"},
            {"ingredient_name": "fresh thyme", "quantity": 4, "unit": "sprigs"},
            {"ingredient_name": "butter", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Beef Tacos",
        "description": "Seasoned ground beef tacos with all the fixings",
        "category": "family-dinner",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 20,
        "servings": 6,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Brown ground beef with taco seasoning",
            "Warm taco shells",
            "Set up toppings bar",
            "Let everyone build their own tacos"
        ],
        "ingredients": [
            {"ingredient_name": "ground beef", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "taco seasoning", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "taco shells", "quantity": 12, "unit": "pieces"},
            {"ingredient_name": "lettuce", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "tomatoes", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "cheddar cheese", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "sour cream", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "BBQ Pulled Pork",
        "description": "Slow-cooked pulled pork with tangy BBQ sauce",
        "category": "family-dinner",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 480,
        "servings": 10,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Season pork shoulder",
            "Slow cook for 8 hours until tender",
            "Shred meat and mix with BBQ sauce",
            "Serve on buns with coleslaw"
        ],
        "ingredients": [
            {"ingredient_name": "pork shoulder", "quantity": 5, "unit": "lbs"},
            {"ingredient_name": "BBQ sauce", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "hamburger buns", "quantity": 10, "unit": "pieces"},
            {"ingredient_name": "apple cider vinegar", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "brown sugar", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Teriyaki Salmon Bowl",
        "description": "Glazed salmon over rice with vegetables",
        "category": "family-dinner",
        "cuisine": "Japanese",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": ["dairy-free", "pescatarian"],
        "instructions": [
            "Make teriyaki glaze",
            "Cook salmon and brush with glaze",
            "Prepare rice and vegetables",
            "Assemble bowls"
        ],
        "ingredients": [
            {"ingredient_name": "salmon fillets", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "rice", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "soy sauce", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "honey", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "broccoli", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "edamame", "quantity": 1, "unit": "cups"}
        ]
    },
    {
        "title": "Stuffed Cabbage Rolls",
        "description": "Cabbage leaves stuffed with meat and rice in tomato sauce",
        "category": "family-dinner",
        "cuisine": "Eastern European",
        "difficulty": "Hard",
        "prep_time": 45,
        "cook_time": 90,
        "servings": 6,
        "diet_tags": ["dairy-free"],
        "instructions": [
            "Blanch cabbage leaves",
            "Mix ground meat with rice and seasonings",
            "Roll filling in cabbage leaves",
            "Bake in tomato sauce"
        ],
        "ingredients": [
            {"ingredient_name": "cabbage", "quantity": 1, "unit": "large head"},
            {"ingredient_name": "ground beef", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "ground pork", "quantity": 0.5, "unit": "lb"},
            {"ingredient_name": "rice", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "tomato sauce", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"}
        ]
    },
    {
        "title": "Honey Glazed Ham",
        "description": "Baked ham with sweet honey glaze",
        "category": "family-dinner",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 120,
        "servings": 12,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Score ham in diamond pattern",
            "Mix honey glaze ingredients",
            "Bake ham, basting with glaze",
            "Rest before slicing"
        ],
        "ingredients": [
            {"ingredient_name": "bone-in ham", "quantity": 8, "unit": "lbs"},
            {"ingredient_name": "honey", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "brown sugar", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "dijon mustard", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "cloves", "quantity": 20, "unit": "pieces"}
        ]
    },
    # ========== BREAKFAST ==========
    {
        "title": "Fluffy Pancakes",
        "description": "Light and fluffy buttermilk pancakes",
        "category": "breakfast",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Mix dry ingredients",
            "Combine wet ingredients",
            "Fold together gently",
            "Cook on griddle until bubbles form",
            "Flip and cook until golden"
        ],
        "ingredients": [
            {"ingredient_name": "flour", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "buttermilk", "quantity": 1.5, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "butter", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "baking powder", "quantity": 2, "unit": "teaspoons"},
            {"ingredient_name": "maple syrup", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Eggs Benedict",
        "description": "Poached eggs on English muffins with hollandaise",
        "category": "breakfast",
        "cuisine": "American",
        "difficulty": "Hard",
        "prep_time": 20,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Make hollandaise sauce",
            "Toast English muffins",
            "Cook Canadian bacon",
            "Poach eggs",
            "Assemble and top with hollandaise"
        ],
        "ingredients": [
            {"ingredient_name": "english muffins", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "eggs", "quantity": 8, "unit": "pieces"},
            {"ingredient_name": "canadian bacon", "quantity": 8, "unit": "slices"},
            {"ingredient_name": "butter", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "lemon juice", "quantity": 1, "unit": "tablespoon"},
            {"ingredient_name": "egg yolks", "quantity": 3, "unit": "pieces"}
        ]
    },
    {
        "title": "French Toast",
        "description": "Custard-soaked bread fried to golden perfection",
        "category": "breakfast",
        "cuisine": "French",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Whisk eggs, milk, vanilla, and cinnamon",
            "Dip bread slices in mixture",
            "Cook on buttered griddle until golden",
            "Serve with maple syrup and berries"
        ],
        "ingredients": [
            {"ingredient_name": "brioche bread", "quantity": 8, "unit": "slices"},
            {"ingredient_name": "eggs", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "milk", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "vanilla extract", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "cinnamon", "quantity": 0.5, "unit": "teaspoon"},
            {"ingredient_name": "maple syrup", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Breakfast Burrito",
        "description": "Eggs, cheese, and bacon wrapped in a warm tortilla",
        "category": "breakfast",
        "cuisine": "Mexican-American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Scramble eggs",
            "Cook bacon",
            "Warm tortillas",
            "Fill with eggs, bacon, cheese, and salsa",
            "Roll into burrito"
        ],
        "ingredients": [
            {"ingredient_name": "flour tortillas", "quantity": 4, "unit": "large"},
            {"ingredient_name": "eggs", "quantity": 8, "unit": "pieces"},
            {"ingredient_name": "bacon", "quantity": 8, "unit": "strips"},
            {"ingredient_name": "cheddar cheese", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "salsa", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Overnight Oats",
        "description": "No-cook oats soaked overnight with toppings",
        "category": "breakfast",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 0,
        "servings": 2,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Mix oats with milk and yogurt",
            "Add honey and vanilla",
            "Refrigerate overnight",
            "Top with fresh fruit and nuts"
        ],
        "ingredients": [
            {"ingredient_name": "rolled oats", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "milk", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "yogurt", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "honey", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "berries", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "almonds", "quantity": 0.25, "unit": "cups"}
        ]
    },
    {
        "title": "Shakshuka",
        "description": "Eggs poached in spiced tomato sauce",
        "category": "breakfast",
        "cuisine": "Middle Eastern",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Sauté onion and pepper",
            "Add tomatoes and spices",
            "Create wells and crack in eggs",
            "Cover and cook until eggs are set",
            "Serve with crusty bread"
        ],
        "ingredients": [
            {"ingredient_name": "eggs", "quantity": 6, "unit": "pieces"},
            {"ingredient_name": "crushed tomatoes", "quantity": 28, "unit": "oz"},
            {"ingredient_name": "bell pepper", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "cumin", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "paprika", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "feta cheese", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Smoothie Bowl",
        "description": "Thick smoothie topped with granola and fruit",
        "category": "breakfast",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 0,
        "servings": 2,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Blend frozen fruit with minimal liquid",
            "Pour into bowl",
            "Top with granola, fresh fruit, and coconut"
        ],
        "ingredients": [
            {"ingredient_name": "frozen berries", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "banana", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "almond milk", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "granola", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "coconut flakes", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "chia seeds", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Belgian Waffles",
        "description": "Crispy waffles with deep pockets for toppings",
        "category": "breakfast",
        "cuisine": "Belgian",
        "difficulty": "Medium",
        "prep_time": 15,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Separate eggs and whip whites",
            "Mix batter ingredients",
            "Fold in whipped whites",
            "Cook in waffle iron until golden"
        ],
        "ingredients": [
            {"ingredient_name": "flour", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "milk", "quantity": 1.75, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "sugar", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "vanilla extract", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Omelette",
        "description": "Classic folded omelette with cheese and herbs",
        "category": "breakfast",
        "cuisine": "French",
        "difficulty": "Medium",
        "prep_time": 5,
        "cook_time": 5,
        "servings": 1,
        "diet_tags": ["vegetarian", "gluten-free", "keto"],
        "instructions": [
            "Whisk eggs with salt and pepper",
            "Pour into buttered pan",
            "Stir gently while cooking",
            "Add fillings and fold"
        ],
        "ingredients": [
            {"ingredient_name": "eggs", "quantity": 3, "unit": "pieces"},
            {"ingredient_name": "butter", "quantity": 1, "unit": "tablespoon"},
            {"ingredient_name": "cheese", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "fresh herbs", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Granola",
        "description": "Homemade crunchy granola with nuts and honey",
        "category": "breakfast",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 30,
        "servings": 8,
        "diet_tags": ["vegetarian", "vegan"],
        "instructions": [
            "Mix oats with nuts and seeds",
            "Toss with oil and maple syrup",
            "Bake, stirring occasionally",
            "Add dried fruit after cooling"
        ],
        "ingredients": [
            {"ingredient_name": "rolled oats", "quantity": 3, "unit": "cups"},
            {"ingredient_name": "almonds", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "maple syrup", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "coconut oil", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "dried cranberries", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "cinnamon", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    # ========== HEALTHY MEALS ==========
    {
        "title": "Quinoa Buddha Bowl",
        "description": "Nutrient-packed bowl with quinoa and roasted vegetables",
        "category": "healthy",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Cook quinoa according to package",
            "Roast vegetables until tender",
            "Prepare tahini dressing",
            "Assemble bowls with all components"
        ],
        "ingredients": [
            {"ingredient_name": "quinoa", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "sweet potato", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "chickpeas", "quantity": 15, "unit": "oz"},
            {"ingredient_name": "kale", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "avocado", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "tahini", "quantity": 0.25, "unit": "cups"}
        ]
    },
    {
        "title": "Grilled Chicken Salad",
        "description": "Protein-packed salad with grilled chicken breast",
        "category": "healthy",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["gluten-free", "keto", "high-protein"],
        "instructions": [
            "Season and grill chicken",
            "Prepare salad greens and vegetables",
            "Make lemon vinaigrette",
            "Slice chicken and arrange over salad"
        ],
        "ingredients": [
            {"ingredient_name": "chicken breast", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "mixed greens", "quantity": 8, "unit": "cups"},
            {"ingredient_name": "cherry tomatoes", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "cucumber", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "olive oil", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "lemon juice", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Zucchini Noodles with Pesto",
        "description": "Low-carb zucchini noodles with fresh basil pesto",
        "category": "healthy",
        "cuisine": "Italian",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 5,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free", "keto", "low-carb"],
        "instructions": [
            "Spiralize zucchini into noodles",
            "Make fresh pesto",
            "Lightly sauté zoodles",
            "Toss with pesto and serve"
        ],
        "ingredients": [
            {"ingredient_name": "zucchini", "quantity": 4, "unit": "large"},
            {"ingredient_name": "fresh basil", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "pine nuts", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 2, "unit": "cloves"},
            {"ingredient_name": "olive oil", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Cauliflower Rice Stir Fry",
        "description": "Low-carb cauliflower rice with vegetables",
        "category": "healthy",
        "cuisine": "Asian",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "gluten-free", "keto"],
        "instructions": [
            "Rice cauliflower in food processor",
            "Stir-fry vegetables",
            "Add cauliflower rice",
            "Season with coconut aminos"
        ],
        "ingredients": [
            {"ingredient_name": "cauliflower", "quantity": 1, "unit": "large head"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "carrots", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "peas", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "soy sauce", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "sesame oil", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Mediterranean Salmon",
        "description": "Baked salmon with tomatoes, olives, and feta",
        "category": "healthy",
        "cuisine": "Mediterranean",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["gluten-free", "keto", "pescatarian"],
        "instructions": [
            "Place salmon in baking dish",
            "Top with tomatoes, olives, and feta",
            "Drizzle with olive oil and herbs",
            "Bake until salmon is flaky"
        ],
        "ingredients": [
            {"ingredient_name": "salmon fillets", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "cherry tomatoes", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "kalamata olives", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "feta cheese", "quantity": 4, "unit": "oz"},
            {"ingredient_name": "olive oil", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "fresh oregano", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Turkey Lettuce Wraps",
        "description": "Asian-style ground turkey in crisp lettuce cups",
        "category": "healthy",
        "cuisine": "Asian",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["gluten-free", "dairy-free", "low-carb"],
        "instructions": [
            "Cook ground turkey with garlic and ginger",
            "Add water chestnuts and sauces",
            "Spoon into lettuce cups",
            "Top with green onions and peanuts"
        ],
        "ingredients": [
            {"ingredient_name": "ground turkey", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "butter lettuce", "quantity": 1, "unit": "head"},
            {"ingredient_name": "water chestnuts", "quantity": 8, "unit": "oz"},
            {"ingredient_name": "soy sauce", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "hoisin sauce", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "green onions", "quantity": 4, "unit": "stalks"}
        ]
    },
    {
        "title": "Acai Bowl",
        "description": "Antioxidant-rich acai topped with fresh fruits",
        "category": "healthy",
        "cuisine": "Brazilian",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 0,
        "servings": 2,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Blend frozen acai with banana and liquid",
            "Pour into bowl",
            "Top with fresh fruits and granola"
        ],
        "ingredients": [
            {"ingredient_name": "acai packets", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "banana", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "almond milk", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "granola", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "strawberries", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "blueberries", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Stuffed Sweet Potatoes",
        "description": "Baked sweet potatoes with black beans and avocado",
        "category": "healthy",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 50,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Bake sweet potatoes until tender",
            "Prepare black bean mixture",
            "Split potatoes and fill",
            "Top with avocado and cilantro"
        ],
        "ingredients": [
            {"ingredient_name": "sweet potatoes", "quantity": 4, "unit": "large"},
            {"ingredient_name": "black beans", "quantity": 15, "unit": "oz"},
            {"ingredient_name": "corn", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "avocado", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "salsa", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "cilantro", "quantity": 0.25, "unit": "cups"}
        ]
    },
    {
        "title": "Shrimp and Asparagus",
        "description": "Quick sautéed shrimp with garlic and asparagus",
        "category": "healthy",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["gluten-free", "keto", "pescatarian", "low-carb"],
        "instructions": [
            "Trim asparagus",
            "Sauté shrimp with garlic",
            "Add asparagus and cook until tender",
            "Season with lemon and herbs"
        ],
        "ingredients": [
            {"ingredient_name": "shrimp", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "asparagus", "quantity": 1, "unit": "bunch"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "olive oil", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "lemon", "quantity": 1, "unit": "piece"}
        ]
    },
    {
        "title": "Chickpea Curry",
        "description": "Protein-rich chickpea curry with warming spices",
        "category": "healthy",
        "cuisine": "Indian",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "gluten-free", "dairy-free"],
        "instructions": [
            "Sauté onion, garlic, and ginger",
            "Add spices and cook until fragrant",
            "Add chickpeas and tomatoes",
            "Simmer until thickened"
        ],
        "ingredients": [
            {"ingredient_name": "chickpeas", "quantity": 2, "unit": "cans"},
            {"ingredient_name": "diced tomatoes", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "coconut milk", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "curry powder", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "garlic", "quantity": 3, "unit": "cloves"},
            {"ingredient_name": "ginger", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    # ========== BUDGET MEALS ==========
    {
        "title": "Rice and Beans",
        "description": "Classic budget-friendly protein combo",
        "category": "budget",
        "cuisine": "Latin American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 25,
        "servings": 6,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Cook rice according to package",
            "Sauté onion and garlic",
            "Add beans and seasonings",
            "Serve over rice with toppings"
        ],
        "ingredients": [
            {"ingredient_name": "rice", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "black beans", "quantity": 2, "unit": "cans"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "garlic", "quantity": 3, "unit": "cloves"},
            {"ingredient_name": "cumin", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "cilantro", "quantity": 0.25, "unit": "cups"}
        ]
    },
    {
        "title": "Egg Fried Rice",
        "description": "Simple fried rice made with leftover rice",
        "category": "budget",
        "cuisine": "Chinese",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Heat oil in wok or large pan",
            "Scramble eggs and set aside",
            "Add cold rice and stir-fry",
            "Add peas, soy sauce, and eggs"
        ],
        "ingredients": [
            {"ingredient_name": "cooked rice", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 3, "unit": "pieces"},
            {"ingredient_name": "frozen peas", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "soy sauce", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "vegetable oil", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "green onions", "quantity": 3, "unit": "stalks"}
        ]
    },
    {
        "title": "Pasta Aglio e Olio",
        "description": "Simple garlic and oil pasta",
        "category": "budget",
        "cuisine": "Italian",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan"],
        "instructions": [
            "Cook spaghetti in salted water",
            "Sauté garlic in olive oil",
            "Add red pepper flakes",
            "Toss pasta with garlic oil and parsley"
        ],
        "ingredients": [
            {"ingredient_name": "spaghetti", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "garlic", "quantity": 8, "unit": "cloves"},
            {"ingredient_name": "olive oil", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "red pepper flakes", "quantity": 0.5, "unit": "teaspoon"},
            {"ingredient_name": "parsley", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Baked Potatoes",
        "description": "Fluffy baked potatoes with simple toppings",
        "category": "budget",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 60,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Pierce potatoes with fork",
            "Rub with oil and salt",
            "Bake until tender",
            "Top with butter, cheese, and sour cream"
        ],
        "ingredients": [
            {"ingredient_name": "russet potatoes", "quantity": 4, "unit": "large"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "cheddar cheese", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "sour cream", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "chives", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Vegetable Soup",
        "description": "Hearty vegetable soup from pantry staples",
        "category": "budget",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 30,
        "servings": 8,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Sauté onion, carrots, and celery",
            "Add broth and canned tomatoes",
            "Add potatoes and any vegetables",
            "Simmer until tender"
        ],
        "ingredients": [
            {"ingredient_name": "vegetable broth", "quantity": 8, "unit": "cups"},
            {"ingredient_name": "diced tomatoes", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "carrots", "quantity": 3, "unit": "medium"},
            {"ingredient_name": "potatoes", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "celery", "quantity": 2, "unit": "stalks"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "large"}
        ]
    },
    {
        "title": "Tuna Pasta",
        "description": "Quick pasta with canned tuna and vegetables",
        "category": "budget",
        "cuisine": "Italian-American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["pescatarian"],
        "instructions": [
            "Cook pasta according to package",
            "Sauté garlic in olive oil",
            "Add tuna and peas",
            "Toss with pasta and lemon"
        ],
        "ingredients": [
            {"ingredient_name": "pasta", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "canned tuna", "quantity": 2, "unit": "cans"},
            {"ingredient_name": "frozen peas", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "olive oil", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "lemon", "quantity": 1, "unit": "piece"}
        ]
    },
    {
        "title": "Ramen Upgrade",
        "description": "Instant ramen made restaurant-worthy",
        "category": "budget",
        "cuisine": "Japanese-American",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 10,
        "servings": 2,
        "diet_tags": [],
        "instructions": [
            "Cook ramen in water",
            "Add soft-boiled egg",
            "Top with green onions and sesame",
            "Drizzle with sesame oil"
        ],
        "ingredients": [
            {"ingredient_name": "instant ramen", "quantity": 2, "unit": "packages"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "green onions", "quantity": 2, "unit": "stalks"},
            {"ingredient_name": "sesame oil", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "sesame seeds", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Pancake Dinner",
        "description": "Breakfast for dinner - fluffy pancakes",
        "category": "budget",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Mix pancake batter",
            "Cook on griddle until golden",
            "Serve with butter and syrup"
        ],
        "ingredients": [
            {"ingredient_name": "flour", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "milk", "quantity": 1.5, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "butter", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "maple syrup", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Bean Burritos",
        "description": "Filling burritos with beans, rice, and cheese",
        "category": "budget",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Heat refried beans",
            "Warm tortillas",
            "Fill with beans, rice, and cheese",
            "Roll and serve with salsa"
        ],
        "ingredients": [
            {"ingredient_name": "flour tortillas", "quantity": 4, "unit": "large"},
            {"ingredient_name": "refried beans", "quantity": 15, "unit": "oz"},
            {"ingredient_name": "cooked rice", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "cheddar cheese", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "salsa", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Cabbage Stir Fry",
        "description": "Simple stir-fried cabbage with soy sauce",
        "category": "budget",
        "cuisine": "Asian",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Shred cabbage",
            "Stir-fry in hot oil",
            "Add garlic and soy sauce",
            "Cook until slightly wilted"
        ],
        "ingredients": [
            {"ingredient_name": "cabbage", "quantity": 1, "unit": "medium head"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "soy sauce", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "vegetable oil", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "sesame oil", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    # ========== ADDITIONAL RECIPES (92-180) ==========
    # ========== BREAKFAST RECIPES ==========
    {
        "title": "Classic Pancakes",
        "description": "Fluffy buttermilk pancakes with maple syrup",
        "category": "breakfast",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Mix flour, sugar, baking powder, and salt",
            "Whisk buttermilk, eggs, and melted butter",
            "Combine wet and dry ingredients",
            "Cook on griddle until bubbles form",
            "Flip and cook until golden"
        ],
        "ingredients": [
            {"ingredient_name": "flour", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "buttermilk", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "sugar", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "baking powder", "quantity": 2, "unit": "teaspoons"}
        ]
    },
    {
        "title": "Eggs Benedict",
        "description": "Poached eggs on English muffins with hollandaise sauce",
        "category": "breakfast",
        "cuisine": "American",
        "difficulty": "Hard",
        "prep_time": 20,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Make hollandaise sauce with egg yolks and butter",
            "Toast English muffins",
            "Poach eggs in simmering water",
            "Layer ham, eggs, and hollandaise on muffins"
        ],
        "ingredients": [
            {"ingredient_name": "english muffins", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "eggs", "quantity": 8, "unit": "pieces"},
            {"ingredient_name": "canadian bacon", "quantity": 8, "unit": "slices"},
            {"ingredient_name": "butter", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "lemon juice", "quantity": 1, "unit": "tablespoon"},
            {"ingredient_name": "egg yolks", "quantity": 3, "unit": "pieces"}
        ]
    },
    {
        "title": "French Toast",
        "description": "Crispy on the outside, custardy on the inside",
        "category": "breakfast",
        "cuisine": "French",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Whisk eggs, milk, vanilla, and cinnamon",
            "Dip bread slices in mixture",
            "Cook on buttered griddle until golden",
            "Serve with maple syrup"
        ],
        "ingredients": [
            {"ingredient_name": "bread", "quantity": 8, "unit": "slices"},
            {"ingredient_name": "eggs", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "milk", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "vanilla extract", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "cinnamon", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "butter", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Breakfast Burrito",
        "description": "Loaded burrito with eggs, cheese, and bacon",
        "category": "breakfast",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Scramble eggs",
            "Cook bacon until crispy",
            "Warm tortillas",
            "Fill with eggs, bacon, cheese, and salsa",
            "Roll up tightly"
        ],
        "ingredients": [
            {"ingredient_name": "flour tortillas", "quantity": 4, "unit": "large"},
            {"ingredient_name": "eggs", "quantity": 8, "unit": "pieces"},
            {"ingredient_name": "bacon", "quantity": 8, "unit": "strips"},
            {"ingredient_name": "cheddar cheese", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "salsa", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Overnight Oats",
        "description": "No-cook oats soaked overnight with fruit and nuts",
        "category": "breakfast",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 0,
        "servings": 2,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Mix oats with milk and yogurt",
            "Add honey and vanilla",
            "Refrigerate overnight",
            "Top with fresh fruit and nuts"
        ],
        "ingredients": [
            {"ingredient_name": "rolled oats", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "milk", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "yogurt", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "honey", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "berries", "quantity": 1, "unit": "cups"}
        ]
    },
    {
        "title": "Shakshuka",
        "description": "Eggs poached in spiced tomato sauce",
        "category": "breakfast",
        "cuisine": "Middle Eastern",
        "difficulty": "Medium",
        "prep_time": 10,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Sauté onions and peppers",
            "Add tomatoes and spices",
            "Create wells and crack eggs into sauce",
            "Cover and cook until eggs set",
            "Serve with crusty bread"
        ],
        "ingredients": [
            {"ingredient_name": "eggs", "quantity": 6, "unit": "pieces"},
            {"ingredient_name": "crushed tomatoes", "quantity": 28, "unit": "oz"},
            {"ingredient_name": "bell pepper", "quantity": 1, "unit": "large"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "cumin", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "paprika", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "garlic", "quantity": 3, "unit": "cloves"}
        ]
    },
    {
        "title": "Avocado Egg Toast",
        "description": "Smashed avocado toast topped with a fried egg",
        "category": "breakfast",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 10,
        "servings": 2,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Toast bread until golden",
            "Mash avocado with salt and lime",
            "Fry eggs sunny side up",
            "Spread avocado on toast and top with egg",
            "Season with red pepper flakes"
        ],
        "ingredients": [
            {"ingredient_name": "bread", "quantity": 2, "unit": "slices"},
            {"ingredient_name": "avocado", "quantity": 1, "unit": "large"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "lime", "quantity": 0.5, "unit": "piece"},
            {"ingredient_name": "red pepper flakes", "quantity": 0.25, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Greek Yogurt Parfait",
        "description": "Layers of yogurt, granola, and fresh berries",
        "category": "breakfast",
        "cuisine": "Greek",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 0,
        "servings": 2,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Layer yogurt in glass",
            "Add granola layer",
            "Top with fresh berries",
            "Drizzle with honey",
            "Repeat layers"
        ],
        "ingredients": [
            {"ingredient_name": "greek yogurt", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "granola", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "mixed berries", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "honey", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Breakfast Hash",
        "description": "Crispy potatoes with peppers, onions, and eggs",
        "category": "breakfast",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Dice potatoes and cook until crispy",
            "Add peppers and onions",
            "Season with paprika and herbs",
            "Create wells and add eggs",
            "Cover until eggs are set"
        ],
        "ingredients": [
            {"ingredient_name": "potatoes", "quantity": 4, "unit": "medium"},
            {"ingredient_name": "bell pepper", "quantity": 1, "unit": "large"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "eggs", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "paprika", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "olive oil", "quantity": 3, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Banana Nut Muffins",
        "description": "Moist muffins with ripe bananas and walnuts",
        "category": "breakfast",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 25,
        "servings": 12,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Mash ripe bananas",
            "Mix with sugar, egg, and melted butter",
            "Add flour and baking soda",
            "Fold in walnuts",
            "Bake until golden"
        ],
        "ingredients": [
            {"ingredient_name": "bananas", "quantity": 3, "unit": "ripe"},
            {"ingredient_name": "flour", "quantity": 1.5, "unit": "cups"},
            {"ingredient_name": "sugar", "quantity": 0.75, "unit": "cups"},
            {"ingredient_name": "egg", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "butter", "quantity": 0.33, "unit": "cups"},
            {"ingredient_name": "walnuts", "quantity": 0.5, "unit": "cups"}
        ]
    },
    # ========== SEAFOOD RECIPES ==========
    {
        "title": "Garlic Butter Shrimp",
        "description": "Succulent shrimp in garlic butter sauce",
        "category": "seafood",
        "cuisine": "Italian",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["gluten-free", "keto"],
        "instructions": [
            "Melt butter in large skillet",
            "Add garlic and cook until fragrant",
            "Add shrimp and cook until pink",
            "Squeeze lemon and add parsley",
            "Serve immediately"
        ],
        "ingredients": [
            {"ingredient_name": "shrimp", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "garlic", "quantity": 6, "unit": "cloves"},
            {"ingredient_name": "lemon", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "parsley", "quantity": 0.25, "unit": "cups"}
        ]
    },
    {
        "title": "Fish and Chips",
        "description": "Beer-battered fish with crispy fries",
        "category": "seafood",
        "cuisine": "British",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 30,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Make beer batter with flour and beer",
            "Cut potatoes into chips and fry",
            "Dip fish in batter",
            "Fry until golden and crispy",
            "Serve with tartar sauce"
        ],
        "ingredients": [
            {"ingredient_name": "cod fillets", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "flour", "quantity": 1.5, "unit": "cups"},
            {"ingredient_name": "beer", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "potatoes", "quantity": 4, "unit": "large"},
            {"ingredient_name": "vegetable oil", "quantity": 4, "unit": "cups"}
        ]
    },
    {
        "title": "Seared Scallops",
        "description": "Pan-seared scallops with brown butter",
        "category": "seafood",
        "cuisine": "French",
        "difficulty": "Medium",
        "prep_time": 10,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["gluten-free", "keto"],
        "instructions": [
            "Pat scallops dry and season",
            "Heat oil in cast iron until smoking",
            "Sear scallops 2 minutes per side",
            "Add butter and baste",
            "Serve with brown butter"
        ],
        "ingredients": [
            {"ingredient_name": "sea scallops", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "butter", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "olive oil", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "lemon", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "thyme", "quantity": 4, "unit": "sprigs"}
        ]
    },
    {
        "title": "Coconut Curry Shrimp",
        "description": "Shrimp in creamy coconut curry sauce",
        "category": "seafood",
        "cuisine": "Thai",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Sauté garlic and ginger",
            "Add curry paste and cook until fragrant",
            "Pour in coconut milk",
            "Add shrimp and simmer until cooked",
            "Serve over rice"
        ],
        "ingredients": [
            {"ingredient_name": "shrimp", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "coconut milk", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "red curry paste", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "ginger", "quantity": 1, "unit": "tablespoon"},
            {"ingredient_name": "basil", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Grilled Swordfish",
        "description": "Herb-marinated swordfish steaks",
        "category": "seafood",
        "cuisine": "Mediterranean",
        "difficulty": "Easy",
        "prep_time": 30,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["gluten-free", "keto", "dairy-free"],
        "instructions": [
            "Marinate swordfish in olive oil and herbs",
            "Preheat grill to high",
            "Grill 4-5 minutes per side",
            "Squeeze lemon and serve"
        ],
        "ingredients": [
            {"ingredient_name": "swordfish steaks", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "olive oil", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "lemon", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "oregano", "quantity": 1, "unit": "tablespoon"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"}
        ]
    },
    {
        "title": "Tuna Poke Bowl",
        "description": "Hawaiian-style raw tuna bowl with rice",
        "category": "seafood",
        "cuisine": "Japanese",
        "difficulty": "Easy",
        "prep_time": 20,
        "cook_time": 0,
        "servings": 4,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Cube fresh tuna",
            "Marinate with soy sauce and sesame oil",
            "Prepare sushi rice",
            "Assemble bowls with tuna and toppings",
            "Garnish with sesame seeds"
        ],
        "ingredients": [
            {"ingredient_name": "sushi-grade tuna", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "sushi rice", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "soy sauce", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "sesame oil", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "avocado", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "cucumber", "quantity": 1, "unit": "medium"}
        ]
    },
    {
        "title": "Crab Cakes",
        "description": "Golden pan-fried crab cakes with remoulade",
        "category": "seafood",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Mix crab meat with breadcrumbs and seasonings",
            "Form into patties and chill",
            "Pan fry until golden on both sides",
            "Serve with remoulade sauce"
        ],
        "ingredients": [
            {"ingredient_name": "lump crab meat", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "breadcrumbs", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "mayonnaise", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "egg", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "dijon mustard", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "old bay seasoning", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Miso Glazed Salmon",
        "description": "Broiled salmon with sweet miso glaze",
        "category": "seafood",
        "cuisine": "Japanese",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Mix miso, mirin, and sugar",
            "Coat salmon with glaze",
            "Broil until caramelized",
            "Garnish with green onions"
        ],
        "ingredients": [
            {"ingredient_name": "salmon fillets", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "white miso paste", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "mirin", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "sugar", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "green onions", "quantity": 3, "unit": "stalks"}
        ]
    },
    {
        "title": "Seafood Paella",
        "description": "Spanish rice dish with mixed seafood and saffron",
        "category": "seafood",
        "cuisine": "Spanish",
        "difficulty": "Hard",
        "prep_time": 30,
        "cook_time": 45,
        "servings": 6,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Toast saffron in warm broth",
            "Sauté vegetables and rice",
            "Add broth and simmer",
            "Add seafood and cook until done",
            "Let rest to form socarrat"
        ],
        "ingredients": [
            {"ingredient_name": "arborio rice", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "shrimp", "quantity": 0.5, "unit": "lbs"},
            {"ingredient_name": "mussels", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "clams", "quantity": 12, "unit": "pieces"},
            {"ingredient_name": "chicken broth", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "saffron", "quantity": 1, "unit": "pinch"},
            {"ingredient_name": "bell pepper", "quantity": 1, "unit": "large"}
        ]
    },
    {
        "title": "Lobster Rolls",
        "description": "Maine-style lobster salad in buttered rolls",
        "category": "seafood",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Cook and chop lobster meat",
            "Mix with mayonnaise and celery",
            "Toast split-top rolls in butter",
            "Fill with lobster salad"
        ],
        "ingredients": [
            {"ingredient_name": "lobster meat", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "mayonnaise", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "celery", "quantity": 2, "unit": "stalks"},
            {"ingredient_name": "hot dog buns", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "butter", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "lemon juice", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    # ========== BEEF RECIPES ==========
    {
        "title": "Beef Bourguignon",
        "description": "French braised beef in red wine sauce",
        "category": "beef",
        "cuisine": "French",
        "difficulty": "Hard",
        "prep_time": 30,
        "cook_time": 180,
        "servings": 6,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Brown beef cubes in batches",
            "Sauté vegetables",
            "Add wine and broth",
            "Braise in oven for 3 hours",
            "Add mushrooms and pearl onions"
        ],
        "ingredients": [
            {"ingredient_name": "beef chuck", "quantity": 3, "unit": "lbs"},
            {"ingredient_name": "red wine", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "beef broth", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "bacon", "quantity": 6, "unit": "strips"},
            {"ingredient_name": "mushrooms", "quantity": 8, "unit": "oz"},
            {"ingredient_name": "pearl onions", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "carrots", "quantity": 4, "unit": "medium"}
        ]
    },
    {
        "title": "Korean BBQ Beef",
        "description": "Thinly sliced marinated beef (Bulgogi)",
        "category": "beef",
        "cuisine": "Korean",
        "difficulty": "Easy",
        "prep_time": 120,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["dairy-free"],
        "instructions": [
            "Slice beef very thin",
            "Make marinade with soy sauce, pear, and sesame",
            "Marinate for 2+ hours",
            "Grill or pan fry quickly",
            "Serve with rice and kimchi"
        ],
        "ingredients": [
            {"ingredient_name": "ribeye steak", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "soy sauce", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "asian pear", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "sesame oil", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "garlic", "quantity": 6, "unit": "cloves"},
            {"ingredient_name": "green onions", "quantity": 4, "unit": "stalks"}
        ]
    },
    {
        "title": "Beef Stroganoff",
        "description": "Tender beef in creamy mushroom sauce",
        "category": "beef",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 15,
        "cook_time": 30,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Slice beef and season",
            "Brown beef quickly and set aside",
            "Sauté onions and mushrooms",
            "Add broth and sour cream",
            "Return beef and serve over noodles"
        ],
        "ingredients": [
            {"ingredient_name": "sirloin steak", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "mushrooms", "quantity": 8, "unit": "oz"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "large"},
            {"ingredient_name": "beef broth", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "sour cream", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "egg noodles", "quantity": 12, "unit": "oz"}
        ]
    },
    {
        "title": "Philly Cheesesteak",
        "description": "Sliced steak with peppers and melted cheese",
        "category": "beef",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Slice steak very thin",
            "Sauté peppers and onions",
            "Cook steak quickly on high heat",
            "Melt cheese over steak",
            "Serve on hoagie rolls"
        ],
        "ingredients": [
            {"ingredient_name": "ribeye steak", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "hoagie rolls", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "provolone cheese", "quantity": 8, "unit": "slices"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "large"},
            {"ingredient_name": "bell pepper", "quantity": 1, "unit": "large"}
        ]
    },
    {
        "title": "Grilled Ribeye Steak",
        "description": "Perfectly grilled steak with herb butter",
        "category": "beef",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 30,
        "cook_time": 15,
        "servings": 2,
        "diet_tags": ["gluten-free", "keto"],
        "instructions": [
            "Bring steak to room temperature",
            "Season generously with salt and pepper",
            "Grill to desired doneness",
            "Rest for 5 minutes",
            "Top with herb butter"
        ],
        "ingredients": [
            {"ingredient_name": "ribeye steak", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "fresh rosemary", "quantity": 2, "unit": "sprigs"},
            {"ingredient_name": "garlic", "quantity": 2, "unit": "cloves"},
            {"ingredient_name": "salt", "quantity": 2, "unit": "teaspoons"}
        ]
    },
    {
        "title": "Beef Enchiladas",
        "description": "Rolled tortillas with seasoned beef and red sauce",
        "category": "beef",
        "cuisine": "Mexican",
        "difficulty": "Medium",
        "prep_time": 25,
        "cook_time": 30,
        "servings": 6,
        "diet_tags": [],
        "instructions": [
            "Brown ground beef with onions",
            "Season with cumin and chili powder",
            "Roll in tortillas with cheese",
            "Cover with enchilada sauce",
            "Bake until bubbly"
        ],
        "ingredients": [
            {"ingredient_name": "ground beef", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "flour tortillas", "quantity": 8, "unit": "pieces"},
            {"ingredient_name": "enchilada sauce", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "cheddar cheese", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "cumin", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Mongolian Beef",
        "description": "Sweet and savory stir-fried beef",
        "category": "beef",
        "cuisine": "Chinese",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["dairy-free"],
        "instructions": [
            "Slice flank steak thin",
            "Coat in cornstarch and fry until crispy",
            "Make sauce with soy sauce and brown sugar",
            "Toss beef in sauce",
            "Garnish with green onions"
        ],
        "ingredients": [
            {"ingredient_name": "flank steak", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "soy sauce", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "brown sugar", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "cornstarch", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "green onions", "quantity": 6, "unit": "stalks"}
        ]
    },
    {
        "title": "Beef Fajitas",
        "description": "Sizzling strips of beef with peppers and onions",
        "category": "beef",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 30,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Marinate sliced steak in lime and spices",
            "Slice peppers and onions",
            "Cook steak over high heat",
            "Sauté vegetables",
            "Serve with warm tortillas"
        ],
        "ingredients": [
            {"ingredient_name": "skirt steak", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "bell peppers", "quantity": 3, "unit": "pieces"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "large"},
            {"ingredient_name": "lime", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "cumin", "quantity": 1, "unit": "tablespoon"},
            {"ingredient_name": "flour tortillas", "quantity": 8, "unit": "pieces"}
        ]
    },
    {
        "title": "Swedish Meatballs",
        "description": "Tender meatballs in creamy gravy",
        "category": "beef",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 30,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Mix ground beef and pork with breadcrumbs",
            "Form into small meatballs",
            "Brown meatballs in skillet",
            "Make creamy gravy",
            "Simmer meatballs in gravy"
        ],
        "ingredients": [
            {"ingredient_name": "ground beef", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "ground pork", "quantity": 0.5, "unit": "lb"},
            {"ingredient_name": "breadcrumbs", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "heavy cream", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "beef broth", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "egg", "quantity": 1, "unit": "piece"}
        ]
    },
    {
        "title": "Braised Short Ribs",
        "description": "Fall-off-the-bone beef short ribs",
        "category": "beef",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 180,
        "servings": 4,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Season and sear short ribs",
            "Sauté mirepoix vegetables",
            "Add wine and broth",
            "Braise in oven for 3 hours",
            "Reduce sauce and serve"
        ],
        "ingredients": [
            {"ingredient_name": "beef short ribs", "quantity": 4, "unit": "lbs"},
            {"ingredient_name": "red wine", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "beef broth", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "carrots", "quantity": 3, "unit": "medium"},
            {"ingredient_name": "celery", "quantity": 3, "unit": "stalks"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "large"}
        ]
    },
    # ========== DESSERT RECIPES ==========
    {
        "title": "Chocolate Chip Cookies",
        "description": "Chewy cookies with melty chocolate chips",
        "category": "dessert",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 12,
        "servings": 24,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Cream butter and sugars",
            "Add eggs and vanilla",
            "Mix in flour and baking soda",
            "Fold in chocolate chips",
            "Bake until edges are golden"
        ],
        "ingredients": [
            {"ingredient_name": "butter", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "sugar", "quantity": 0.75, "unit": "cups"},
            {"ingredient_name": "brown sugar", "quantity": 0.75, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "flour", "quantity": 2.25, "unit": "cups"},
            {"ingredient_name": "chocolate chips", "quantity": 2, "unit": "cups"}
        ]
    },
    {
        "title": "Tiramisu",
        "description": "Italian coffee-flavored layered dessert",
        "category": "dessert",
        "cuisine": "Italian",
        "difficulty": "Medium",
        "prep_time": 30,
        "cook_time": 0,
        "servings": 8,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Mix mascarpone with sugar and egg yolks",
            "Whip cream and fold in",
            "Dip ladyfingers in espresso",
            "Layer cream and cookies",
            "Dust with cocoa powder and chill"
        ],
        "ingredients": [
            {"ingredient_name": "mascarpone cheese", "quantity": 16, "unit": "oz"},
            {"ingredient_name": "ladyfinger cookies", "quantity": 24, "unit": "pieces"},
            {"ingredient_name": "espresso", "quantity": 1.5, "unit": "cups"},
            {"ingredient_name": "egg yolks", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "sugar", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "cocoa powder", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Apple Pie",
        "description": "Classic double-crust apple pie with cinnamon",
        "category": "dessert",
        "cuisine": "American",
        "difficulty": "Hard",
        "prep_time": 45,
        "cook_time": 55,
        "servings": 8,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Make pie crust from scratch",
            "Slice apples and toss with sugar and spices",
            "Fill bottom crust with apples",
            "Add top crust and crimp edges",
            "Bake until golden and bubbly"
        ],
        "ingredients": [
            {"ingredient_name": "apples", "quantity": 6, "unit": "large"},
            {"ingredient_name": "sugar", "quantity": 0.75, "unit": "cups"},
            {"ingredient_name": "flour", "quantity": 2.5, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "cinnamon", "quantity": 2, "unit": "teaspoons"},
            {"ingredient_name": "lemon juice", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Crème Brûlée",
        "description": "Creamy custard with caramelized sugar top",
        "category": "dessert",
        "cuisine": "French",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 45,
        "servings": 6,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Heat cream with vanilla bean",
            "Whisk egg yolks with sugar",
            "Temper cream into yolks",
            "Bake in water bath",
            "Torch sugar to caramelize"
        ],
        "ingredients": [
            {"ingredient_name": "heavy cream", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "egg yolks", "quantity": 5, "unit": "pieces"},
            {"ingredient_name": "sugar", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "vanilla bean", "quantity": 1, "unit": "piece"}
        ]
    },
    {
        "title": "Brownies",
        "description": "Fudgy chocolate brownies",
        "category": "dessert",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 30,
        "servings": 16,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Melt butter and chocolate together",
            "Whisk in sugar and eggs",
            "Add flour and cocoa powder",
            "Pour into pan and bake",
            "Cool before cutting"
        ],
        "ingredients": [
            {"ingredient_name": "butter", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "sugar", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "cocoa powder", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "flour", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "chocolate chips", "quantity": 1, "unit": "cups"}
        ]
    },
    {
        "title": "Panna Cotta",
        "description": "Italian cream dessert with berry sauce",
        "category": "dessert",
        "cuisine": "Italian",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 5,
        "servings": 6,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Bloom gelatin in cold water",
            "Heat cream with sugar and vanilla",
            "Stir in gelatin until dissolved",
            "Pour into molds and chill",
            "Serve with berry sauce"
        ],
        "ingredients": [
            {"ingredient_name": "heavy cream", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "sugar", "quantity": 0.33, "unit": "cups"},
            {"ingredient_name": "vanilla extract", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "gelatin", "quantity": 2, "unit": "teaspoons"},
            {"ingredient_name": "mixed berries", "quantity": 2, "unit": "cups"}
        ]
    },
    {
        "title": "Lemon Bars",
        "description": "Tangy lemon curd on buttery shortbread",
        "category": "dessert",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 45,
        "servings": 16,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Make shortbread crust and par-bake",
            "Whisk eggs, sugar, and lemon juice",
            "Pour over crust",
            "Bake until set",
            "Dust with powdered sugar"
        ],
        "ingredients": [
            {"ingredient_name": "butter", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "flour", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "sugar", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "lemon juice", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "powdered sugar", "quantity": 0.25, "unit": "cups"}
        ]
    },
    {
        "title": "Cheesecake",
        "description": "Creamy New York style cheesecake",
        "category": "dessert",
        "cuisine": "American",
        "difficulty": "Hard",
        "prep_time": 30,
        "cook_time": 75,
        "servings": 12,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Make graham cracker crust",
            "Beat cream cheese until smooth",
            "Add sugar, eggs, and sour cream",
            "Bake in water bath",
            "Cool slowly to prevent cracks"
        ],
        "ingredients": [
            {"ingredient_name": "cream cheese", "quantity": 32, "unit": "oz"},
            {"ingredient_name": "sugar", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "sour cream", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "graham crackers", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Banana Pudding",
        "description": "Southern layered pudding with vanilla wafers",
        "category": "dessert",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 20,
        "cook_time": 0,
        "servings": 10,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Make vanilla pudding",
            "Layer vanilla wafers",
            "Add sliced bananas",
            "Top with pudding",
            "Repeat and chill"
        ],
        "ingredients": [
            {"ingredient_name": "vanilla pudding mix", "quantity": 2, "unit": "boxes"},
            {"ingredient_name": "milk", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "bananas", "quantity": 4, "unit": "medium"},
            {"ingredient_name": "vanilla wafers", "quantity": 1, "unit": "box"},
            {"ingredient_name": "whipped cream", "quantity": 2, "unit": "cups"}
        ]
    },
    {
        "title": "Churros",
        "description": "Fried dough sticks coated in cinnamon sugar",
        "category": "dessert",
        "cuisine": "Spanish",
        "difficulty": "Medium",
        "prep_time": 15,
        "cook_time": 20,
        "servings": 12,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Make choux pastry dough",
            "Pipe strips into hot oil",
            "Fry until golden",
            "Roll in cinnamon sugar",
            "Serve with chocolate sauce"
        ],
        "ingredients": [
            {"ingredient_name": "flour", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 3, "unit": "pieces"},
            {"ingredient_name": "sugar", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "cinnamon", "quantity": 2, "unit": "teaspoons"},
            {"ingredient_name": "vegetable oil", "quantity": 4, "unit": "cups"}
        ]
    },
    # ========== SALAD RECIPES ==========
    {
        "title": "Caesar Salad",
        "description": "Classic romaine salad with Caesar dressing",
        "category": "salad",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 0,
        "servings": 4,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Chop romaine lettuce",
            "Make Caesar dressing",
            "Toss lettuce with dressing",
            "Top with croutons and parmesan"
        ],
        "ingredients": [
            {"ingredient_name": "romaine lettuce", "quantity": 2, "unit": "heads"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "croutons", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "caesar dressing", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "lemon", "quantity": 1, "unit": "piece"}
        ]
    },
    {
        "title": "Cobb Salad",
        "description": "Hearty salad with chicken, bacon, and blue cheese",
        "category": "salad",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 20,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["gluten-free", "keto"],
        "instructions": [
            "Grill and slice chicken",
            "Cook bacon until crispy",
            "Hard boil eggs",
            "Arrange toppings in rows on lettuce",
            "Serve with ranch dressing"
        ],
        "ingredients": [
            {"ingredient_name": "mixed greens", "quantity": 8, "unit": "cups"},
            {"ingredient_name": "chicken breast", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "bacon", "quantity": 6, "unit": "strips"},
            {"ingredient_name": "eggs", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "blue cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "avocado", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "cherry tomatoes", "quantity": 1, "unit": "cups"}
        ]
    },
    {
        "title": "Asian Sesame Salad",
        "description": "Crunchy salad with sesame ginger dressing",
        "category": "salad",
        "cuisine": "Asian",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 0,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan"],
        "instructions": [
            "Shred cabbage and carrots",
            "Make sesame ginger dressing",
            "Toss vegetables with dressing",
            "Top with crispy wontons and sesame seeds"
        ],
        "ingredients": [
            {"ingredient_name": "napa cabbage", "quantity": 1, "unit": "head"},
            {"ingredient_name": "carrots", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "edamame", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "sesame seeds", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "rice vinegar", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "sesame oil", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Quinoa Power Bowl",
        "description": "Protein-packed quinoa with roasted vegetables",
        "category": "salad",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Cook quinoa according to package",
            "Roast sweet potato and chickpeas",
            "Assemble bowls with greens",
            "Top with tahini dressing"
        ],
        "ingredients": [
            {"ingredient_name": "quinoa", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "sweet potato", "quantity": 1, "unit": "large"},
            {"ingredient_name": "chickpeas", "quantity": 15, "unit": "oz"},
            {"ingredient_name": "kale", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "tahini", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "lemon juice", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Waldorf Salad",
        "description": "Classic salad with apples, grapes, and walnuts",
        "category": "salad",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 0,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Dice apples and celery",
            "Halve grapes",
            "Mix with mayonnaise and lemon",
            "Add walnuts and serve on lettuce"
        ],
        "ingredients": [
            {"ingredient_name": "apples", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "celery", "quantity": 2, "unit": "stalks"},
            {"ingredient_name": "grapes", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "walnuts", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "mayonnaise", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "lemon juice", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    # ========== SIDES RECIPES ==========
    {
        "title": "Garlic Mashed Potatoes",
        "description": "Creamy potatoes with roasted garlic",
        "category": "sides",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 25,
        "servings": 6,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Boil potatoes until tender",
            "Roast garlic until soft",
            "Mash potatoes with butter and cream",
            "Mix in roasted garlic",
            "Season to taste"
        ],
        "ingredients": [
            {"ingredient_name": "potatoes", "quantity": 3, "unit": "lbs"},
            {"ingredient_name": "butter", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "heavy cream", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 1, "unit": "head"},
            {"ingredient_name": "salt", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Roasted Brussels Sprouts",
        "description": "Crispy sprouts with balsamic glaze",
        "category": "sides",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Halve brussels sprouts",
            "Toss with olive oil and salt",
            "Roast at high heat until crispy",
            "Drizzle with balsamic glaze"
        ],
        "ingredients": [
            {"ingredient_name": "brussels sprouts", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "olive oil", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "balsamic vinegar", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "salt", "quantity": 0.5, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Cornbread",
        "description": "Sweet Southern-style cornbread",
        "category": "sides",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 25,
        "servings": 9,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Mix cornmeal, flour, and sugar",
            "Add eggs, milk, and melted butter",
            "Pour into greased pan",
            "Bake until golden"
        ],
        "ingredients": [
            {"ingredient_name": "cornmeal", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "flour", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "sugar", "quantity": 0.33, "unit": "cups"},
            {"ingredient_name": "egg", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "milk", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 0.33, "unit": "cups"}
        ]
    },
    {
        "title": "Coleslaw",
        "description": "Creamy cabbage slaw",
        "category": "sides",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 0,
        "servings": 8,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Shred cabbage and carrots",
            "Mix mayonnaise, vinegar, and sugar",
            "Toss vegetables with dressing",
            "Chill before serving"
        ],
        "ingredients": [
            {"ingredient_name": "cabbage", "quantity": 1, "unit": "head"},
            {"ingredient_name": "carrots", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "mayonnaise", "quantity": 0.75, "unit": "cups"},
            {"ingredient_name": "apple cider vinegar", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "sugar", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Mac and Cheese",
        "description": "Creamy baked macaroni and cheese",
        "category": "sides",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 30,
        "servings": 8,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Cook macaroni until al dente",
            "Make cheese sauce with butter and milk",
            "Mix pasta with cheese sauce",
            "Top with breadcrumbs",
            "Bake until golden"
        ],
        "ingredients": [
            {"ingredient_name": "elbow macaroni", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "cheddar cheese", "quantity": 3, "unit": "cups"},
            {"ingredient_name": "milk", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "flour", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "breadcrumbs", "quantity": 0.5, "unit": "cups"}
        ]
    },
    # ========== SNACK/APPETIZER RECIPES ==========
    {
        "title": "Guacamole",
        "description": "Fresh avocado dip with lime and cilantro",
        "category": "appetizer",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 0,
        "servings": 6,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Mash ripe avocados",
            "Add lime juice, cilantro, and onion",
            "Season with salt and cumin",
            "Serve with tortilla chips"
        ],
        "ingredients": [
            {"ingredient_name": "avocados", "quantity": 3, "unit": "ripe"},
            {"ingredient_name": "lime", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "cilantro", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "red onion", "quantity": 0.25, "unit": "medium"},
            {"ingredient_name": "jalapeno", "quantity": 1, "unit": "piece"}
        ]
    },
    {
        "title": "Spinach Artichoke Dip",
        "description": "Hot and creamy party dip",
        "category": "appetizer",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 25,
        "servings": 10,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Mix cream cheese, sour cream, and mayo",
            "Add spinach and artichokes",
            "Stir in parmesan and garlic",
            "Bake until bubbly"
        ],
        "ingredients": [
            {"ingredient_name": "cream cheese", "quantity": 8, "unit": "oz"},
            {"ingredient_name": "spinach", "quantity": 10, "unit": "oz"},
            {"ingredient_name": "artichoke hearts", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "sour cream", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 3, "unit": "cloves"}
        ]
    },
    {
        "title": "Bruschetta",
        "description": "Toasted bread with fresh tomato topping",
        "category": "appetizer",
        "cuisine": "Italian",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 5,
        "servings": 8,
        "diet_tags": ["vegetarian", "vegan"],
        "instructions": [
            "Dice tomatoes and mix with basil",
            "Add garlic and olive oil",
            "Toast baguette slices",
            "Top with tomato mixture"
        ],
        "ingredients": [
            {"ingredient_name": "tomatoes", "quantity": 4, "unit": "medium"},
            {"ingredient_name": "fresh basil", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "baguette", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "garlic", "quantity": 2, "unit": "cloves"},
            {"ingredient_name": "olive oil", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "balsamic vinegar", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Deviled Eggs",
        "description": "Classic stuffed egg appetizer",
        "category": "appetizer",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 20,
        "cook_time": 12,
        "servings": 12,
        "diet_tags": ["vegetarian", "gluten-free", "keto"],
        "instructions": [
            "Hard boil eggs and cool",
            "Halve eggs and remove yolks",
            "Mix yolks with mayo and mustard",
            "Pipe filling into egg whites",
            "Sprinkle with paprika"
        ],
        "ingredients": [
            {"ingredient_name": "eggs", "quantity": 12, "unit": "pieces"},
            {"ingredient_name": "mayonnaise", "quantity": 0.33, "unit": "cups"},
            {"ingredient_name": "dijon mustard", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "paprika", "quantity": 0.5, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Caprese Skewers",
        "description": "Fresh mozzarella and tomato on sticks",
        "category": "appetizer",
        "cuisine": "Italian",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 0,
        "servings": 12,
        "diet_tags": ["vegetarian", "gluten-free", "keto"],
        "instructions": [
            "Thread mozzarella balls on skewers",
            "Add cherry tomatoes and basil",
            "Drizzle with olive oil and balsamic",
            "Season with salt and pepper"
        ],
        "ingredients": [
            {"ingredient_name": "mozzarella balls", "quantity": 12, "unit": "oz"},
            {"ingredient_name": "cherry tomatoes", "quantity": 1, "unit": "pint"},
            {"ingredient_name": "fresh basil", "quantity": 24, "unit": "leaves"},
            {"ingredient_name": "olive oil", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "balsamic glaze", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    # ========== ADDITIONAL RECIPES TO REACH 180 ==========
    # ========== SOUPS ==========
    {
        "title": "Tom Yum Soup",
        "description": "Spicy Thai hot and sour soup with shrimp",
        "category": "soup",
        "cuisine": "Thai",
        "difficulty": "Medium",
        "prep_time": 15,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Bring broth to boil with lemongrass and galangal",
            "Add mushrooms and tomatoes",
            "Add shrimp and cook until pink",
            "Season with fish sauce and lime juice",
            "Garnish with cilantro"
        ],
        "ingredients": [
            {"ingredient_name": "shrimp", "quantity": 0.5, "unit": "lb"},
            {"ingredient_name": "chicken broth", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "lemongrass", "quantity": 2, "unit": "stalks"},
            {"ingredient_name": "mushrooms", "quantity": 1, "unit": "cup"},
            {"ingredient_name": "lime", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "fish sauce", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "French Onion Soup",
        "description": "Caramelized onion soup with melted gruyere",
        "category": "soup",
        "cuisine": "French",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 60,
        "servings": 6,
        "diet_tags": [],
        "instructions": [
            "Slowly caramelize onions in butter",
            "Add wine and reduce",
            "Add beef broth and simmer",
            "Ladle into oven-safe bowls",
            "Top with bread and gruyere, broil until bubbly"
        ],
        "ingredients": [
            {"ingredient_name": "onions", "quantity": 4, "unit": "large"},
            {"ingredient_name": "beef broth", "quantity": 6, "unit": "cups"},
            {"ingredient_name": "gruyere cheese", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "white wine", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "baguette", "quantity": 1, "unit": "piece"}
        ]
    },
    {
        "title": "Miso Soup",
        "description": "Traditional Japanese soup with tofu and seaweed",
        "category": "soup",
        "cuisine": "Japanese",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan"],
        "instructions": [
            "Bring dashi to simmer",
            "Add tofu cubes",
            "Dissolve miso paste in broth",
            "Add wakame seaweed",
            "Garnish with green onions"
        ],
        "ingredients": [
            {"ingredient_name": "dashi", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "miso paste", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "tofu", "quantity": 8, "unit": "oz"},
            {"ingredient_name": "wakame seaweed", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "green onions", "quantity": 2, "unit": "stalks"}
        ]
    },
    {
        "title": "Clam Chowder",
        "description": "Creamy New England style chowder",
        "category": "soup",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 30,
        "servings": 6,
        "diet_tags": [],
        "instructions": [
            "Cook bacon until crispy",
            "Sauté onions and celery",
            "Add potatoes and clam juice",
            "Simmer until potatoes are tender",
            "Add cream and clams"
        ],
        "ingredients": [
            {"ingredient_name": "clams", "quantity": 2, "unit": "cans"},
            {"ingredient_name": "potatoes", "quantity": 3, "unit": "medium"},
            {"ingredient_name": "bacon", "quantity": 4, "unit": "strips"},
            {"ingredient_name": "heavy cream", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "celery", "quantity": 2, "unit": "stalks"}
        ]
    },
    {
        "title": "Gazpacho",
        "description": "Chilled Spanish tomato soup",
        "category": "soup",
        "cuisine": "Spanish",
        "difficulty": "Easy",
        "prep_time": 20,
        "cook_time": 0,
        "servings": 6,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Blend tomatoes, cucumber, and peppers",
            "Add bread for thickness",
            "Season with garlic and sherry vinegar",
            "Chill for at least 2 hours",
            "Serve cold with diced vegetables"
        ],
        "ingredients": [
            {"ingredient_name": "tomatoes", "quantity": 2, "unit": "lbs"},
            {"ingredient_name": "cucumber", "quantity": 1, "unit": "large"},
            {"ingredient_name": "bell pepper", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "garlic", "quantity": 2, "unit": "cloves"},
            {"ingredient_name": "olive oil", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "sherry vinegar", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    # ========== VEGETARIAN MAINS ==========
    {
        "title": "Mushroom Risotto",
        "description": "Creamy Italian rice with porcini mushrooms",
        "category": "vegetarian",
        "cuisine": "Italian",
        "difficulty": "Medium",
        "prep_time": 15,
        "cook_time": 35,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Toast arborio rice in butter",
            "Add wine and let absorb",
            "Gradually add warm broth",
            "Stir in sautéed mushrooms",
            "Finish with parmesan and butter"
        ],
        "ingredients": [
            {"ingredient_name": "arborio rice", "quantity": 1.5, "unit": "cups"},
            {"ingredient_name": "mushrooms", "quantity": 12, "unit": "oz"},
            {"ingredient_name": "vegetable broth", "quantity": 5, "unit": "cups"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "white wine", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Vegetable Curry",
        "description": "Aromatic Indian vegetable curry with coconut milk",
        "category": "vegetarian",
        "cuisine": "Indian",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Sauté onions with curry paste",
            "Add mixed vegetables",
            "Pour in coconut milk",
            "Simmer until vegetables are tender",
            "Serve over rice with cilantro"
        ],
        "ingredients": [
            {"ingredient_name": "mixed vegetables", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "coconut milk", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "curry paste", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "large"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "rice", "quantity": 2, "unit": "cups"}
        ]
    },
    {
        "title": "Eggplant Parmesan",
        "description": "Breaded eggplant with marinara and mozzarella",
        "category": "vegetarian",
        "cuisine": "Italian",
        "difficulty": "Medium",
        "prep_time": 30,
        "cook_time": 45,
        "servings": 6,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Slice and salt eggplant",
            "Bread with flour, egg, and breadcrumbs",
            "Fry until golden",
            "Layer with marinara and cheese",
            "Bake until bubbly"
        ],
        "ingredients": [
            {"ingredient_name": "eggplant", "quantity": 2, "unit": "large"},
            {"ingredient_name": "marinara sauce", "quantity": 3, "unit": "cups"},
            {"ingredient_name": "mozzarella cheese", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "parmesan cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "breadcrumbs", "quantity": 1.5, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 3, "unit": "pieces"}
        ]
    },
    {
        "title": "Black Bean Tacos",
        "description": "Spiced black beans in corn tortillas",
        "category": "vegetarian",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["vegetarian", "vegan", "gluten-free"],
        "instructions": [
            "Season and heat black beans",
            "Warm corn tortillas",
            "Top with beans, salsa, and avocado",
            "Add cilantro and lime"
        ],
        "ingredients": [
            {"ingredient_name": "black beans", "quantity": 30, "unit": "oz"},
            {"ingredient_name": "corn tortillas", "quantity": 8, "unit": "pieces"},
            {"ingredient_name": "avocado", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "salsa", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "cilantro", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "lime", "quantity": 1, "unit": "piece"}
        ]
    },
    {
        "title": "Stuffed Bell Peppers",
        "description": "Peppers filled with rice and vegetables",
        "category": "vegetarian",
        "cuisine": "Mediterranean",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 40,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Cut tops off peppers and remove seeds",
            "Cook rice with herbs and vegetables",
            "Stuff peppers with rice mixture",
            "Top with cheese",
            "Bake until peppers are tender"
        ],
        "ingredients": [
            {"ingredient_name": "bell peppers", "quantity": 4, "unit": "large"},
            {"ingredient_name": "rice", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "diced tomatoes", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "feta cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "oregano", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    # ========== QUICK MEALS ==========
    {
        "title": "BLT Sandwich",
        "description": "Classic bacon, lettuce, and tomato sandwich",
        "category": "quick-meals",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 10,
        "servings": 2,
        "diet_tags": [],
        "instructions": [
            "Cook bacon until crispy",
            "Toast bread",
            "Spread mayo on bread",
            "Layer bacon, lettuce, and tomato"
        ],
        "ingredients": [
            {"ingredient_name": "bacon", "quantity": 8, "unit": "strips"},
            {"ingredient_name": "bread", "quantity": 4, "unit": "slices"},
            {"ingredient_name": "lettuce", "quantity": 4, "unit": "leaves"},
            {"ingredient_name": "tomato", "quantity": 1, "unit": "large"},
            {"ingredient_name": "mayonnaise", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    {
        "title": "Quesadilla",
        "description": "Crispy tortilla with melted cheese",
        "category": "quick-meals",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 10,
        "servings": 2,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Place tortilla in pan",
            "Add cheese and fillings",
            "Fold and cook until golden",
            "Flip and cook other side",
            "Serve with salsa and sour cream"
        ],
        "ingredients": [
            {"ingredient_name": "flour tortillas", "quantity": 2, "unit": "large"},
            {"ingredient_name": "cheddar cheese", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "salsa", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "sour cream", "quantity": 0.25, "unit": "cups"}
        ]
    },
    {
        "title": "Egg Fried Rice",
        "description": "Quick stir-fried rice with vegetables",
        "category": "quick-meals",
        "cuisine": "Chinese",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 10,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Heat oil in wok",
            "Scramble eggs and set aside",
            "Stir-fry vegetables",
            "Add cold rice and soy sauce",
            "Mix in eggs and serve"
        ],
        "ingredients": [
            {"ingredient_name": "cooked rice", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 3, "unit": "pieces"},
            {"ingredient_name": "peas", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "carrots", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "soy sauce", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "green onions", "quantity": 3, "unit": "stalks"}
        ]
    },
    {
        "title": "Tuna Melt",
        "description": "Open-faced tuna sandwich with melted cheese",
        "category": "quick-meals",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 5,
        "servings": 2,
        "diet_tags": [],
        "instructions": [
            "Mix tuna with mayo and celery",
            "Spread on bread slices",
            "Top with cheese",
            "Broil until cheese melts"
        ],
        "ingredients": [
            {"ingredient_name": "canned tuna", "quantity": 10, "unit": "oz"},
            {"ingredient_name": "bread", "quantity": 4, "unit": "slices"},
            {"ingredient_name": "mayonnaise", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "cheddar cheese", "quantity": 4, "unit": "slices"},
            {"ingredient_name": "celery", "quantity": 1, "unit": "stalk"}
        ]
    },
    {
        "title": "Ramen Noodles",
        "description": "Quick noodle soup with soft boiled egg",
        "category": "quick-meals",
        "cuisine": "Japanese",
        "difficulty": "Easy",
        "prep_time": 5,
        "cook_time": 15,
        "servings": 2,
        "diet_tags": [],
        "instructions": [
            "Boil broth with seasonings",
            "Cook ramen noodles",
            "Soft boil eggs",
            "Assemble bowls with noodles and broth",
            "Top with egg, green onions, and nori"
        ],
        "ingredients": [
            {"ingredient_name": "ramen noodles", "quantity": 2, "unit": "packages"},
            {"ingredient_name": "chicken broth", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "green onions", "quantity": 2, "unit": "stalks"},
            {"ingredient_name": "soy sauce", "quantity": 2, "unit": "tablespoons"}
        ]
    },
    # ========== PORK RECIPES ==========
    {
        "title": "Pulled Pork",
        "description": "Slow-cooked shredded pork with BBQ sauce",
        "category": "family-dinner",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 480,
        "servings": 8,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Season pork shoulder with dry rub",
            "Place in slow cooker",
            "Cook on low for 8 hours",
            "Shred with forks",
            "Mix with BBQ sauce"
        ],
        "ingredients": [
            {"ingredient_name": "pork shoulder", "quantity": 4, "unit": "lbs"},
            {"ingredient_name": "bbq sauce", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "brown sugar", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "paprika", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "garlic powder", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Pork Tenderloin",
        "description": "Herb-roasted pork with pan sauce",
        "category": "family-dinner",
        "cuisine": "American",
        "difficulty": "Medium",
        "prep_time": 15,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Season pork with herbs",
            "Sear on all sides",
            "Roast in oven until done",
            "Rest before slicing",
            "Make pan sauce with wine and butter"
        ],
        "ingredients": [
            {"ingredient_name": "pork tenderloin", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "rosemary", "quantity": 2, "unit": "sprigs"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "butter", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "white wine", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Pork Schnitzel",
        "description": "Crispy breaded pork cutlets",
        "category": "family-dinner",
        "cuisine": "German",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Pound pork cutlets thin",
            "Dredge in flour, egg, breadcrumbs",
            "Fry in butter until golden",
            "Serve with lemon wedges"
        ],
        "ingredients": [
            {"ingredient_name": "pork cutlets", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "flour", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "breadcrumbs", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "lemon", "quantity": 1, "unit": "piece"}
        ]
    },
    {
        "title": "Carnitas",
        "description": "Mexican-style braised pork",
        "category": "family-dinner",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 240,
        "servings": 8,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Season pork with spices",
            "Braise in orange juice",
            "Shred when tender",
            "Crisp under broiler",
            "Serve in tortillas"
        ],
        "ingredients": [
            {"ingredient_name": "pork shoulder", "quantity": 3, "unit": "lbs"},
            {"ingredient_name": "orange juice", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "cumin", "quantity": 1, "unit": "tablespoon"},
            {"ingredient_name": "oregano", "quantity": 1, "unit": "tablespoon"},
            {"ingredient_name": "corn tortillas", "quantity": 12, "unit": "pieces"},
            {"ingredient_name": "cilantro", "quantity": 0.5, "unit": "cups"}
        ]
    },
    {
        "title": "Char Siu Pork",
        "description": "Chinese BBQ pork with honey glaze",
        "category": "family-dinner",
        "cuisine": "Chinese",
        "difficulty": "Medium",
        "prep_time": 240,
        "cook_time": 30,
        "servings": 6,
        "diet_tags": ["dairy-free"],
        "instructions": [
            "Marinate pork in char siu sauce",
            "Let sit for at least 4 hours",
            "Roast at high heat",
            "Baste with honey glaze",
            "Slice and serve"
        ],
        "ingredients": [
            {"ingredient_name": "pork shoulder", "quantity": 2, "unit": "lbs"},
            {"ingredient_name": "hoisin sauce", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "soy sauce", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "honey", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "five spice powder", "quantity": 1, "unit": "teaspoon"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"}
        ]
    },
    # ========== LAMB RECIPES ==========
    {
        "title": "Lamb Chops",
        "description": "Pan-seared lamb with herb butter",
        "category": "family-dinner",
        "cuisine": "French",
        "difficulty": "Medium",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["gluten-free", "keto"],
        "instructions": [
            "Season lamb chops generously",
            "Sear in hot pan",
            "Add butter, garlic, and rosemary",
            "Baste with herb butter",
            "Rest before serving"
        ],
        "ingredients": [
            {"ingredient_name": "lamb chops", "quantity": 8, "unit": "pieces"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "rosemary", "quantity": 4, "unit": "sprigs"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"},
            {"ingredient_name": "thyme", "quantity": 4, "unit": "sprigs"}
        ]
    },
    {
        "title": "Lamb Gyros",
        "description": "Greek-style lamb in pita with tzatziki",
        "category": "quick-meals",
        "cuisine": "Greek",
        "difficulty": "Medium",
        "prep_time": 30,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Season lamb with Greek spices",
            "Grill or pan-fry until done",
            "Slice thin",
            "Warm pita bread",
            "Assemble with tzatziki and vegetables"
        ],
        "ingredients": [
            {"ingredient_name": "lamb leg", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "pita bread", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "cucumber", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "yogurt", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "red onion", "quantity": 0.5, "unit": "medium"},
            {"ingredient_name": "tomato", "quantity": 1, "unit": "medium"}
        ]
    },
    {
        "title": "Lamb Rogan Josh",
        "description": "Aromatic Kashmiri lamb curry",
        "category": "family-dinner",
        "cuisine": "Indian",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 90,
        "servings": 6,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Brown lamb pieces",
            "Toast spices in oil",
            "Add yogurt and tomatoes",
            "Simmer until lamb is tender",
            "Finish with fresh herbs"
        ],
        "ingredients": [
            {"ingredient_name": "lamb", "quantity": 2, "unit": "lbs"},
            {"ingredient_name": "yogurt", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "tomatoes", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "garam masala", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "ginger", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "garlic", "quantity": 6, "unit": "cloves"}
        ]
    },
    # ========== INTERNATIONAL DISHES ==========
    {
        "title": "Chicken Tikka Masala",
        "description": "Creamy tomato curry with grilled chicken",
        "category": "chicken",
        "cuisine": "Indian",
        "difficulty": "Medium",
        "prep_time": 30,
        "cook_time": 30,
        "servings": 4,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Marinate chicken in yogurt and spices",
            "Grill or broil chicken",
            "Make creamy tomato sauce",
            "Combine chicken with sauce",
            "Serve with rice and naan"
        ],
        "ingredients": [
            {"ingredient_name": "chicken breast", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "yogurt", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "crushed tomatoes", "quantity": 14, "unit": "oz"},
            {"ingredient_name": "heavy cream", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "garam masala", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "garlic", "quantity": 4, "unit": "cloves"}
        ]
    },
    {
        "title": "Beef Pho",
        "description": "Vietnamese noodle soup with beef",
        "category": "soup",
        "cuisine": "Vietnamese",
        "difficulty": "Hard",
        "prep_time": 30,
        "cook_time": 180,
        "servings": 6,
        "diet_tags": ["dairy-free"],
        "instructions": [
            "Char onion and ginger",
            "Simmer beef bones with spices",
            "Strain broth",
            "Cook rice noodles",
            "Assemble with rare beef and herbs"
        ],
        "ingredients": [
            {"ingredient_name": "beef bones", "quantity": 3, "unit": "lbs"},
            {"ingredient_name": "rice noodles", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "sirloin steak", "quantity": 0.5, "unit": "lb"},
            {"ingredient_name": "star anise", "quantity": 3, "unit": "pieces"},
            {"ingredient_name": "cinnamon stick", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "bean sprouts", "quantity": 2, "unit": "cups"}
        ]
    },
    {
        "title": "Bibimbap",
        "description": "Korean rice bowl with vegetables and egg",
        "category": "quick-meals",
        "cuisine": "Korean",
        "difficulty": "Medium",
        "prep_time": 30,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Cook rice",
            "Prepare assorted vegetables",
            "Cook beef with soy and sesame",
            "Fry eggs sunny side up",
            "Assemble bowls with gochujang"
        ],
        "ingredients": [
            {"ingredient_name": "rice", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "ground beef", "quantity": 0.5, "unit": "lb"},
            {"ingredient_name": "eggs", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "spinach", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "carrots", "quantity": 2, "unit": "medium"},
            {"ingredient_name": "gochujang", "quantity": 0.25, "unit": "cups"}
        ]
    },
    {
        "title": "Chicken Satay",
        "description": "Grilled chicken skewers with peanut sauce",
        "category": "appetizer",
        "cuisine": "Thai",
        "difficulty": "Easy",
        "prep_time": 30,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Marinate chicken in coconut milk and spices",
            "Thread onto skewers",
            "Grill until charred",
            "Make peanut dipping sauce",
            "Serve with cucumber salad"
        ],
        "ingredients": [
            {"ingredient_name": "chicken breast", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "coconut milk", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "peanut butter", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "soy sauce", "quantity": 3, "unit": "tablespoons"},
            {"ingredient_name": "curry powder", "quantity": 1, "unit": "tablespoon"},
            {"ingredient_name": "lime", "quantity": 2, "unit": "pieces"}
        ]
    },
    {
        "title": "Fish Tacos",
        "description": "Baja-style fish tacos with slaw",
        "category": "seafood",
        "cuisine": "Mexican",
        "difficulty": "Easy",
        "prep_time": 20,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Season fish with cumin and chili",
            "Grill or pan-fry fish",
            "Make creamy slaw",
            "Warm corn tortillas",
            "Assemble with chipotle mayo"
        ],
        "ingredients": [
            {"ingredient_name": "white fish fillets", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "corn tortillas", "quantity": 8, "unit": "pieces"},
            {"ingredient_name": "cabbage", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "mayonnaise", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "lime", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "cilantro", "quantity": 0.5, "unit": "cups"}
        ]
    },
    # ========== FINAL 7 RECIPES TO REACH 180 ==========
    {
        "title": "Shakshuka with Feta",
        "description": "Middle Eastern eggs in spiced tomato sauce",
        "category": "breakfast",
        "cuisine": "Middle Eastern",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 25,
        "servings": 4,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Sauté onions and peppers",
            "Add tomatoes and spices",
            "Create wells and crack eggs",
            "Top with feta cheese",
            "Serve with crusty bread"
        ],
        "ingredients": [
            {"ingredient_name": "eggs", "quantity": 6, "unit": "pieces"},
            {"ingredient_name": "crushed tomatoes", "quantity": 28, "unit": "oz"},
            {"ingredient_name": "feta cheese", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "bell pepper", "quantity": 1, "unit": "medium"},
            {"ingredient_name": "cumin", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Shrimp Scampi",
        "description": "Garlic butter shrimp with white wine and pasta",
        "category": "seafood",
        "cuisine": "Italian",
        "difficulty": "Easy",
        "prep_time": 10,
        "cook_time": 15,
        "servings": 4,
        "diet_tags": [],
        "instructions": [
            "Cook pasta al dente",
            "Sauté garlic in butter",
            "Add shrimp and white wine",
            "Toss with pasta and parsley",
            "Finish with lemon juice"
        ],
        "ingredients": [
            {"ingredient_name": "shrimp", "quantity": 1, "unit": "lb"},
            {"ingredient_name": "linguine", "quantity": 12, "unit": "oz"},
            {"ingredient_name": "butter", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "garlic", "quantity": 6, "unit": "cloves"},
            {"ingredient_name": "white wine", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "lemon", "quantity": 1, "unit": "piece"}
        ]
    },
    {
        "title": "Beef Stew",
        "description": "Hearty slow-cooked beef with root vegetables",
        "category": "beef",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 20,
        "cook_time": 180,
        "servings": 6,
        "diet_tags": ["gluten-free", "dairy-free"],
        "instructions": [
            "Brown beef chunks",
            "Add onions and garlic",
            "Add potatoes and carrots",
            "Pour in broth and wine",
            "Simmer for 3 hours"
        ],
        "ingredients": [
            {"ingredient_name": "beef chuck", "quantity": 2, "unit": "lbs"},
            {"ingredient_name": "potatoes", "quantity": 4, "unit": "medium"},
            {"ingredient_name": "carrots", "quantity": 4, "unit": "medium"},
            {"ingredient_name": "beef broth", "quantity": 4, "unit": "cups"},
            {"ingredient_name": "red wine", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "onion", "quantity": 1, "unit": "large"}
        ]
    },
    {
        "title": "Waffles",
        "description": "Crispy Belgian-style waffles",
        "category": "breakfast",
        "cuisine": "American",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 20,
        "servings": 4,
        "diet_tags": ["vegetarian"],
        "instructions": [
            "Mix dry ingredients",
            "Whisk wet ingredients separately",
            "Combine and let rest",
            "Cook in preheated waffle iron",
            "Serve with maple syrup and berries"
        ],
        "ingredients": [
            {"ingredient_name": "flour", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 2, "unit": "pieces"},
            {"ingredient_name": "milk", "quantity": 1.75, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "sugar", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "baking powder", "quantity": 1, "unit": "tablespoon"}
        ]
    },
    {
        "title": "Pad See Ew",
        "description": "Thai stir-fried rice noodles with Chinese broccoli",
        "category": "quick-meals",
        "cuisine": "Thai",
        "difficulty": "Easy",
        "prep_time": 15,
        "cook_time": 10,
        "servings": 2,
        "diet_tags": ["dairy-free"],
        "instructions": [
            "Soak rice noodles",
            "Stir-fry chicken until cooked",
            "Add garlic and Chinese broccoli",
            "Toss in noodles with sauces",
            "Add egg and scramble"
        ],
        "ingredients": [
            {"ingredient_name": "wide rice noodles", "quantity": 8, "unit": "oz"},
            {"ingredient_name": "chicken breast", "quantity": 0.5, "unit": "lb"},
            {"ingredient_name": "chinese broccoli", "quantity": 2, "unit": "cups"},
            {"ingredient_name": "soy sauce", "quantity": 2, "unit": "tablespoons"},
            {"ingredient_name": "egg", "quantity": 1, "unit": "piece"},
            {"ingredient_name": "garlic", "quantity": 3, "unit": "cloves"}
        ]
    },
    {
        "title": "Chocolate Mousse",
        "description": "Airy French chocolate dessert",
        "category": "dessert",
        "cuisine": "French",
        "difficulty": "Medium",
        "prep_time": 30,
        "cook_time": 0,
        "servings": 6,
        "diet_tags": ["vegetarian", "gluten-free"],
        "instructions": [
            "Melt chocolate and let cool",
            "Whip cream to soft peaks",
            "Whip egg whites to stiff peaks",
            "Fold chocolate into egg yolks",
            "Fold in cream and whites, chill"
        ],
        "ingredients": [
            {"ingredient_name": "dark chocolate", "quantity": 8, "unit": "oz"},
            {"ingredient_name": "heavy cream", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "eggs", "quantity": 4, "unit": "pieces"},
            {"ingredient_name": "sugar", "quantity": 0.25, "unit": "cups"},
            {"ingredient_name": "vanilla extract", "quantity": 1, "unit": "teaspoon"}
        ]
    },
    {
        "title": "Butter Chicken",
        "description": "Creamy Indian tomato curry with tender chicken",
        "category": "chicken",
        "cuisine": "Indian",
        "difficulty": "Medium",
        "prep_time": 20,
        "cook_time": 30,
        "servings": 4,
        "diet_tags": ["gluten-free"],
        "instructions": [
            "Marinate chicken in yogurt and spices",
            "Grill or pan-fry chicken",
            "Make tomato butter sauce",
            "Add cream and spices",
            "Combine chicken with sauce"
        ],
        "ingredients": [
            {"ingredient_name": "chicken thighs", "quantity": 1.5, "unit": "lbs"},
            {"ingredient_name": "yogurt", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "tomato puree", "quantity": 1, "unit": "cups"},
            {"ingredient_name": "heavy cream", "quantity": 0.5, "unit": "cups"},
            {"ingredient_name": "butter", "quantity": 4, "unit": "tablespoons"},
            {"ingredient_name": "garam masala", "quantity": 2, "unit": "teaspoons"}
        ]
    }
]

async def seed_recipes():
    """Seed the recipe database"""
    print("Starting recipe seeding...")
    
    # Clear existing recipes
    await db.recipes.delete_many({})
    await db.ingredient_substitutions.delete_many({})
    
    # Insert substitutions
    await db.ingredient_substitutions.insert_many(SUBSTITUTIONS)
    print(f"Inserted {len(SUBSTITUTIONS)} ingredient substitutions")
    
    # Taxonomy mappings based on category/cuisine
    category_to_item_type = {
        "chicken": "main course",
        "pasta": "main course",
        "vegetarian": "main course",
        "soup": "main course",
        "quick-meals": "main course",
        "family-dinner": "main course",
        "beef": "main course",
        "seafood": "main course",
        "breakfast": "breakfast",
        "dessert": "dessert",
        "budget": "main course",
        "salad": "side dish",
        "sides": "side dish",
        "appetizer": "appetizer",
        "snack": "snack"
    }
    
    category_to_meal_type = {
        "chicken": "dinner",
        "pasta": "dinner",
        "vegetarian": "dinner",
        "soup": "lunch",
        "quick-meals": "lunch",
        "family-dinner": "dinner",
        "beef": "dinner",
        "seafood": "dinner",
        "breakfast": "breakfast",
        "dessert": "dessert",
        "budget": "dinner",
        "salad": "lunch",
        "sides": "dinner",
        "appetizer": "dinner",
        "snack": "snack"
    }
    
    cuisine_to_origin = {
        "American": "North American",
        "Italian": "European",
        "Italian-American": "North American",
        "Chinese": "Asian",
        "Thai": "Asian",
        "Indian": "Asian",
        "Mexican": "Latin American",
        "Japanese": "Asian",
        "Greek": "European",
        "French": "European",
        "Mediterranean": "Mediterranean",
        "Middle Eastern": "Middle Eastern",
        "Korean": "Asian",
        "Vietnamese": "Asian",
        "Spanish": "European",
        "British": "European",
        "Asian": "Asian",
        "Asian-American": "Asian",
        "German": "European",
        "Various": "Global"
    }
    
    # Process and insert recipes
    for i, recipe in enumerate(RECIPES):
        category = recipe.get("category", "other")
        cuisine = recipe.get("cuisine", "Various")
        
        recipe_doc = {
            "recipe_id": f"recipe_{uuid.uuid4().hex[:12]}",
            "title": recipe["title"],
            "description": recipe["description"],
            "image_url": RECIPE_IMAGES[i % len(RECIPE_IMAGES)],
            "prep_time": recipe["prep_time"],
            "cook_time": recipe["cook_time"],
            "servings": recipe["servings"],
            "difficulty": recipe["difficulty"],
            "category": category,
            "cuisine": cuisine,
            # New taxonomy fields
            "origin": cuisine_to_origin.get(cuisine, "Global"),
            "meal_type": category_to_meal_type.get(category, "dinner"),
            "item_type": category_to_item_type.get(category, "main course"),
            "diet_tags": recipe.get("diet_tags", []),
            "instructions": recipe["instructions"],
            "ingredients": recipe["ingredients"],
            "created_at": "2025-01-01T00:00:00Z"
        }
        await db.recipes.insert_one(recipe_doc)
    
    print(f"Inserted {len(RECIPES)} recipes")
    
    # Create indexes
    await db.recipes.create_index("recipe_id", unique=True)
    await db.recipes.create_index("category")
    await db.recipes.create_index("cuisine")
    await db.recipes.create_index("origin")
    await db.recipes.create_index("meal_type")
    await db.recipes.create_index("item_type")
    await db.recipes.create_index([("title", "text"), ("description", "text")])
    
    print("Database seeding complete!")

if __name__ == "__main__":
    asyncio.run(seed_recipes())
