import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import Layout from '../components/Layout';
import { Button } from '../components/ui/button';
import { Badge } from '../components/ui/badge';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '../components/ui/dialog';
import { Calendar } from '../components/ui/calendar';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '../components/ui/select';
import { 
  Clock, 
  Users, 
  ChefHat, 
  ArrowLeft, 
  Calendar as CalendarIcon,
  ShoppingCart,
  Repeat,
  Check,
  Loader2,
  PlayCircle
} from 'lucide-react';
import { toast } from 'sonner';
import { format } from 'date-fns';
import { BallButton } from '../components/FAB';

const API = process.env.REACT_APP_BACKEND_URL + '/api';

const RecipeDetail = () => {
  const { recipeId } = useParams();
  const navigate = useNavigate();
  const [recipe, setRecipe] = useState(null);
  const [substitutions, setSubstitutions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [addingToMealPlan, setAddingToMealPlan] = useState(false);
  const [pushingToSmartShop, setPushingToSmartShop] = useState(false);
  const [selectedDate, setSelectedDate] = useState(new Date());
  const [mealType, setMealType] = useState('dinner');
  const [dialogOpen, setDialogOpen] = useState(false);

  useEffect(() => {
    fetchRecipe();
  }, [recipeId]);

  const fetchRecipe = async () => {
    try {
      const res = await fetch(`${API}/recipes/${recipeId}`, {
        credentials: 'include'
      });
      
      if (res.ok) {
        const data = await res.json();
        setRecipe(data.recipe);
        setSubstitutions(data.substitutions || []);
      } else {
        toast.error('Recipe not found');
        navigate('/recipes');
      }
    } catch (error) {
      console.error('Failed to fetch recipe:', error);
      toast.error('Failed to load recipe');
    } finally {
      setLoading(false);
    }
  };

  const handleAddToMealPlan = async () => {
    setAddingToMealPlan(true);
    try {
      const res = await fetch(`${API}/meal-plans`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        credentials: 'include',
        body: JSON.stringify({
          recipe_id: recipeId,
          date: format(selectedDate, 'yyyy-MM-dd'),
          meal_type: mealType
        })
      });

      if (res.ok) {
        toast.success('Added to meal plan!');
        setDialogOpen(false);
      } else {
        toast.error('Failed to add to meal plan');
      }
    } catch (error) {
      console.error('Failed to add to meal plan:', error);
      toast.error('Failed to add to meal plan');
    } finally {
      setAddingToMealPlan(false);
    }
  };

  const handlePushToSmartShop = async () => {
    setPushingToSmartShop(true);
    try {
      const items = recipe.ingredients.map(ing => ({
        name: ing.ingredient_name,
        quantity: ing.quantity,
        unit: ing.unit
      }));

      const res = await fetch(`${API}/smartshop/import`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        credentials: 'include',
        body: JSON.stringify({ items })
      });

      if (res.ok) {
        const data = await res.json();
        toast.success(`Sent ${data.items_imported} items to SmartShop!`);
      } else {
        toast.error('Failed to send to SmartShop');
      }
    } catch (error) {
      console.error('Failed to push to SmartShop:', error);
      toast.error('Failed to send to SmartShop');
    } finally {
      setPushingToSmartShop(false);
    }
  };

  const getSubstitute = (ingredientName) => {
    const sub = substitutions.find(
      s => s.original.toLowerCase() === ingredientName.toLowerCase()
    );
    return sub?.substitutes || [];
  };

  if (loading) {
    return (
      <Layout>
        <div className="max-w-4xl mx-auto px-4 md:px-8">
          <div className="animate-pulse">
            <div className="h-64 bg-gray-200 rounded-xl mb-6" />
            <div className="h-8 bg-gray-200 rounded w-1/2 mb-4" />
            <div className="h-4 bg-gray-200 rounded w-3/4 mb-2" />
            <div className="h-4 bg-gray-200 rounded w-2/3" />
          </div>
        </div>
      </Layout>
    );
  }

  if (!recipe) return null;

  return (
    <Layout>
      <div className="max-w-4xl mx-auto px-4 md:px-8 animate-fade-in pb-mobile-nav">
        {/* Back Button */}
        <Button
          variant="ghost"
          onClick={() => navigate(-1)}
          className="mb-4"
          data-testid="back-btn"
        >
          <ArrowLeft className="w-4 h-4 mr-2" />
          Back to Recipes
        </Button>

        {/* Hero Image */}
        <div className="relative rounded-2xl overflow-hidden mb-6">
          <img
            src={recipe.image_url}
            alt={recipe.title}
            className="w-full h-64 md:h-80 object-cover"
          />
          <div className="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent" />
          <div className="absolute bottom-6 left-6 right-6">
            <div className="flex gap-2 mb-3">
              <Badge className="bg-white/90 text-foreground">{recipe.category}</Badge>
              <Badge className="bg-white/90 text-foreground">{recipe.cuisine}</Badge>
              <Badge className="bg-[#4A6C47] text-white">{recipe.difficulty}</Badge>
            </div>
            <h1 
              className="text-3xl md:text-4xl text-white font-bold"
              style={{ fontFamily: 'Playfair Display, serif' }}
              data-testid="recipe-title"
            >
              {recipe.title}
            </h1>
          </div>
        </div>

        {/* Quick Info */}
        <div className="flex flex-wrap gap-4 mb-6">
          <div className="flex items-center gap-2 text-muted-foreground">
            <Clock className="w-5 h-5" />
            <span>Prep: {recipe.prep_time} min</span>
          </div>
          <div className="flex items-center gap-2 text-muted-foreground">
            <ChefHat className="w-5 h-5" />
            <span>Cook: {recipe.cook_time} min</span>
          </div>
          <div className="flex items-center gap-2 text-muted-foreground">
            <Users className="w-5 h-5" />
            <span>{recipe.servings} servings</span>
          </div>
        </div>

        {/* Diet Tags */}
        {recipe.diet_tags?.length > 0 && (
          <div className="flex gap-2 mb-6 flex-wrap">
            {recipe.diet_tags.map((tag) => (
              <Badge key={tag} variant="outline">{tag}</Badge>
            ))}
          </div>
        )}

        {/* Description */}
        <p className="text-muted-foreground mb-8">{recipe.description}</p>

        {/* Action Buttons */}
        <div className="flex flex-col sm:flex-row gap-3 mb-8">
          {/* Start Cooking Ball Button - Primary CTA */}
          <Button 
            size="lg" 
            onClick={() => navigate(`/recipes/${recipeId}/cook`)}
            className="bg-gradient-to-r from-orange-500 to-red-500 hover:from-orange-600 hover:to-red-600 text-white rounded-full"
            data-testid="start-cooking-btn"
          >
            <PlayCircle className="w-5 h-5 mr-2" />
            Start Cooking
          </Button>

          <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
            <DialogTrigger asChild>
              <Button 
                size="lg" 
                className="bg-[#4A6C47] hover:bg-[#3A5538] rounded-full"
                data-testid="add-to-meal-plan-btn"
              >
                <CalendarIcon className="w-5 h-5 mr-2" />
                Add to Meal Plan
              </Button>
            </DialogTrigger>
            <DialogContent className="sm:max-w-md">
              <DialogHeader>
                <DialogTitle>Add to Meal Plan</DialogTitle>
              </DialogHeader>
              <div className="space-y-4 py-4">
                <div className="flex justify-center">
                  <Calendar
                    mode="single"
                    selected={selectedDate}
                    onSelect={(date) => date && setSelectedDate(date)}
                    className="rounded-md border"
                    data-testid="meal-plan-calendar"
                  />
                </div>
                <Select value={mealType} onValueChange={setMealType}>
                  <SelectTrigger data-testid="meal-type-select">
                    <SelectValue placeholder="Select meal type" />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="breakfast">Breakfast</SelectItem>
                    <SelectItem value="lunch">Lunch</SelectItem>
                    <SelectItem value="dinner">Dinner</SelectItem>
                    <SelectItem value="snack">Snack</SelectItem>
                  </SelectContent>
                </Select>
                <Button 
                  onClick={handleAddToMealPlan} 
                  disabled={addingToMealPlan}
                  className="w-full bg-[#4A6C47] hover:bg-[#3A5538]"
                  data-testid="confirm-add-meal-plan-btn"
                >
                  {addingToMealPlan ? (
                    <Loader2 className="w-4 h-4 mr-2 animate-spin" />
                  ) : (
                    <Check className="w-4 h-4 mr-2" />
                  )}
                  Add for {format(selectedDate, 'MMM d, yyyy')}
                </Button>
              </div>
            </DialogContent>
          </Dialog>

          <Button 
            size="lg" 
            variant="outline"
            onClick={handlePushToSmartShop}
            disabled={pushingToSmartShop}
            className="smartshop-btn text-white border-0 rounded-full"
            data-testid="push-to-smartshop-btn"
          >
            {pushingToSmartShop ? (
              <Loader2 className="w-5 h-5 mr-2 animate-spin" />
            ) : (
              <ShoppingCart className="w-5 h-5 mr-2" />
            )}
            Send to SmartShop
          </Button>
        </div>

        {/* Two Column Layout */}
        <div className="grid md:grid-cols-2 gap-6">
          {/* Ingredients */}
          <Card data-testid="ingredients-section">
            <CardHeader>
              <CardTitle style={{ fontFamily: 'Playfair Display, serif' }}>
                Ingredients
              </CardTitle>
            </CardHeader>
            <CardContent>
              <ul className="space-y-1">
                {recipe.ingredients.map((ing, index) => {
                  const subs = getSubstitute(ing.ingredient_name);
                  return (
                    <li key={index} className="ingredient-item">
                      <Check className="w-4 h-4 text-[#4A6C47] flex-shrink-0" />
                      <div className="flex-1">
                        <span>
                          {ing.quantity} {ing.unit} {ing.ingredient_name}
                        </span>
                        {subs.length > 0 && (
                          <div className="substitution-hint mt-1">
                            <Repeat className="w-3 h-3" />
                            <span>Swap: {subs.slice(0, 2).join(', ')}</span>
                          </div>
                        )}
                      </div>
                    </li>
                  );
                })}
              </ul>
            </CardContent>
          </Card>

          {/* Instructions */}
          <Card data-testid="instructions-section">
            <CardHeader>
              <CardTitle style={{ fontFamily: 'Playfair Display, serif' }}>
                Instructions
              </CardTitle>
            </CardHeader>
            <CardContent>
              <ol className="space-y-4">
                {recipe.instructions.map((step, index) => (
                  <li key={index} className="flex gap-3">
                    <div className="w-6 h-6 bg-[#4A6C47] text-white rounded-full flex items-center justify-center text-sm flex-shrink-0">
                      {index + 1}
                    </div>
                    <p className="text-muted-foreground">{step}</p>
                  </li>
                ))}
              </ol>
            </CardContent>
          </Card>
        </div>

        {/* Substitutions Info */}
        {substitutions.length > 0 && (
          <Card className="mt-6" data-testid="substitutions-section">
            <CardHeader>
              <CardTitle 
                className="flex items-center gap-2"
                style={{ fontFamily: 'Playfair Display, serif' }}
              >
                <Repeat className="w-5 h-5 text-[#E67E22]" />
                Possible Substitutions
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="grid sm:grid-cols-2 gap-4">
                {substitutions.map((sub, index) => (
                  <div 
                    key={index} 
                    className="flex items-center gap-3 p-3 bg-[#F9F8F6] rounded-lg"
                  >
                    <span className="font-medium">{sub.original}</span>
                    <ArrowLeft className="w-4 h-4 rotate-180 text-muted-foreground" />
                    <span className="text-muted-foreground">
                      {sub.substitutes.slice(0, 2).join(', ')}
                    </span>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        )}
      </div>
    </Layout>
  );
};

export default RecipeDetail;
