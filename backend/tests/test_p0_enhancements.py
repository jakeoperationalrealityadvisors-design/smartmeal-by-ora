"""
P0 Enhancements Backend Tests
Tests for: Recipe seeding expansion, new taxonomy, ingredient normalization, PWA
"""
import pytest
import requests
import os

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', '').rstrip('/')

class TestRecipeEnhancements:
    """Test recipe seeding expansion and new taxonomy fields"""
    
    def test_recipe_count_meets_target(self):
        """Verify 145+ recipes are seeded"""
        response = requests.get(f"{BASE_URL}/api/recipes?limit=1")
        assert response.status_code == 200
        data = response.json()
        assert data['total'] >= 145, f"Expected 145+ recipes, got {data['total']}"
        print(f"✓ Recipe count: {data['total']} (target: 145+)")
    
    def test_recipe_has_new_taxonomy_fields(self):
        """Verify recipes include origin, meal_type, item_type"""
        response = requests.get(f"{BASE_URL}/api/recipes?limit=10")
        assert response.status_code == 200
        data = response.json()
        
        recipes_with_origin = sum(1 for r in data['recipes'] if r.get('origin'))
        recipes_with_meal_type = sum(1 for r in data['recipes'] if r.get('meal_type'))
        recipes_with_item_type = sum(1 for r in data['recipes'] if r.get('item_type'))
        
        assert recipes_with_origin > 0, "No recipes have origin field"
        assert recipes_with_meal_type > 0, "No recipes have meal_type field"
        assert recipes_with_item_type > 0, "No recipes have item_type field"
        print(f"✓ Taxonomy fields present: origin={recipes_with_origin}, meal_type={recipes_with_meal_type}, item_type={recipes_with_item_type}")
    
    def test_filter_by_origin(self):
        """Test recipe filtering by origin"""
        response = requests.get(f"{BASE_URL}/api/recipes?origin=Asian")
        assert response.status_code == 200
        data = response.json()
        assert data['total'] > 0, "No Asian recipes found"
        # Verify all returned recipes have Asian origin
        for recipe in data['recipes']:
            assert 'Asian' in recipe.get('origin', ''), f"Recipe {recipe['title']} doesn't have Asian origin"
        print(f"✓ Asian recipes: {data['total']}")
    
    def test_filter_by_meal_type(self):
        """Test recipe filtering by meal_type"""
        for meal in ['breakfast', 'lunch', 'dinner']:
            response = requests.get(f"{BASE_URL}/api/recipes?meal_type={meal}")
            assert response.status_code == 200
            data = response.json()
            assert data['total'] > 0, f"No {meal} recipes found"
            print(f"✓ {meal.capitalize()} recipes: {data['total']}")
    
    def test_filter_by_item_type(self):
        """Test recipe filtering by item_type"""
        response = requests.get(f"{BASE_URL}/api/recipes?item_type=appetizer")
        assert response.status_code == 200
        data = response.json()
        assert data['total'] > 0, "No appetizer recipes found"
        print(f"✓ Appetizer recipes: {data['total']}")


class TestCategoriesEndpoint:
    """Test /api/recipes/categories/list returns new taxonomy"""
    
    def test_categories_list_includes_new_fields(self):
        """Verify categories endpoint returns origins, meal_types, item_types"""
        response = requests.get(f"{BASE_URL}/api/recipes/categories/list")
        assert response.status_code == 200
        data = response.json()
        
        # Check all required fields exist
        assert 'categories' in data
        assert 'cuisines' in data
        assert 'origins' in data, "Missing origins field"
        assert 'meal_types' in data, "Missing meal_types field"
        assert 'item_types' in data, "Missing item_types field"
        
        # Check they have values
        assert len(data['origins']) > 0, "origins list is empty"
        assert len(data['meal_types']) > 0, "meal_types list is empty"
        assert len(data['item_types']) > 0, "item_types list is empty"
        
        print(f"✓ Origins: {data['origins']}")
        print(f"✓ Meal types: {data['meal_types']}")
        print(f"✓ Item types: {data['item_types']}")


