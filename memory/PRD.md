# SmartMeal - Product Requirements Document

## Overview
SmartMeal is a full-stack meal planning + grocery SaaS application built with React (frontend), FastAPI (backend), and MongoDB (database). It serves as a companion to a "SmartShop" grocery platform, enabling users to discover recipes, plan weekly meals, generate aggregated grocery lists, and push those lists to SmartShop.

**Live URL:** https://smart-grocery-hub-4.preview.emergentagent.com

## Tech Stack
- **Frontend:** React 18 + TailwindCSS + Shadcn/UI
- **Backend:** FastAPI + Python
- **Database:** MongoDB
- **Authentication:** Emergent-managed Google OAuth
- **PWA:** Installable on iOS/Android with manifest.json

---

## Core Features (Implemented)

### 1. Authentication
- Emergent-managed Google OAuth integration
- Session-based authentication with cookies
- JWT token management

### 2. Household System
- Users can create/join households
- Collaborative meal planning within households
- Shared pantry and grocery lists

### 3. Recipe Engine (180 recipes)
- Comprehensive recipe database with detailed taxonomy:
  - **Category:** chicken, pasta, vegetarian, beef, seafood, breakfast, dessert, etc.
  - **Cuisine:** American, Italian, Thai, Indian, Mexican, Japanese, French, etc.
  - **Origin:** North American, European, Asian, Latin American, Mediterranean, Middle Eastern, Global
  - **Meal Type:** breakfast, lunch, dinner, dessert
  - **Item Type:** main course, side dish, appetizer, breakfast, dessert
- Full-text search with filters
- Diet tags (vegetarian, vegan, gluten-free, keto, dairy-free)
- Difficulty levels and time estimates

### 4. Ingredient Intelligence
- **Normalization:** 150+ ingredient aliases (e.g., "garlic cloves" → "garlic")
- **Store Sections:** 7 categories (produce, meat, dairy, pantry, frozen, bakery, beverages)
- Smart grocery list generation with normalized ingredients
- Ingredient substitution suggestions

### 5. Meal Planner
- Weekly calendar view
- Drag-and-drop recipe assignment
- Quick actions (add, remove, view recipe)

### 6. Grocery List Generation
- Aggregates ingredients from meal plans
- Normalizes ingredient names
- Groups by store section
- Excludes pantry items automatically

### 7. Pantry System
- Track items you already own
- Auto-exclude from grocery lists
- Quick add/remove interface

### 8. SmartShop Integration (MOCKED)
- Push grocery lists to SmartShop API
- Currently returns simulated success response

### 9. PWA Features
- Installable on iOS and Android
- Custom app icon (8 sizes: 72x72 to 512x512)
- Theme color: #4A6C47 (sage green)
- Safe area insets for notch devices
- manifest.json with full configuration

### 10. Mobile-First Navigation
- Bottom tab bar with 5 items: Home, Recipes, Plan, Grocery, Account
- Thumb-friendly design with large touch targets
- Hamburger menu for secondary items (Pantry, Collections)
- Safe area handling for iOS notch/home indicator

---

## API Endpoints

### Auth
- `POST /api/auth/google` - Google OAuth login
- `POST /api/auth/session` - Create/validate session
- `GET /api/me` - Get current user profile
- `POST /api/auth/logout` - Logout

### Recipes
- `GET /api/recipes` - List recipes with filters (search, category, cuisine, origin, meal_type, item_type, difficulty, max_time)
- `GET /api/recipes/{recipe_id}` - Get single recipe
- `GET /api/recipes/categories/list` - Get all filter options (categories, cuisines, origins, meal_types, item_types)

### Ingredient Intelligence
- `GET /api/ingredients/normalize/{ingredient}` - Normalize ingredient name
- `GET /api/ingredients/sections` - Get store sections
- `GET /api/ingredients/aliases` - Get alias mappings
- `GET /api/substitutions/{ingredient}` - Get ingredient substitutes

### Meal Plans
- `GET /api/meal-plans` - Get meal plans for household
- `POST /api/meal-plans` - Add meal to plan
- `DELETE /api/meal-plans/{plan_id}` - Remove meal from plan

