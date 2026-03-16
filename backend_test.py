#!/usr/bin/env python3
import requests
import sys
from datetime import datetime

class SmartMealAPITester:
    def __init__(self, base_url="https://smart-grocery-hub-4.preview.emergentagent.com"):
        self.base_url = base_url
        self.api_base = f"{base_url}/api"
        self.session_token = "test_session_1773660175605"
        self.user_id = "test-user-1773660175605"
        self.tests_run = 0
        self.tests_passed = 0
        self.household_id = None
        self.recipe_id = None
        self.collection_id = None
        self.pantry_id = None
        self.meal_plan_id = None

    def run_test(self, name, method, endpoint, expected_status, data=None, params=None):
        """Run a single API test"""
        url = f"{self.api_base}{endpoint}"
        headers = {'Content-Type': 'application/json'}
        
        # Add session token via Authorization header
        if self.session_token:
            headers['Authorization'] = f'Bearer {self.session_token}'

        self.tests_run += 1
        print(f"\n🔍 Testing {name}...")
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, params=params)
            elif method == 'POST':
                response = requests.post(url, json=data, headers=headers)
            elif method == 'DELETE':
                response = requests.delete(url, headers=headers)
            elif method == 'PATCH':
                response = requests.patch(url, json=data, headers=headers)

            success = response.status_code == expected_status
            if success:
                self.tests_passed += 1
                print(f"✅ Passed - Status: {response.status_code}")
                try:
                    response_data = response.json() if response.content else {}
                    return success, response_data
                except:
                    return success, {}
            else:
                print(f"❌ Failed - Expected {expected_status}, got {response.status_code}")
                if response.content:
                    try:
                        error_data = response.json()
                        print(f"   Error: {error_data}")
                    except:
                        print(f"   Raw response: {response.text}")
                return False, {}

        except Exception as e:
            print(f"❌ Failed - Error: {str(e)}")
            return False, {}

    def test_health_check(self):
        """Test health check endpoint"""
        success, _ = self.run_test(
            "Health Check",
            "GET",
            "/health",
            200
        )
        return success

    def test_auth_me(self):
        """Test /auth/me endpoint"""
        success, response = self.run_test(
            "Auth Me",
            "GET",
            "/auth/me",
            200
        )
        if success and response.get('user_id') == self.user_id:
            print(f"   ✅ User authenticated successfully: {response.get('name', 'Unknown')}")
            return True
        elif success:
            print(f"   ❌ Wrong user returned: expected {self.user_id}, got {response.get('user_id')}")
            return False
        return success

    def test_create_household(self):
        """Test household creation"""
        success, response = self.run_test(
            "Create Household",
            "POST",
            "/households",
            200,
            data={"name": "Test Kitchen"}
        )
        if success and response.get('household_id'):
            self.household_id = response['household_id']
            print(f"   ✅ Household created: {self.household_id}")
            return True
        return success

    def test_get_recipes(self):
        """Test recipe listing"""
        success, response = self.run_test(
            "Get Recipes",
            "GET",
            "/recipes",
            200,
            params={"limit": 10}
        )
        if success and response.get('recipes'):
            recipes = response['recipes']
            print(f"   ✅ Found {len(recipes)} recipes, total: {response.get('total', 0)}")
            if recipes:
                self.recipe_id = recipes[0]['recipe_id']
                print(f"   ✅ Using recipe ID for tests: {self.recipe_id}")
            return True
        return success

    def test_get_recipe_detail(self):
        """Test single recipe endpoint"""
        if not self.recipe_id:
            print("   ❌ No recipe ID available for detail test")
            return False
        
        success, response = self.run_test(
            "Get Recipe Detail",
            "GET",
            f"/recipes/{self.recipe_id}",
            200
        )
        if success and response.get('recipe'):
            recipe = response['recipe']
            substitutions = response.get('substitutions', [])
            print(f"   ✅ Recipe details: {recipe.get('title', 'Unknown')}")
            print(f"   ✅ Substitutions available: {len(substitutions)}")
            return True
        return success

    def test_recipe_categories(self):
        """Test recipe categories endpoint"""
        success, response = self.run_test(
            "Get Recipe Categories",
            "GET",
            "/recipes/categories/list",
            200
        )
        if success:
            categories = response.get('categories', [])
            cuisines = response.get('cuisines', [])
            diets = response.get('diets', [])
            difficulties = response.get('difficulties', [])
            print(f"   ✅ Categories: {len(categories)}, Cuisines: {len(cuisines)}")
            print(f"   ✅ Diet tags: {len(diets)}, Difficulties: {len(difficulties)}")
            return True
        return success

    def test_recipe_search(self):
        """Test recipe search and filtering"""
        success, response = self.run_test(
            "Recipe Search - Chicken",
            "GET",
            "/recipes",
            200,
            params={"search": "chicken", "limit": 5}
        )
        if success:
            recipes = response.get('recipes', [])
            print(f"   ✅ Search results: {len(recipes)} recipes")
            return True
        return success

    def test_pantry_operations(self):
        """Test pantry CRUD operations"""
        # Create pantry item
        success, response = self.run_test(
            "Add Pantry Item",
            "POST",
            "/pantry",
            200,
            data={
                "ingredient_name": "Test Ingredient",
                "quantity": 2.0,
                "unit": "cups"
            }
        )
        if success and response.get('pantry_id'):
            self.pantry_id = response['pantry_id']
            print(f"   ✅ Pantry item created: {self.pantry_id}")
        else:
            return False

        # Get pantry items
        success, response = self.run_test(
            "Get Pantry Items",
            "GET",
            "/pantry",
            200
        )
        if success:
            items = response.get('items', [])
            print(f"   ✅ Pantry items: {len(items)}")
            return True
        return success

    def test_collections_operations(self):
        """Test collections CRUD operations"""
        # Create collection
        success, response = self.run_test(
            "Create Collection",
            "POST",
            "/collections",
            200,
            data={"title": "Test Collection"}
        )
        if success and response.get('collection_id'):
            self.collection_id = response['collection_id']
            print(f"   ✅ Collection created: {self.collection_id}")
        else:
            return False

        # Add recipe to collection
        if self.recipe_id:
            success, _ = self.run_test(
                "Add Recipe to Collection",
                "POST",
                f"/collections/{self.collection_id}/recipes/{self.recipe_id}",
                200
            )
            if not success:
                return False

        # Get collections
        success, response = self.run_test(
            "Get Collections",
            "GET",
            "/collections",
            200
        )
        if success:
            collections = response.get('collections', [])
            print(f"   ✅ Collections: {len(collections)}")
            return True
        return success

    def test_meal_plan_operations(self):
        """Test meal planning operations"""
        if not self.recipe_id:
            print("   ❌ No recipe ID available for meal plan test")
            return False

        # Add to meal plan
        success, response = self.run_test(
            "Add to Meal Plan",
            "POST",
            "/meal-plans",
            200,
            data={
                "recipe_id": self.recipe_id,
                "date": "2025-01-20",
                "meal_type": "dinner"
            }
        )
        if success and response.get('meal_plan_id'):
            self.meal_plan_id = response['meal_plan_id']
            print(f"   ✅ Meal plan item created: {self.meal_plan_id}")
        else:
            return False

        # Get meal plans
        success, response = self.run_test(
            "Get Meal Plans",
            "GET",
            "/meal-plans",
            200,
            params={"week_start": "2025-01-20"}
        )
        if success:
            meal_plans = response.get('meal_plans', [])
            print(f"   ✅ Meal plans: {len(meal_plans)}")
            return True
        return success

    def test_grocery_list_generation(self):
        """Test grocery list generation"""
        success, response = self.run_test(
            "Generate Grocery List",
            "POST",
            "/grocery-lists/generate?week_start=2025-01-20",
            200
        )
        if success:
            items = response.get('items', [])
            print(f"   ✅ Grocery list generated: {len(items)} items")
            return True
        return success

    def test_smartshop_integration(self):
        """Test SmartShop integration (mock endpoint)"""
        success, response = self.run_test(
            "SmartShop Import",
            "POST",
            "/smartshop/import",
            200,
            data={
                "items": [
                    {"name": "Chicken Breast", "quantity": 2, "unit": "lbs"},
                    {"name": "Rice", "quantity": 1, "unit": "cup"}
                ]
            }
        )
        if success:
            items_imported = response.get('items_imported', 0)
            smartshop_id = response.get('smartshop_list_id', 'unknown')
            estimated_total = response.get('estimated_total', 0)
            print(f"   ✅ SmartShop import: {items_imported} items, ID: {smartshop_id}")
            print(f"   ✅ Estimated total: ${estimated_total:.2f}")
            return True
        return success

    def cleanup(self):
        """Clean up test data"""
        print(f"\n🧹 Cleaning up test data...")
        
        # Delete meal plan
        if self.meal_plan_id:
            self.run_test("Delete Meal Plan", "DELETE", f"/meal-plans/{self.meal_plan_id}", 200)
        
        # Delete pantry item
        if self.pantry_id:
            self.run_test("Delete Pantry Item", "DELETE", f"/pantry/{self.pantry_id}", 200)

