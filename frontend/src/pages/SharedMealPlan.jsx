import { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { Button } from '../components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Badge } from '../components/ui/badge';
import { 
  Utensils, 
  Clock, 
  ShoppingCart, 
  Calendar,
  ArrowRight,
  Loader2
} from 'lucide-react';
import { toast } from 'sonner';
import { format } from 'date-fns';

const API = process.env.REACT_APP_BACKEND_URL + '/api';

const SharedMealPlan = () => {
  const { shareId } = useParams();
  const [mealPlan, setMealPlan] = useState(null);
  const [loading, setLoading] = useState(true);
  const [pushingToSmartShop, setPushingToSmartShop] = useState(false);

  useEffect(() => {
    fetchSharedMealPlan();
  }, [shareId]);

  const fetchSharedMealPlan = async () => {
    try {
      const res = await fetch(`${API}/shared/meal-plan/${shareId}`);
      
      if (res.ok) {
        const data = await res.json();
        setMealPlan(data);
      } else {
        setMealPlan(null);
      }
    } catch (error) {
      console.error('Failed to fetch shared meal plan:', error);
      setMealPlan(null);
    } finally {
      setLoading(false);
    }
  };

  const handlePushToSmartShop = async () => {
    if (!mealPlan?.meal_plans) return;
    
    setPushingToSmartShop(true);
    try {
      // Collect all ingredients from all recipes
      const items = [];
      mealPlan.meal_plans.forEach(mp => {
        if (mp.recipe?.ingredients) {
          mp.recipe.ingredients.forEach(ing => {
            items.push({
              name: ing.ingredient_name,
              quantity: ing.quantity,
              unit: ing.unit
            });
          });
        }
      });

      const res = await fetch(`${API}/smartshop/import`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ items })
      });

      if (res.ok) {
        const data = await res.json();
        toast.success(`Sent ${data.items_imported} items to SmartShop!`);
      }
    } catch (error) {
      console.error('Failed to push to SmartShop:', error);
      toast.error('Failed to send to SmartShop');
    } finally {
      setPushingToSmartShop(false);
    }
  };

  // Group meals by date
  const mealsByDate = mealPlan?.meal_plans?.reduce((acc, meal) => {
    const date = meal.date;
    if (!acc[date]) acc[date] = [];
    acc[date].push(meal);
    return acc;
  }, {}) || {};

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-[#F9F8F6]">
        <div className="animate-pulse text-center">
          <div className="w-16 h-16 bg-[#4A6C47] rounded-full mx-auto mb-4 flex items-center justify-center">
            <Utensils className="w-8 h-8 text-white" />
          </div>
          <p className="text-muted-foreground">Loading meal plan...</p>
        </div>
      </div>
    );
  }

  if (!mealPlan) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-[#F9F8F6]">
        <div className="text-center p-8">
          <Calendar className="w-16 h-16 mx-auto text-muted-foreground mb-4" />
          <h1 className="text-2xl font-bold mb-2">Meal Plan Not Found</h1>
          <p className="text-muted-foreground mb-6">
            This meal plan may have been removed or the link is invalid.
          </p>
          <Link to="/">
            <Button className="bg-[#4A6C47] hover:bg-[#3A5538]">
              Go to SmartMeal
            </Button>
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-[#F9F8F6]">
      {/* Header */}
      <header className="bg-white border-b sticky top-0 z-50">
        <div className="max-w-4xl mx-auto px-4 py-4 flex items-center justify-between">
          <Link to="/" className="flex items-center gap-2">
            <div className="w-9 h-9 bg-[#4A6C47] rounded-xl flex items-center justify-center">
              <Utensils className="w-5 h-5 text-white" />
            </div>
            <span className="font-semibold text-lg" style={{ fontFamily: 'Playfair Display, serif' }}>
              SmartMeal
            </span>
          </Link>
          <Link to="/">
            <Button variant="outline" data-testid="get-started-btn">
              Get Started Free
              <ArrowRight className="w-4 h-4 ml-2" />
            </Button>
          </Link>
        </div>
      </header>

      <main className="max-w-4xl mx-auto px-4 py-8">
        {/* Title Section */}
        <div className="text-center mb-8" data-testid="shared-meal-plan-header">
          <Badge className="mb-4 bg-[#4A6C47]">Shared Meal Plan</Badge>
          <h1 
            className="text-3xl md:text-4xl mb-2"
            style={{ fontFamily: 'Playfair Display, serif' }}
          >
            {mealPlan.title || 'Weekly Meal Plan'}
          </h1>
          <p className="text-muted-foreground">
            {mealPlan.meal_plans?.length || 0} meals planned
          </p>
        </div>

        {/* Action Buttons */}
        <div className="flex justify-center gap-3 mb-8">
          <Button
            onClick={handlePushToSmartShop}
            disabled={pushingToSmartShop}
            className="smartshop-btn text-white border-0"
            data-testid="shared-push-to-smartshop-btn"
          >
            {pushingToSmartShop ? (
              <Loader2 className="w-5 h-5 mr-2 animate-spin" />
            ) : (
              <ShoppingCart className="w-5 h-5 mr-2" />
            )}
            Send All Ingredients to SmartShop
          </Button>
        </div>

        {/* Meal Plan Cards */}
        <div className="space-y-6" data-testid="shared-meals-list">
          {Object.entries(mealsByDate).map(([date, meals]) => (
            <Card key={date}>
              <CardHeader>
                <CardTitle className="text-lg">
                  {format(new Date(date), 'EEEE, MMM d')}
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                {meals.map((meal) => (
                  <div 
                    key={meal.meal_plan_id}
                    className="flex gap-4 p-3 bg-[#F9F8F6] rounded-lg"
                  >
                    {meal.recipe && (
                      <>
                        <img
                          src={meal.recipe.image_url}
                          alt={meal.recipe.title}
                          className="w-20 h-20 rounded-lg object-cover"
                        />
                        <div className="flex-1">
                          <Badge variant="outline" className="mb-2">
                            {meal.meal_type}
                          </Badge>
                          <h3 
                            className="font-semibold"
                            style={{ fontFamily: 'Playfair Display, serif' }}
                          >
                            {meal.recipe.title}
                          </h3>
                          <div className="flex items-center gap-2 text-sm text-muted-foreground mt-1">
                            <Clock className="w-4 h-4" />
                            <span>{meal.recipe.prep_time + meal.recipe.cook_time} min</span>
                          </div>
                        </div>
                      </>
                    )}
                  </div>
                ))}
              </CardContent>
            </Card>
          ))}
        </div>

        {/* CTA Section */}
        <Card className="mt-8 bg-[#4A6C47] text-white" data-testid="shared-cta-card">
          <CardContent className="py-8 text-center">
            <h2 
              className="text-2xl mb-2"
              style={{ fontFamily: 'Playfair Display, serif' }}
            >
              Start Planning Your Own Meals
            </h2>
            <p className="text-white/80 mb-6">
              Create meal plans, generate grocery lists, and save time every week.
            </p>
            <Link to="/">
              <Button 
                size="lg" 
                className="bg-white text-[#4A6C47] hover:bg-white/90"
              >
                Get Started Free
                <ArrowRight className="w-5 h-5 ml-2" />
              </Button>
            </Link>
          </CardContent>
        </Card>
      </main>

      {/* Footer */}
      <footer className="py-8 px-4 border-t mt-8">
        <div className="max-w-4xl mx-auto text-center text-sm text-muted-foreground">
          <p>Powered by SmartMeal — Part of the SmartShop Ecosystem</p>
        </div>
      </footer>
    </div>
  );
};

export default SharedMealPlan;
