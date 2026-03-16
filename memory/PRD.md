# SmartMeal - Product Requirements Document

## Overview
SmartMeal is a full-stack meal planning + grocery SaaS application built with React (frontend), FastAPI (backend), and MongoDB (database). It serves as a companion to a "SmartShop" grocery platform.

**Live URL:** https://smart-grocery-hub-4.preview.emergentagent.com

## Tech Stack
- **Frontend:** React 18 + TailwindCSS + Shadcn/UI
- **Backend:** FastAPI + Python
- **Database:** MongoDB
- **Authentication:** Emergent-managed Google OAuth
- **PWA:** Installable on iOS/Android with offline support

---

## Implemented Features

### 1. Authentication
- Emergent-managed Google OAuth
- Session-based authentication with cookies

### 2. Recipe Engine (180 recipes)
- Full taxonomy: Category, Cuisine, Origin, Meal Type, Item Type
- Diet tags, difficulty levels, time estimates
- Full-text search with advanced filters

### 3. Cook Mode (Kitchen Mode) ✨ NEW
- **Full-screen dark interface** for kitchen use
- **Large readable text** (24-28px) for easy viewing
- **Step-by-step navigation** with Previous/Next
- **Progress indicator** (step count, progress bar, dots)
- **Timer system** with automatic extraction from instructions
  - Supports minutes, seconds, hours
  - Start/Pause/Reset controls
- **Voice readout** using browser Speech Synthesis API
- **Ingredient quick view** panel
- **Wake lock** to prevent screen sleep

### 4. Ingredient Intelligence
- 150+ ingredient aliases for normalization
- 7 store sections (produce, meat, dairy, etc.)
- AI Sous Chef - Rule-based substitution suggestions

### 5. Meal Planner
- Weekly calendar view
- Drag-and-drop recipe assignment

### 6. Grocery List
- Aggregated from meal plans
- Grouped by store section
- **Swipe gestures** (mobile):
  - Swipe right → Complete item
  - Swipe left → Delete item
- Normalized ingredient names
- Excludes pantry items

### 7. Enhanced Dashboard ✨ NEW
- **"What's For Dinner Tonight?"** hero section
- **Ball Buttons (FABs)** - 56px circular action buttons:
  - Start Cooking (orange gradient)
  - Grocery List
- **Quick Stats Grid**: Recipes (180), Meals This Week, Pantry Items, Grocery Items
- Discover Recipes section

### 8. Ball Button (FAB) Components
- Floating Action Button component
- Expandable FAB menu with multiple actions
- BallButton for inline use
- Variants: primary, secondary, smartshop, cooking, outline

### 9. PWA Features
- Installable on iOS and Android
- Custom app icons (8 sizes: 72x72 to 512x512)
- Theme color: #4A6C47
- Safe area insets for notch devices

### 10. Offline Support ✨ NEW
- Service Worker with caching strategies:
  - Static assets: Cache-first
  - API calls: Stale-while-revalidate
- Cacheable routes: recipes, categories
- Offline fallback for navigation

### 11. SmartShop Integration (MOCKED)
- Push grocery lists to SmartShop API
- Currently returns simulated success response

---

## API Endpoints

### Auth
- `POST /api/auth/google` - Google OAuth login
- `POST /api/auth/session` - Create/validate session
- `GET /api/me` - Get current user profile

### Recipes
- `GET /api/recipes` - List with filters
- `GET /api/recipes/{id}` - Single recipe
- `GET /api/recipes/{id}/cook-mode` - Cook mode data with steps and timers
- `GET /api/recipes/categories/list` - Filter options

### Dashboard
- `GET /api/dashboard/summary` - Today's meals, stats, quick data

### Ingredient Intelligence
- `GET /api/ingredients/normalize/{ingredient}`
- `GET /api/ingredients/sections`
- `GET /api/substitutions/{ingredient}`

### Meal Plans, Grocery, Pantry, Households
- Full CRUD operations

---

## File Structure
```
/app/
├── backend/
│   ├── server.py           # Main FastAPI app
│   ├── seed_data.py        # 180 recipes
│   └── requirements.txt
├── frontend/
│   ├── public/
│   │   ├── manifest.json   # PWA manifest
│   │   ├── sw.js           # Service worker
│   │   └── icons/          # 8 PWA icon sizes
│   ├── src/
│   │   ├── components/
│   │   │   ├── Layout.jsx  # Mobile-first nav
│   │   │   ├── FAB.jsx     # Ball buttons
│   │   │   └── ui/         # Shadcn
│   │   ├── pages/
│   │   │   ├── CookMode.jsx     # NEW
│   │   │   ├── Dashboard.jsx    # Enhanced
│   │   │   ├── GroceryList.jsx  # Swipeable
│   │   │   └── ...
│   │   └── index.js        # SW registration
```

---

## Completed (March 2026)

### P0 Phase 1 - MVP
- [x] FastAPI backend with core endpoints
- [x] React frontend with routing
- [x] Google OAuth authentication
- [x] Recipe seeding (90 recipes)
- [x] Meal planning, grocery, pantry

### P0 Phase 2 - Enhancements
- [x] 180 recipes with taxonomy
- [x] Ingredient normalization
- [x] Mobile-first bottom navigation
- [x] PWA manifest and icons

### P0 Phase 3 - ULTRA MEGA BUILD
- [x] **Cook Mode** - Full kitchen interface
- [x] **Ball Buttons** - FAB components
- [x] **Enhanced Dashboard** - Quick actions
- [x] **Swipe Gestures** - Grocery list
- [x] **Offline Support** - Service worker

---

## P1 Backlog

### Viral Sharing
- Public shareable meal plan links
- Social media meta tags

### Receipt Price Engine
- Upload grocery receipts
- OCR parsing
- Price tracking

### Collections
- Save favorites
- Custom recipe collections

### Real SmartShop Integration
- Replace mock endpoint with real API

---

## Design System

### Colors
- Primary: #4A6C47 (Sage Green)
- Background: #F9F8F6
- Accent: #E67E22 (Orange)
- Cook Mode: #1A1A1A (Dark)

### Typography
- Headings: Playfair Display
- Body: Inter
- Cook Mode: 24-28px instructions

---

## Testing
- Backend: pytest - 100% pass rate
- Frontend: Playwright automation
- Test reports: `/app/test_reports/`
- Latest: `iteration_3.json` - All ULTRA MEGA BUILD features verified

---

## Notes
- SmartShop integration is **MOCKED**
- Adapted from Next.js/Supabase to React/FastAPI/MongoDB stack