def main():
    tester = SmartMealAPITester()
    
    print("🚀 Starting SmartMeal API Tests...")
    print(f"🔗 Testing against: {tester.base_url}")
    print(f"👤 Using test user: {tester.user_id}")
    
    # Test sequence
    tests = [
        ("Health Check", tester.test_health_check),
        ("Authentication", tester.test_auth_me),
        ("Household Creation", tester.test_create_household),
        ("Recipe Listing", tester.test_get_recipes),
        ("Recipe Detail", tester.test_get_recipe_detail),
        ("Recipe Categories", tester.test_recipe_categories),
        ("Recipe Search", tester.test_recipe_search),
        ("Pantry Operations", tester.test_pantry_operations),
        ("Collections Operations", tester.test_collections_operations),
        ("Meal Plan Operations", tester.test_meal_plan_operations),
        ("Grocery List Generation", tester.test_grocery_list_generation),
        ("SmartShop Integration", tester.test_smartshop_integration)
    ]

    # Run all tests
    for test_name, test_func in tests:
        try:
            result = test_func()
            if not result:
                print(f"❌ {test_name} failed - stopping critical path tests")
                break
        except Exception as e:
            print(f"❌ {test_name} error: {str(e)}")

    # Cleanup
    tester.cleanup()

    # Results
    print(f"\n📊 Test Results")
    print(f"✅ Passed: {tester.tests_passed}/{tester.tests_run}")
    print(f"❌ Failed: {tester.tests_run - tester.tests_passed}/{tester.tests_run}")
    
    if tester.tests_passed == tester.tests_run:
        print("🎉 All tests passed!")
        return 0
    else:
        print("💥 Some tests failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())