class TestIngredientIntelligence:
    """Test ingredient normalization and sections endpoints"""
    
    def test_ingredient_normalize_endpoint(self):
        """Test /api/ingredients/normalize/{ingredient}"""
        test_cases = [
            ("garlic cloves", "garlic", "produce"),
            ("fresh parsley", "parsley", "produce"),
            ("eggs", "egg", "dairy"),
            ("olive oil", "olive oil", "pantry"),
            ("chicken breasts", "chicken breast", "meat"),
        ]
        
        for original, expected_normalized, expected_section in test_cases:
            response = requests.get(f"{BASE_URL}/api/ingredients/normalize/{original}")
            assert response.status_code == 200, f"Failed for {original}"
            data = response.json()
            
            assert data['original'] == original
            assert data['normalized'] == expected_normalized, f"Expected {expected_normalized}, got {data['normalized']}"
            assert data['section'] == expected_section, f"Expected section {expected_section}, got {data['section']}"
            print(f"✓ {original} -> {data['normalized']} ({data['section']})")
    
    def test_ingredient_sections_endpoint(self):
        """Test /api/ingredients/sections returns all sections"""
        response = requests.get(f"{BASE_URL}/api/ingredients/sections")
        assert response.status_code == 200
        data = response.json()
        
        assert 'sections' in data
        assert 'section_icons' in data
        
        expected_sections = ['produce', 'meat', 'dairy', 'pantry', 'frozen', 'bakery', 'beverages']
        for section in expected_sections:
            assert section in data['sections'], f"Missing section: {section}"
            assert section in data['section_icons'], f"Missing icon for: {section}"
        
        print(f"✓ Sections: {data['sections']}")
        print(f"✓ Section icons available for all sections")
    
    def test_ingredient_aliases_endpoint(self):
        """Test /api/ingredients/aliases returns alias mappings"""
        response = requests.get(f"{BASE_URL}/api/ingredients/aliases")
        assert response.status_code == 200
        data = response.json()
        
        assert 'aliases' in data
        assert len(data['aliases']) > 0, "No aliases returned"
        
        # Check some expected canonical names
        assert 'garlic' in data['aliases'], "garlic not in aliases"
        assert 'olive oil' in data['aliases'], "olive oil not in aliases"
        
        print(f"✓ Ingredient aliases count: {len(data['aliases'])}")


class TestPWAEndpoints:
    """Test PWA-related endpoints"""
    
    def test_manifest_accessible(self):
        """Test manifest.json is accessible"""
        response = requests.get(f"{BASE_URL}/manifest.json")
        assert response.status_code == 200
        data = response.json()
        
        # Required PWA fields
        assert data.get('name'), "Missing name"
        assert data.get('short_name'), "Missing short_name"
        assert data.get('start_url'), "Missing start_url"
        assert data.get('display'), "Missing display"
        assert data.get('icons'), "Missing icons"
        
        # Check icons array
        assert len(data['icons']) >= 1, "No icons defined"
        
        # Check theme color
        assert data.get('theme_color') == '#4A6C47', f"Unexpected theme_color: {data.get('theme_color')}"
        
        print(f"✓ PWA manifest valid: {data['name']}")
    
    def test_pwa_icons_accessible(self):
        """Test PWA icons are accessible"""
        icon_sizes = ['72x72', '96x96', '128x128', '144x144', '152x152', '192x192', '384x384', '512x512']
        
        for size in icon_sizes:
            response = requests.head(f"{BASE_URL}/icons/icon-{size}.png")
            assert response.status_code == 200, f"Icon {size} not accessible"
        
        print(f"✓ All {len(icon_sizes)} PWA icons accessible")


class TestAuthenticatedEndpoints:
    """Test authenticated endpoints with test session"""
    
    @pytest.fixture
    def auth_headers(self):
        return {"Authorization": "Bearer test_session_demo123"}
    
    def test_auth_me_with_session(self, auth_headers):
        """Test /api/auth/me with test session"""
        response = requests.get(f"{BASE_URL}/api/auth/me", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        
        assert 'user_id' in data
        assert 'email' in data
        assert 'name' in data
        print(f"✓ Auth working: {data['name']}")


class TestGroceryListNormalization:
    """Test grocery list generation uses ingredient normalization"""
    
    def test_grocery_list_generation(self):
        """Verify grocery list endpoint exists and works"""
        # This is an authenticated endpoint, just test it doesn't 500
        response = requests.get(f"{BASE_URL}/api/grocery-lists", 
                               headers={"Authorization": "Bearer test_session_demo123"})
        # May return empty or 401 if no household, but shouldn't error
        assert response.status_code in [200, 401, 404], f"Unexpected status: {response.status_code}"
        print("✓ Grocery list endpoint accessible")


# Run with: pytest -v /app/backend/tests/test_p0_enhancements.py
if __name__ == "__main__":
    pytest.main([__file__, "-v"])