### Grocery
- `GET /api/grocery-list` - Generate grocery list from meal plans
- `POST /api/smartshop/import` - Push to SmartShop (MOCKED)

### Households
- `GET /api/households` - Get user's households
- `POST /api/households` - Create household
- `POST /api/households/join` - Join household

### Pantry
- `GET /api/pantry` - Get pantry items
- `POST /api/pantry` - Add pantry item
- `DELETE /api/pantry/{item_id}` - Remove pantry item

---

## File Structure
```
/app/
├── backend/
│   ├── server.py           # Main FastAPI app (API endpoints, models, logic)
│   ├── seed_data.py        # Database seeding script (180 recipes)
│   └── requirements.txt
├── frontend/
│   ├── public/
│   │   ├── manifest.json   # PWA manifest
│   │   ├── index.html      # PWA meta tags, Apple touch icons
│   │   └── icons/          # PWA icons (8 sizes)
│   ├── src/
│   │   ├── components/
│   │   │   ├── Layout.jsx  # Mobile-first navigation
│   │   │   └── ui/         # Shadcn components
│   │   ├── context/
│   │   │   └── AuthContext.jsx
│   │   ├── pages/
│   │   │   ├── Landing.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   ├── RecipeExplorer.jsx  # Recipe library with filters
│   │   │   ├── RecipeDetail.jsx
│   │   │   ├── MealPlanner.jsx
│   │   │   ├── GroceryList.jsx
│   │   │   ├── Pantry.jsx
│   │   │   ├── Collections.jsx
│   │   │   └── Account.jsx
│   │   ├── App.js
│   │   └── App.css         # PWA safe areas, glass morphism
│   └── package.json
└── memory/
    └── PRD.md              # This file
```

---

## Completed Tasks (Date: March 2026)

### Initial MVP
- [x] FastAPI backend with all core endpoints
- [x] MongoDB database setup with indexes
- [x] React frontend with routing
- [x] Google OAuth authentication
- [x] Recipe seeding (90 recipes initially)
- [x] Meal planning functionality
- [x] Grocery list generation
- [x] Pantry management
- [x] SmartShop mock integration

### P0 Enhancements (March 16, 2026)
- [x] Expanded to 180 recipes
- [x] New taxonomy fields (origin, meal_type, item_type)
- [x] Ingredient normalization (150+ aliases)
- [x] Store section mapping (7 categories)
- [x] Enhanced grocery list with section grouping
- [x] PWA manifest and icons
- [x] Mobile-first bottom navigation
- [x] Quick filter chips (meal types)
- [x] Origin badges on recipe cards

---

## P1 Backlog (Future Tasks)

### Offline Support
- Service worker for caching
- IndexedDB for offline data storage
- Sync when back online

### Viral Sharing
- Public shareable meal plan links
- Social media meta tags
- QR code generation

### Advanced UI Gestures
- Swipe to complete/delete on grocery list
- Swipe to change week on meal planner
- Pull to refresh

### Receipt Price Engine (Optional)
- Upload grocery receipts
- OCR parsing for prices
- Price tracking over time
- Budget recommendations

### Collections System
- Save favorite recipes
- Create custom collections
- Share collections

---

## Design System

### Colors
- Primary: #4A6C47 (Sage Green)
- Background: #F9F8F6 (Warm White)
- Text: #1A1A1A (Near Black)
- Accent: #E07A3D (Burnt Orange)
- Neutral: #8A8A8A (Warm Gray)

### Typography
- Headings: Playfair Display (serif)
- Body: Inter (sans-serif)

### Components
- Using Shadcn/UI component library
- Glass morphism effects
- Rounded corners (rounded-xl, rounded-full)
- Consistent spacing and shadows

---

## Testing
- Backend: pytest with 100% pass rate
- Frontend: Playwright automation
- Test session: `test_session_demo123`
- Test reports: `/app/test_reports/`

---

## Notes
- SmartShop integration is MOCKED - returns simulated response
- Adapted from user's Next.js/Supabase request to React/FastAPI/MongoDB stack
- All URLs, ports, and credentials from environment variables
