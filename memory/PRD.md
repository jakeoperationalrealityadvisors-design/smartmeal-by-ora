# SmartMeal - Product Requirements Document

## Overview
SmartMeal is a meal planning + recipe + grocery automation SaaS platform that integrates with SmartShop for price optimization.

## Architecture
- **Frontend**: React 19 + TailwindCSS + Shadcn UI components
- **Backend**: FastAPI (Python) with async MongoDB (Motor)
- **Database**: MongoDB
- **Auth**: Emergent Google OAuth

## User Personas
1. **Busy Families** - Need weekly meal planning to save time
2. **Budget-Conscious Shoppers** - Want to optimize grocery spending
3. **Health-Focused Individuals** - Need dietary filtering and tracking
4. **Meal Preppers** - Batch cooking with ingredient aggregation

## Core Requirements
- Recipe Library with search/filter
- Weekly Meal Planner (calendar-based)
- Ingredient Aggregation Engine
- Grocery List Generation
- SmartShop Integration (push lists)
- Pantry Tracking (exclude owned items)
- Recipe Collections
- Household Management
- Viral Meal Plan Sharing

## What's Been Implemented (March 2026)

### Backend (server.py)
- [x] User authentication (Emergent Google OAuth)
- [x] User sessions with httpOnly cookies
- [x] Household creation and management
- [x] Recipe CRUD with search, filters
- [x] Ingredient substitutions database (15 items)
- [x] Meal Plan CRUD (add/remove by date)
- [x] Grocery list generation with aggregation
- [x] Pantry item tracking
- [x] Collections CRUD
- [x] SmartShop mock integration endpoint
- [x] Shared meal plan (public URLs)
- [x] Recipe import (rule-based parsing)

### Frontend Pages
- [x] Landing Page (marketing)
- [x] Dashboard (stats, quick actions)
- [x] Recipe Explorer (search, filter, grid)
- [x] Recipe Detail (ingredients, instructions, substitutions)
- [x] Meal Planner (weekly calendar)
- [x] Grocery List (grouped by section)
- [x] Pantry (track owned items)
- [x] Collections (organize recipes)
- [x] Account Settings
- [x] Shared Meal Plan (public view)

### Database Seeded
- 90 recipes across 10 categories
- 15 ingredient substitutions

## Feature Backlog

### P0 (Critical)
- [ ] Real SmartShop API integration (when available)

### P1 (High Priority)
- [ ] Drag-and-drop meal planning
- [ ] Recipe import from URL
- [ ] Nutrition information per recipe
- [ ] Budget meal planning mode

### P2 (Medium Priority)
- [ ] AI-powered meal suggestions
- [ ] Store discount matching
- [ ] Recipe scaling (adjust servings)
- [ ] Shopping list export (PDF, print)

### P3 (Nice to Have)
- [ ] Receipt scanner integration
- [ ] Weekly email digests
- [ ] Family member accounts
- [ ] Mobile app (React Native)

## API Endpoints

### Auth
- POST /api/auth/session - Exchange session_id for token
- GET /api/auth/me - Get current user
- POST /api/auth/logout - Logout

### Recipes
- GET /api/recipes - List with filters
- GET /api/recipes/{id} - Get detail with substitutions
- GET /api/recipes/categories/list - Get filter options
- POST /api/recipes/import - Import from text

### Meal Plans
- GET /api/meal-plans - Get by week
- POST /api/meal-plans - Add recipe to date
- DELETE /api/meal-plans/{id} - Remove
- POST /api/meal-plans/share - Create share link

### Grocery
- GET /api/grocery-lists - Get current list
- POST /api/grocery-lists/generate - Generate from meal plans
- PATCH /api/grocery-lists/items/{id} - Toggle checked

### Pantry
- GET /api/pantry - List items
- POST /api/pantry - Add item
- DELETE /api/pantry/{id} - Remove item

### Collections
- GET /api/collections - List
- POST /api/collections - Create
- GET /api/collections/{id} - Get with recipes
- POST /api/collections/{id}/recipes/{recipe_id} - Add recipe

### SmartShop
- POST /api/smartshop/import - Push grocery list (MOCK)

## Tech Stack
- React 19 with React Router 7
- TailwindCSS 3.4
- Shadcn UI Components
- FastAPI 0.110
- MongoDB with Motor (async)
- Pydantic 2.6 for validation

## Design System
- Primary: Fresh Sage (#4A6C47)
- Secondary: Warm Paper (#F9F8F6)
- Accent: Harvest Orange (#E67E22)
- Fonts: Playfair Display (headings), Inter (body)

## Next Tasks
1. Expand recipe database to 200+ recipes
2. Implement drag-and-drop in meal planner
3. Add recipe URL import feature
4. Connect real SmartShop API when available
5. Add Stripe for premium subscriptions
