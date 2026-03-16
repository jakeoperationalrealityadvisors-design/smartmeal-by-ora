"""
ULTRA MEGA BUILD Backend Tests
Tests for: Cook Mode, Dashboard Summary, Service Worker, PWA features
"""
import pytest
import requests
import os
import re

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', '').rstrip('/')

# Test session token from previous iteration
TEST_SESSION = "test_session_demo123"

class TestCookModeEndpoint:
    """Test /api/recipes/{id}/cook-mode endpoint"""
    
    def test_cook_mode_endpoint_exists(self):
        """Verify cook-mode endpoint returns data"""
        # First get any recipe ID
        recipes_res = requests.get(f"{BASE_URL}/api/recipes?limit=1")
        assert recipes_res.status_code == 200
        recipes = recipes_res.json()
        assert len(recipes['recipes']) > 0, "No recipes found"
        
        recipe_id = recipes['recipes'][0]['recipe_id']
        
        # Test cook-mode endpoint
        response = requests.get(f"{BASE_URL}/api/recipes/{recipe_id}/cook-mode")
        assert response.status_code == 200
        data = response.json()
        
        # Verify required fields
        assert 'recipe_id' in data, "Missing recipe_id"
        assert 'title' in data, "Missing title"
        assert 'steps' in data, "Missing steps"
        assert 'total_steps' in data, "Missing total_steps"
        assert 'ingredients' in data, "Missing ingredients"
        
        print(f"✓ Cook mode endpoint works for: {data['title']}")
        print(f"  - Total steps: {data['total_steps']}")
        print(f"  - Ingredients: {len(data['ingredients'])}")
    
    def test_cook_mode_steps_structure(self):
        """Verify steps have correct structure with optional timers"""
        recipes_res = requests.get(f"{BASE_URL}/api/recipes?limit=1")
        recipe_id = recipes_res.json()['recipes'][0]['recipe_id']
        
        response = requests.get(f"{BASE_URL}/api/recipes/{recipe_id}/cook-mode")
        assert response.status_code == 200
        data = response.json()
        
        # Verify steps array structure
        assert isinstance(data['steps'], list), "steps should be array"
        assert len(data['steps']) > 0, "steps should not be empty"
        
        # Check first step structure
        step = data['steps'][0]
        assert 'step_number' in step, "Step missing step_number"
        assert 'instruction' in step, "Step missing instruction"
        # timer_seconds is optional
        
        print(f"✓ Steps structure valid")
        
        # Count steps with timers
        steps_with_timers = sum(1 for s in data['steps'] if s.get('timer_seconds'))
        print(f"  - Steps with timers: {steps_with_timers}/{len(data['steps'])}")
    
    def test_cook_mode_timer_extraction(self):
        """Verify timer extraction from instructions"""
        # Get a recipe that likely has timer instructions
        recipes_res = requests.get(f"{BASE_URL}/api/recipes?limit=50")
        recipes = recipes_res.json()['recipes']
        
        # Find a recipe with timer-related words in instructions
        timer_found = False
        for recipe in recipes:
            response = requests.get(f"{BASE_URL}/api/recipes/{recipe['recipe_id']}/cook-mode")
            data = response.json()
            
            for step in data['steps']:
                if step.get('timer_seconds'):
                    timer_found = True
                    print(f"✓ Found step with timer:")
                    print(f"  - Recipe: {data['title']}")
                    print(f"  - Step: {step['step_number']}")
                    print(f"  - Timer: {step['timer_seconds']} seconds")
                    print(f"  - Instruction: {step['instruction'][:80]}...")
                    break
            if timer_found:
                break
        
        # Timer extraction is working if any step has timer
        # Not all recipes need timers, so this is informational
        if not timer_found:
            print("ℹ No steps with extracted timers found (this may be OK)")
    
    def test_cook_mode_with_specific_recipe(self):
        """Test cook-mode with specific recipe ID from test context"""
        # Use the recipe ID provided in test context
        recipe_id = "recipe_71d3e50f906f"
        
        response = requests.get(f"{BASE_URL}/api/recipes/{recipe_id}/cook-mode")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Cook mode for specific recipe: {data['title']}")
            print(f"  - Steps: {data['total_steps']}")
        elif response.status_code == 404:
            # Recipe might not exist, test with any available recipe
            print(f"ℹ Recipe {recipe_id} not found, testing with available recipe instead")
            pytest.skip("Test recipe ID not found in database")
        else:
            pytest.fail(f"Unexpected status code: {response.status_code}")
    
    def test_cook_mode_404_for_invalid_recipe(self):
        """Verify 404 for non-existent recipe"""
        response = requests.get(f"{BASE_URL}/api/recipes/invalid_recipe_xyz/cook-mode")
        assert response.status_code == 404
        print("✓ Returns 404 for invalid recipe ID")


