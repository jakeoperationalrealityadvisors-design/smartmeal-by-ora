import { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import Layout from '../components/Layout';
import { useAuth } from '../context/AuthContext';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Badge } from '../components/ui/badge';
import { 
  ChefHat, 
  Calendar, 
  ShoppingCart, 
  Package, 
  ArrowRight,
  Clock,
  Users,
  TrendingUp,
  Plus,
  PlayCircle,
  Utensils,
  Sparkles
} from 'lucide-react';
import { toast } from 'sonner';
import { BallButton } from '../components/FAB';

const API = process.env.REACT_APP_BACKEND_URL + '/api';

const Dashboard = () => {
  const { user, household, createHousehold } = useAuth();
  const navigate = useNavigate();
  const [recentRecipes, setRecentRecipes] = useState([]);
  const [todayMeals, setTodayMeals] = useState([]);
  const [mealPlanCount, setMealPlanCount] = useState(0);
  const [pantryCount, setPantryCount] = useState(0);
  const [groceryItems, setGroceryItems] = useState([]);
  const [totalRecipes, setTotalRecipes] = useState(0);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      // Fetch dashboard summary
      const summaryRes = await fetch(`${API}/dashboard/summary`, {
        credentials: 'include'
      });
      if (summaryRes.ok) {
        const data = await summaryRes.json();
        setTodayMeals(data.today_meals || []);
        setMealPlanCount(data.week_meal_count || 0);
        setPantryCount(data.pantry_count || 0);
        setGroceryItems(data.grocery_items || []);
        setTotalRecipes(data.total_recipes || 180);
      }

      // Fetch recent recipes
      const recipesRes = await fetch(`${API}/recipes?limit=4`, {
        credentials: 'include'
      });
      if (recipesRes.ok) {
        const data = await recipesRes.json();
        setRecentRecipes(data.recipes || []);
      }
    } catch (error) {
      console.error('Dashboard fetch error:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateHousehold = async () => {
    const name = user?.name ? `${user.name}'s Kitchen` : 'My Kitchen';
    const result = await createHousehold(name);
    if (result) {
      toast.success('Household created!');
    } else {
      toast.error('Failed to create household');
    }
  };

  return (
    <Layout>
      <div className="max-w-7xl mx-auto px-4 md:px-8 animate-fade-in">
        {/* Welcome Section */}
        <div className="mb-6">
          <h1 
            className="text-3xl md:text-4xl mb-2"
            style={{ fontFamily: 'Playfair Display, serif' }}
            data-testid="dashboard-welcome"
          >
            Welcome back, {user?.name?.split(' ')[0] || 'Chef'}!
          </h1>
          <p className="text-muted-foreground">
            Ready to plan some delicious meals?
          </p>
        </div>

        {/* Household Setup Card */}
        {!household && (
          <Card className="mb-6 border-[#E67E22] bg-[#E67E22]/5" data-testid="household-setup-card">
            <CardContent className="flex flex-col md:flex-row items-center justify-between gap-4 py-6">
              <div className="flex items-center gap-4">
                <div className="w-12 h-12 bg-[#E67E22]/20 rounded-full flex items-center justify-center">
                  <Users className="w-6 h-6 text-[#E67E22]" />
                </div>
                <div>
                  <h3 className="font-semibold">Set up your household</h3>
                  <p className="text-sm text-muted-foreground">
                    Create a household to start planning meals and tracking your pantry
                  </p>
                </div>
              </div>
              <Button 
                onClick={handleCreateHousehold}
                className="bg-[#E67E22] hover:bg-[#D35400]"
                data-testid="create-household-btn"
              >
                <Plus className="w-4 h-4 mr-2" />
                Create Household
              </Button>
            </CardContent>
          </Card>
        )}

        {/* What's For Dinner Tonight - Hero Section */}
        <Card className="mb-6 overflow-hidden bg-gradient-to-r from-[#4A6C47] to-[#3A5538] text-white" data-testid="whats-for-dinner">
          <CardContent className="p-6">
            <div className="flex flex-col md:flex-row items-center gap-6">
              <div className="flex-1">
                <div className="flex items-center gap-2 mb-2">
                  <Sparkles className="w-5 h-5" />
                  <span className="text-sm font-medium opacity-90">What's For Dinner Tonight?</span>
                </div>
                {todayMeals.length > 0 ? (
                  <div className="space-y-3">
                    {todayMeals.map((meal, index) => (
                      <div key={index} className="flex items-center gap-4 bg-white/10 rounded-xl p-3">
                        <img 
                          src={meal.recipe.image_url} 
                          alt={meal.recipe.title}
                          className="w-16 h-16 rounded-lg object-cover"
                          loading="lazy"
                        />
                        <div className="flex-1">
                          <h3 className="font-semibold">{meal.recipe.title}</h3>
                          <div className="flex items-center gap-2 text-sm opacity-80">
                            <Clock className="w-4 h-4" />
                            <span>{meal.recipe.prep_time + meal.recipe.cook_time} min</span>
                          </div>
                        </div>
                        <Button
                          onClick={() => navigate(`/recipes/${meal.recipe.recipe_id}/cook`)}
                          className="bg-white/20 hover:bg-white/30 rounded-full"
                          size="sm"
                          data-testid={`start-cooking-${index}`}
                        >
                          <PlayCircle className="w-4 h-4 mr-1" />
                          Cook
                        </Button>
                      </div>
                    ))}
                  </div>
                ) : (
                  <div>
                    <h2 className="text-2xl font-semibold mb-2" style={{ fontFamily: 'Playfair Display, serif' }}>
                      No meals planned for today
                    </h2>
                    <p className="opacity-80 mb-4">Browse recipes and add something delicious!</p>
                    <Button 
                      onClick={() => navigate('/recipes')}
                      className="bg-white text-[#4A6C47] hover:bg-white/90"
                      data-testid="browse-recipes-cta"
                    >
                      <ChefHat className="w-4 h-4 mr-2" />
                      Browse Recipes
                    </Button>
                  </div>
                )}
              </div>
              <div className="flex flex-col gap-3">
                <div className="flex items-center gap-3">
                  <BallButton
                    icon={Utensils}
                    variant="cooking"
                    size="lg"
                    onClick={() => todayMeals[0] && navigate(`/recipes/${todayMeals[0].recipe.recipe_id}/cook`)}
                    data-testid="ball-btn-cook"
                    className={todayMeals.length === 0 ? 'opacity-50 pointer-events-none' : ''}
                  />
                  <span className="text-sm font-medium hidden md:inline">Start Cooking</span>
                </div>
                <div className="flex items-center gap-3">
                  <BallButton
                    icon={ShoppingCart}
                    variant="outline"
                    size="lg"
                    onClick={() => navigate('/grocery-list')}
                    data-testid="ball-btn-grocery"
                    className="!bg-white/20 !border-white/30 !text-white hover:!bg-white/30"
                  />
                  <span className="text-sm font-medium hidden md:inline">Grocery List</span>
                </div>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Quick Stats */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
          <Link to="/recipes" data-testid="stat-recipes">
            <Card className="hover:shadow-md transition-all hover:-translate-y-1 cursor-pointer h-full">
              <CardContent className="flex flex-col items-center justify-center py-5 text-center">
                <div className="w-12 h-12 bg-[#4A6C47] rounded-xl flex items-center justify-center mb-2">
                  <ChefHat className="w-6 h-6 text-white" />
                </div>
                <span className="text-2xl font-bold text-[#4A6C47]">{totalRecipes}</span>
                <span className="text-xs text-muted-foreground">Recipes</span>
              </CardContent>
            </Card>
          </Link>
          <Link to="/meal-planner" data-testid="stat-meals">
            <Card className="hover:shadow-md transition-all hover:-translate-y-1 cursor-pointer h-full">
              <CardContent className="flex flex-col items-center justify-center py-5 text-center">
                <div className="w-12 h-12 bg-[#E67E22] rounded-xl flex items-center justify-center mb-2">
                  <Calendar className="w-6 h-6 text-white" />
                </div>
                <span className="text-2xl font-bold text-[#E67E22]">{mealPlanCount}</span>
                <span className="text-xs text-muted-foreground">This Week</span>
              </CardContent>
            </Card>
          </Link>
          <Link to="/pantry" data-testid="stat-pantry">
            <Card className="hover:shadow-md transition-all hover:-translate-y-1 cursor-pointer h-full">
              <CardContent className="flex flex-col items-center justify-center py-5 text-center">
                <div className="w-12 h-12 bg-purple-500 rounded-xl flex items-center justify-center mb-2">
                  <Package className="w-6 h-6 text-white" />
                </div>
                <span className="text-2xl font-bold text-purple-500">{pantryCount}</span>
                <span className="text-xs text-muted-foreground">Pantry Items</span>
              </CardContent>
            </Card>
          </Link>
          <Link to="/grocery-list" data-testid="stat-grocery">
            <Card className="hover:shadow-md transition-all hover:-translate-y-1 cursor-pointer h-full">
              <CardContent className="flex flex-col items-center justify-center py-5 text-center">
                <div className="w-12 h-12 bg-blue-500 rounded-xl flex items-center justify-center mb-2">
                  <ShoppingCart className="w-6 h-6 text-white" />
                </div>
                <span className="text-2xl font-bold text-blue-500">{groceryItems.length}</span>
                <span className="text-xs text-muted-foreground">Grocery Items</span>
              </CardContent>
            </Card>
          </Link>
        </div>

        {/* Recent Recipes */}
        <Card data-testid="recent-recipes-section">
          <CardHeader className="flex flex-row items-center justify-between">
            <CardTitle style={{ fontFamily: 'Playfair Display, serif' }}>
              Discover Recipes
            </CardTitle>
            <Link to="/recipes">
              <Button variant="ghost" size="sm" data-testid="view-all-recipes-btn">
                View All
                <ArrowRight className="w-4 h-4 ml-1" />
              </Button>
            </Link>
          </CardHeader>
          <CardContent>
            {loading ? (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
                {[...Array(4)].map((_, i) => (
                  <div key={i} className="animate-pulse">
                    <div className="h-40 bg-gray-200 rounded-xl mb-3" />
                    <div className="h-4 bg-gray-200 rounded w-3/4 mb-2" />
                    <div className="h-3 bg-gray-200 rounded w-1/2" />
                  </div>
                ))}
              </div>
            ) : (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
                {recentRecipes.map((recipe) => (
                  <Link 
                    key={recipe.recipe_id} 
                    to={`/recipes/${recipe.recipe_id}`}
                    className="recipe-card"
                    data-testid={`recipe-card-${recipe.recipe_id}`}
                  >
                    <div className="rounded-xl overflow-hidden border border-border/40 bg-white">
                      <img
                        src={recipe.image_url}
                        alt={recipe.title}
                        className="w-full h-36 object-cover"
                        loading="lazy"
                      />
                      <div className="p-3">
                        <h3 className="font-medium text-sm line-clamp-1">{recipe.title}</h3>
                        <div className="flex items-center gap-2 mt-2 text-xs text-muted-foreground">
                          <Clock className="w-3 h-3" />
                          <span>{recipe.prep_time + recipe.cook_time} min</span>
                          <span className="text-[#4A6C47] ml-auto">{recipe.category}</span>
                        </div>
                      </div>
                    </div>
                  </Link>
                ))}
              </div>
            )}
          </CardContent>
        </Card>
      </div>
    </Layout>
  );
};

export default Dashboard;
