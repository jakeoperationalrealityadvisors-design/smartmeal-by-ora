import { useState, useEffect, useCallback } from 'react';
import { Link } from 'react-router-dom';
import Layout from '../components/Layout';
import { Button } from '../components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Badge } from '../components/ui/badge';
import { 
  ChevronLeft, 
  ChevronRight, 
  Plus,
  Trash2,
  ShoppingCart,
  Share2,
  Clock,
  Loader2
} from 'lucide-react';
import { toast } from 'sonner';
import { format, addDays, startOfWeek, isSameDay } from 'date-fns';

const API = process.env.REACT_APP_BACKEND_URL + '/api';

const MealPlanner = () => {
  const [currentWeekStart, setCurrentWeekStart] = useState(
    startOfWeek(new Date(), { weekStartsOn: 0 })
  );
  const [mealPlans, setMealPlans] = useState([]);
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);
  const [sharing, setSharing] = useState(false);

  const weekDays = Array.from({ length: 7 }, (_, i) => addDays(currentWeekStart, i));

  const fetchMealPlans = useCallback(async () => {
    setLoading(true);
    try {
      const res = await fetch(
        `${API}/meal-plans?week_start=${format(currentWeekStart, 'yyyy-MM-dd')}`,
        { credentials: 'include' }
      );
      
      if (res.ok) {
        const data = await res.json();
        setMealPlans(data.meal_plans || []);
      }
    } catch (error) {
      console.error('Failed to fetch meal plans:', error);
    } finally {
      setLoading(false);
    }
  }, [currentWeekStart]);

  useEffect(() => {
    fetchMealPlans();
  }, [fetchMealPlans]);

  const getMealsForDay = (date) => {
    const dateStr = format(date, 'yyyy-MM-dd');
    return mealPlans.filter(mp => mp.date === dateStr);
  };

  const handleRemoveMeal = async (mealPlanId) => {
    try {
      const res = await fetch(`${API}/meal-plans/${mealPlanId}`, {
        method: 'DELETE',
        credentials: 'include'
      });

      if (res.ok) {
        setMealPlans(prev => prev.filter(mp => mp.meal_plan_id !== mealPlanId));
        toast.success('Meal removed');
      }
    } catch (error) {
      console.error('Failed to remove meal:', error);
      toast.error('Failed to remove meal');
    }
  };

  const handleGenerateGroceryList = async () => {
    setGenerating(true);
    try {
      const res = await fetch(
        `${API}/grocery-lists/generate?week_start=${format(currentWeekStart, 'yyyy-MM-dd')}`,
        {
          method: 'POST',
          credentials: 'include'
        }
      );

      if (res.ok) {
        const data = await res.json();
        toast.success(`Generated grocery list with ${data.items?.length || 0} items!`);
      }
    } catch (error) {
      console.error('Failed to generate grocery list:', error);
      toast.error('Failed to generate grocery list');
    } finally {
      setGenerating(false);
    }
  };

  const handleShareMealPlan = async () => {
    setSharing(true);
    try {
      const res = await fetch(
        `${API}/meal-plans/share?week_start=${format(currentWeekStart, 'yyyy-MM-dd')}&title=My Weekly Meal Plan`,
        {
          method: 'POST',
          credentials: 'include'
        }
      );

      if (res.ok) {
        const data = await res.json();
        const shareUrl = `${window.location.origin}/shared/meal-plan/${data.share_id}`;
        
        if (navigator.share) {
          await navigator.share({
            title: 'My SmartMeal Plan',
            url: shareUrl
          });
        } else {
          await navigator.clipboard.writeText(shareUrl);
          toast.success('Share link copied to clipboard!');
        }
      }
    } catch (error) {
      console.error('Failed to share meal plan:', error);
      toast.error('Failed to create share link');
    } finally {
      setSharing(false);
    }
  };

  const prevWeek = () => {
    setCurrentWeekStart(prev => addDays(prev, -7));
  };

  const nextWeek = () => {
    setCurrentWeekStart(prev => addDays(prev, 7));
  };

  const isToday = (date) => isSameDay(date, new Date());

  return (
    <Layout>
      <div className="max-w-7xl mx-auto px-4 md:px-8 animate-fade-in pb-mobile-nav">
        {/* Header */}
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6">
          <div>
            <h1 
              className="text-3xl md:text-4xl mb-2"
              style={{ fontFamily: 'Playfair Display, serif' }}
              data-testid="meal-planner-title"
            >
              Meal Planner
            </h1>
            <p className="text-muted-foreground">
              Plan your meals for the week
            </p>
          </div>
          <div className="flex gap-2">
            <Button 
              variant="outline" 
              onClick={handleShareMealPlan}
              disabled={sharing || mealPlans.length === 0}
              data-testid="share-meal-plan-btn"
            >
              {sharing ? (
                <Loader2 className="w-4 h-4 mr-2 animate-spin" />
              ) : (
                <Share2 className="w-4 h-4 mr-2" />
              )}
              Share
            </Button>
            <Button
              onClick={handleGenerateGroceryList}
              disabled={generating || mealPlans.length === 0}
              className="bg-[#4A6C47] hover:bg-[#3A5538]"
              data-testid="generate-grocery-list-btn"
            >
              {generating ? (
                <Loader2 className="w-4 h-4 mr-2 animate-spin" />
              ) : (
                <ShoppingCart className="w-4 h-4 mr-2" />
              )}
              Generate Grocery List
            </Button>
          </div>
        </div>

        {/* Week Navigation */}
        <Card className="mb-6" data-testid="week-navigation">
          <CardContent className="flex items-center justify-between py-4">
            <Button variant="ghost" size="icon" onClick={prevWeek} data-testid="prev-week-btn">
              <ChevronLeft className="w-5 h-5" />
            </Button>
            <h2 className="text-lg font-semibold">
              {format(currentWeekStart, 'MMM d')} - {format(addDays(currentWeekStart, 6), 'MMM d, yyyy')}
            </h2>
            <Button variant="ghost" size="icon" onClick={nextWeek} data-testid="next-week-btn">
              <ChevronRight className="w-5 h-5" />
            </Button>
          </CardContent>
        </Card>

        {/* Calendar Grid */}
        {loading ? (
          <div className="grid grid-cols-1 md:grid-cols-7 gap-4">
            {[...Array(7)].map((_, i) => (
              <div key={i} className="animate-pulse">
                <div className="h-8 bg-gray-200 rounded mb-2" />
                <div className="h-40 bg-gray-100 rounded" />
              </div>
            ))}
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-7 gap-4" data-testid="meal-calendar-grid">
            {weekDays.map((day) => {
              const meals = getMealsForDay(day);
              const dayIsToday = isToday(day);
              
              return (
                <Card 
                  key={day.toISOString()} 
                  className={`${dayIsToday ? 'ring-2 ring-[#4A6C47]' : ''}`}
                  data-testid={`day-card-${format(day, 'yyyy-MM-dd')}`}
                >
                  <CardHeader className={`py-3 ${dayIsToday ? 'bg-[#4A6C47]/5' : ''}`}>
                    <CardTitle className="text-sm font-medium flex items-center justify-between">
                      <span>{format(day, 'EEE')}</span>
                      <span className={`text-lg ${dayIsToday ? 'text-[#4A6C47] font-bold' : ''}`}>
                        {format(day, 'd')}
                      </span>
                    </CardTitle>
                  </CardHeader>
                  <CardContent className="p-3 space-y-2 min-h-[120px]">
                    {meals.length === 0 ? (
                      <Link to="/recipes">
                        <div className="h-full flex flex-col items-center justify-center py-4 text-muted-foreground hover:text-[#4A6C47] transition-colors cursor-pointer border-2 border-dashed rounded-lg">
                          <Plus className="w-6 h-6 mb-1" />
                          <span className="text-xs">Add meal</span>
                        </div>
                      </Link>
                    ) : (
                      meals.map((meal) => (
                        <div 
                          key={meal.meal_plan_id}
                          className="bg-white border rounded-lg p-2 group"
                        >
                          {meal.recipe && (
                            <>
                              <Link to={`/recipes/${meal.recipe_id}`}>
                                <div className="flex items-start gap-2">
                                  <img
                                    src={meal.recipe.image_url}
                                    alt={meal.recipe.title}
                                    className="w-10 h-10 rounded object-cover flex-shrink-0"
                                  />
                                  <div className="min-w-0">
                                    <p className="text-xs font-medium line-clamp-2">
                                      {meal.recipe.title}
                                    </p>
                                    <div className="flex items-center gap-1 text-xs text-muted-foreground mt-1">
                                      <Clock className="w-3 h-3" />
                                      <span>{meal.recipe.prep_time + meal.recipe.cook_time}m</span>
                                    </div>
                                  </div>
                                </div>
                              </Link>
                              <div className="flex items-center justify-between mt-2">
                                <Badge variant="outline" className="text-xs">
                                  {meal.meal_type}
                                </Badge>
                                <Button
                                  variant="ghost"
                                  size="icon"
                                  className="h-6 w-6 opacity-0 group-hover:opacity-100 transition-opacity"
                                  onClick={() => handleRemoveMeal(meal.meal_plan_id)}
                                  data-testid={`remove-meal-${meal.meal_plan_id}`}
                                >
                                  <Trash2 className="w-3 h-3 text-red-500" />
                                </Button>
                              </div>
                            </>
                          )}
                        </div>
                      ))
                    )}
                  </CardContent>
                </Card>
              );
            })}
          </div>
        )}

        {/* Quick Tips */}
        <Card className="mt-6" data-testid="tips-card">
          <CardContent className="py-4">
            <div className="flex items-center gap-3 text-sm text-muted-foreground">
              <div className="w-8 h-8 bg-[#4A6C47]/10 rounded-full flex items-center justify-center">
                💡
              </div>
              <p>
                <strong>Tip:</strong> Browse recipes and click "Add to Meal Plan" to schedule meals. 
                Then generate your grocery list with one click!
              </p>
            </div>
          </CardContent>
        </Card>
      </div>
    </Layout>
  );
};

export default MealPlanner;