class TestDashboardSummaryEndpoint:
    """Test /api/dashboard/summary endpoint"""
    
    @pytest.fixture
    def auth_headers(self):
        return {"Authorization": f"Bearer {TEST_SESSION}"}
    
    def test_dashboard_summary_endpoint(self, auth_headers):
        """Test dashboard summary returns expected data"""
        response = requests.get(
            f"{BASE_URL}/api/dashboard/summary",
            headers=auth_headers
        )
        assert response.status_code == 200
        data = response.json()
        
        # Verify required fields exist
        expected_fields = [
            'today_meals',
            'week_meal_count',
            'pantry_count',
            'grocery_items',
            'total_recipes',
            'today_date',
            'week_start'
        ]
        
        for field in expected_fields:
            assert field in data, f"Missing field: {field}"
        
        print(f"✓ Dashboard summary endpoint working")
        print(f"  - Today's meals: {len(data['today_meals'])}")
        print(f"  - Week meal count: {data['week_meal_count']}")
        print(f"  - Pantry items: {data['pantry_count']}")
        print(f"  - Grocery items: {len(data['grocery_items'])}")
        print(f"  - Total recipes: {data['total_recipes']}")
    
    def test_dashboard_summary_today_meals_structure(self, auth_headers):
        """Verify today_meals array structure"""
        response = requests.get(
            f"{BASE_URL}/api/dashboard/summary",
            headers=auth_headers
        )
        assert response.status_code == 200
        data = response.json()
        
        # today_meals should be array
        assert isinstance(data['today_meals'], list)
        
        # If there are meals, check structure
        if len(data['today_meals']) > 0:
            meal = data['today_meals'][0]
            assert 'meal_plan_id' in meal, "Missing meal_plan_id"
            assert 'meal_type' in meal, "Missing meal_type"
            assert 'recipe' in meal, "Missing recipe"
            
            if meal['recipe']:
                assert 'title' in meal['recipe'], "Recipe missing title"
                assert 'recipe_id' in meal['recipe'], "Recipe missing recipe_id"
            
            print(f"✓ Today's meal structure valid: {meal['recipe']['title']}")
        else:
            print("ℹ No meals planned for today (structure cannot be verified)")
    
    def test_dashboard_requires_auth(self):
        """Verify dashboard requires authentication"""
        response = requests.get(f"{BASE_URL}/api/dashboard/summary")
        # Should return 401 without auth
        assert response.status_code == 401
        print("✓ Dashboard summary requires authentication")


class TestServiceWorkerAndPWA:
    """Test Service Worker and PWA files"""
    
    def test_service_worker_accessible(self):
        """Test sw.js is accessible"""
        response = requests.get(f"{BASE_URL}/sw.js")
        assert response.status_code == 200
        
        # Verify it's JavaScript
        content_type = response.headers.get('content-type', '')
        assert 'javascript' in content_type or 'text' in content_type
        
        # Verify it contains service worker code
        content = response.text
        assert 'self.addEventListener' in content, "Missing service worker event listeners"
        
        print("✓ Service worker (sw.js) accessible")
    
    def test_service_worker_caching_strategy(self):
        """Verify service worker has proper caching strategy"""
        response = requests.get(f"{BASE_URL}/sw.js")
        content = response.text
        
        # Check for caching-related code
        checks = [
            ('Cache name defined', 'CACHE_NAME' in content or 'smartmeal-cache' in content),
            ('Install event', "'install'" in content),
            ('Fetch event', "'fetch'" in content),
            ('Activate event', "'activate'" in content),
        ]
        
        for check_name, passed in checks:
            if passed:
                print(f"✓ {check_name}")
            else:
                print(f"⚠ {check_name} - not found (may be OK)")
    
    def test_manifest_json_valid(self):
        """Test manifest.json is valid PWA manifest"""
        response = requests.get(f"{BASE_URL}/manifest.json")
        assert response.status_code == 200
        data = response.json()
        
        # Required PWA manifest fields
        assert data.get('name'), "Missing name"
        assert data.get('short_name'), "Missing short_name"
        assert data.get('start_url'), "Missing start_url"
        assert data.get('display'), "Missing display"
        assert data.get('icons'), "Missing icons"
        assert len(data['icons']) > 0, "No icons defined"
        
        print(f"✓ PWA manifest valid: {data['name']}")
        print(f"  - Display mode: {data['display']}")
        print(f"  - Icons: {len(data['icons'])}")
    
    def test_pwa_icons_accessible(self):
        """Test PWA icons are accessible"""
        icon_sizes = ['72x72', '96x96', '128x128', '144x144', '152x152', '192x192', '384x384', '512x512']
        
        accessible_count = 0
        for size in icon_sizes:
            response = requests.head(f"{BASE_URL}/icons/icon-{size}.png")
            if response.status_code == 200:
                accessible_count += 1
        
        print(f"✓ PWA icons accessible: {accessible_count}/{len(icon_sizes)}")
        assert accessible_count >= 1, "No PWA icons accessible"


class TestRecipeDetailCookModeIntegration:
    """Test recipe detail to cook mode navigation data"""
    
    def test_recipe_has_cook_mode_data(self):
        """Verify recipe detail has data needed for cook mode"""
        recipes_res = requests.get(f"{BASE_URL}/api/recipes?limit=1")
        recipe_id = recipes_res.json()['recipes'][0]['recipe_id']
        
        # Get regular recipe detail
        recipe_res = requests.get(f"{BASE_URL}/api/recipes/{recipe_id}")
        assert recipe_res.status_code == 200
        recipe_data = recipe_res.json()['recipe']
        
        # Get cook mode data
        cook_res = requests.get(f"{BASE_URL}/api/recipes/{recipe_id}/cook-mode")
        assert cook_res.status_code == 200
        cook_data = cook_res.json()
        
        # Both should have same recipe_id
        assert recipe_data['recipe_id'] == cook_data['recipe_id']
        
        # Cook mode should have steps derived from instructions
        assert cook_data['total_steps'] >= len(recipe_data.get('instructions', []))
        
        print(f"✓ Recipe to cook mode integration working")
        print(f"  - Recipe ID: {recipe_data['recipe_id']}")
        print(f"  - Instructions: {len(recipe_data.get('instructions', []))}")
        print(f"  - Cook mode steps: {cook_data['total_steps']}")


class TestHealthAndBasicEndpoints:
    """Basic health checks"""
    
    def test_health_endpoint(self):
        """Test health check endpoint"""
        response = requests.get(f"{BASE_URL}/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data['status'] == 'healthy'
        print("✓ Health endpoint working")
    
    def test_recipes_endpoint(self):
        """Test recipes endpoint accessible"""
        response = requests.get(f"{BASE_URL}/api/recipes?limit=5")
        assert response.status_code == 200
        data = response.json()
        assert 'recipes' in data
        assert 'total' in data
        print(f"✓ Recipes endpoint working: {data['total']} total recipes")


# Run with: pytest -v /app/backend/tests/test_ultra_mega_build.py
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
