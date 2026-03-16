import { useState, useEffect, useCallback } from 'react';
import { Link } from 'react-router-dom';
import Layout from '../components/Layout';
import { Input } from '../components/ui/input';
import { Button } from '../components/ui/button';
import { Badge } from '../components/ui/badge';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '../components/ui/select';
import { Search, Clock, Users, Filter, X, ChefHat, Globe, UtensilsCrossed } from 'lucide-react';

const API = process.env.REACT_APP_BACKEND_URL + '/api';

const RecipeExplorer = () => {
  const [recipes, setRecipes] = useState([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [category, setCategory] = useState('');
  const [cuisine, setCuisine] = useState('');
  const [difficulty, setDifficulty] = useState('');
  const [maxTime, setMaxTime] = useState('');
  const [mealType, setMealType] = useState('');
  const [origin, setOrigin] = useState('');
  const [categories, setCategories] = useState([]);
  const [cuisines, setCuisines] = useState([]);
  const [mealTypes, setMealTypes] = useState([]);
  const [origins, setOrigins] = useState([]);
  const [total, setTotal] = useState(0);
  const [showFilters, setShowFilters] = useState(false);

  const fetchCategories = async () => {
    try {
      const res = await fetch(`${API}/recipes/categories/list`, { credentials: 'include' });
      if (res.ok) {
        const data = await res.json();
        setCategories(data.categories || []);
        setCuisines(data.cuisines || []);
        setMealTypes(data.meal_types || []);
        setOrigins(data.origins || []);
      }
    } catch (error) {
      console.error('Failed to fetch categories:', error);
    }
  };

  const fetchRecipes = useCallback(async () => {
    setLoading(true);
    try {
      const params = new URLSearchParams();
      if (search) params.append('search', search);
      if (category) params.append('category', category);
      if (cuisine) params.append('cuisine', cuisine);
      if (difficulty) params.append('difficulty', difficulty);
      if (maxTime) params.append('max_time', maxTime);
      if (mealType) params.append('meal_type', mealType);
      if (origin) params.append('origin', origin);

      const res = await fetch(`${API}/recipes?${params.toString()}`, {
        credentials: 'include'
      });
      
      if (res.ok) {
        const data = await res.json();
        setRecipes(data.recipes || []);
        setTotal(data.total || 0);
      }
    } catch (error) {
      console.error('Failed to fetch recipes:', error);
    } finally {
      setLoading(false);
    }
  }, [search, category, cuisine, difficulty, maxTime, mealType, origin]);

  useEffect(() => {
    fetchCategories();
  }, []);

  useEffect(() => {
    const debounce = setTimeout(() => {
      fetchRecipes();
    }, 300);

    return () => clearTimeout(debounce);
  }, [fetchRecipes]);

  const clearFilters = () => {
    setSearch('');
    setCategory('');
    setCuisine('');
    setDifficulty('');
    setMaxTime('');
    setMealType('');
    setOrigin('');
  };

  const hasFilters = search || category || cuisine || difficulty || maxTime || mealType || origin;

  return (
    <Layout>
      <div className="max-w-7xl mx-auto px-4 md:px-8 animate-fade-in">
        {/* Header */}
        <div className="mb-8">
          <h1 
            className="text-3xl md:text-4xl mb-2"
            style={{ fontFamily: 'Playfair Display, serif' }}
            data-testid="recipes-page-title"
          >
            Recipe Library
          </h1>
          <p className="text-muted-foreground">
            Explore {total} delicious recipes from around the world
          </p>
        </div>

        {/* Search and Filters */}
        <div className="mb-6 space-y-4">
          <div className="flex gap-3">
            <div className="relative flex-1">
              <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-muted-foreground" />
              <Input
                type="text"
                placeholder="Search recipes..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                className="pl-10 h-12 rounded-xl"
                data-testid="recipe-search-input"
              />
            </div>
            <Button
              variant="outline"
              size="lg"
              onClick={() => setShowFilters(!showFilters)}
              className={`rounded-xl ${showFilters ? 'bg-[#4A6C47] text-white' : ''}`}
              data-testid="toggle-filters-btn"
            >
              <Filter className="w-5 h-5 mr-2" />
              Filters
            </Button>
          </div>

          {/* Filter Panel */}
          {showFilters && (
            <div className="bg-white rounded-xl p-4 border animate-fade-in" data-testid="filters-panel">
              <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
                <Select value={category} onValueChange={setCategory}>
                  <SelectTrigger data-testid="category-filter">
                    <SelectValue placeholder="Category" />
                  </SelectTrigger>
                  <SelectContent>
                    {categories.map((cat) => (
                      <SelectItem key={cat} value={cat}>{cat}</SelectItem>
                    ))}
                  </SelectContent>
                </Select>

                <Select value={cuisine} onValueChange={setCuisine}>
                  <SelectTrigger data-testid="cuisine-filter">
                    <SelectValue placeholder="Cuisine" />
                  </SelectTrigger>
                  <SelectContent>
                    {cuisines.map((c) => (
                      <SelectItem key={c} value={c}>{c}</SelectItem>
                    ))}
                  </SelectContent>
                </Select>

                <Select value={origin} onValueChange={setOrigin}>
                  <SelectTrigger data-testid="origin-filter">
                    <SelectValue placeholder="Origin" />
                  </SelectTrigger>
                  <SelectContent>
                    {origins.map((o) => (
                      <SelectItem key={o} value={o}>{o}</SelectItem>
                    ))}
                  </SelectContent>
                </Select>

                <Select value={mealType} onValueChange={setMealType}>
                  <SelectTrigger data-testid="meal-type-filter">
                    <SelectValue placeholder="Meal Type" />
                  </SelectTrigger>
                  <SelectContent>
                    {mealTypes.map((m) => (
                      <SelectItem key={m} value={m}>{m}</SelectItem>
                    ))}
                  </SelectContent>
                </Select>

                <Select value={difficulty} onValueChange={setDifficulty}>
                  <SelectTrigger data-testid="difficulty-filter">
                    <SelectValue placeholder="Difficulty" />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="Easy">Easy</SelectItem>
                    <SelectItem value="Medium">Medium</SelectItem>
                    <SelectItem value="Hard">Hard</SelectItem>
                  </SelectContent>
                </Select>

                <Select value={maxTime} onValueChange={setMaxTime}>
                  <SelectTrigger data-testid="time-filter">
                    <SelectValue placeholder="Max Time" />
                  </SelectTrigger>
                  <SelectContent>
                    <SelectItem value="15">15 min</SelectItem>
                    <SelectItem value="30">30 min</SelectItem>
                    <SelectItem value="45">45 min</SelectItem>
                    <SelectItem value="60">1 hour</SelectItem>
                    <SelectItem value="120">2 hours</SelectItem>
                  </SelectContent>
                </Select>
              </div>

              {hasFilters && (
                <div className="mt-4 flex items-center gap-2 flex-wrap">
                  <span className="text-sm text-muted-foreground">Active filters:</span>
                  {search && (
                    <Badge variant="secondary" className="rounded-full">
                      Search: {search}
                      <button onClick={() => setSearch('')} className="ml-1">
                        <X className="w-3 h-3" />
                      </button>
                    </Badge>
                  )}
                  {category && (
                    <Badge variant="secondary" className="rounded-full">
                      {category}
                      <button onClick={() => setCategory('')} className="ml-1">
                        <X className="w-3 h-3" />
                      </button>
                    </Badge>
                  )}
                  {cuisine && (
                    <Badge variant="secondary" className="rounded-full">
                      {cuisine}
                      <button onClick={() => setCuisine('')} className="ml-1">
                        <X className="w-3 h-3" />
                      </button>
                    </Badge>
                  )}
                  {origin && (
                    <Badge variant="secondary" className="rounded-full">
                      <Globe className="w-3 h-3 mr-1" />
                      {origin}
                      <button onClick={() => setOrigin('')} className="ml-1">
                        <X className="w-3 h-3" />
                      </button>
                    </Badge>
                  )}
                  {mealType && (
                    <Badge variant="secondary" className="rounded-full">
                      <UtensilsCrossed className="w-3 h-3 mr-1" />
                      {mealType}
                      <button onClick={() => setMealType('')} className="ml-1">
                        <X className="w-3 h-3" />
                      </button>
                    </Badge>
                  )}
                  <Button
                    variant="ghost"
                    size="sm"
                    onClick={clearFilters}
                    className="text-red-500 hover:text-red-600"
                    data-testid="clear-filters-btn"
                  >
                    Clear all
                  </Button>
                </div>
              )}
            </div>
          )}
        </div>

        {/* Quick Category Chips */}
        <div className="flex gap-2 overflow-x-auto pb-4 mb-6 scrollbar-hide">
          {['breakfast', 'lunch', 'dinner'].map((meal) => (
            <button
              key={meal}
              onClick={() => setMealType(mealType === meal ? '' : meal)}
              className={`filter-chip whitespace-nowrap ${mealType === meal ? 'active' : ''}`}
              data-testid={`quick-filter-meal-${meal}`}
            >
              {meal.charAt(0).toUpperCase() + meal.slice(1)}
            </button>
          ))}
          <div className="w-px bg-gray-200 mx-1" />
          {['chicken', 'pasta', 'vegetarian', 'seafood', 'beef', 'dessert'].map((cat) => (
            <button
              key={cat}
              onClick={() => setCategory(category === cat ? '' : cat)}
              className={`filter-chip whitespace-nowrap ${category === cat ? 'active' : ''}`}
              data-testid={`quick-filter-${cat}`}
            >
              {cat.charAt(0).toUpperCase() + cat.slice(1).replace('-', ' ')}
            </button>
          ))}
        </div>

        {/* Recipe Grid */}
        {loading ? (
          <div className="recipe-grid">
            {[...Array(9)].map((_, i) => (
              <div key={i} className="animate-pulse">
                <div className="h-48 bg-gray-200 rounded-xl mb-3" />
                <div className="h-4 bg-gray-200 rounded w-3/4 mb-2" />
                <div className="h-3 bg-gray-200 rounded w-1/2" />
              </div>
            ))}
          </div>
        ) : recipes.length === 0 ? (
          <div className="text-center py-16" data-testid="no-recipes-message">
            <ChefHat className="w-16 h-16 mx-auto text-muted-foreground mb-4" />
            <h3 className="text-xl font-semibold mb-2">No recipes found</h3>
            <p className="text-muted-foreground mb-4">
              Try adjusting your filters or search term
            </p>
            <Button onClick={clearFilters} variant="outline">
              Clear Filters
            </Button>
          </div>
        ) : (
          <div className="recipe-grid" data-testid="recipe-grid">
            {recipes.map((recipe) => (
              <Link
                key={recipe.recipe_id}
                to={`/recipes/${recipe.recipe_id}`}
                className="recipe-card"
                data-testid={`recipe-card-${recipe.recipe_id}`}
              >
                <div className="bg-white rounded-xl overflow-hidden border border-border/40 h-full">
                  <div className="relative">
                    <img
                      src={recipe.image_url}
                      alt={recipe.title}
                      className="w-full h-48 object-cover"
                      loading="lazy"
                    />
                    <Badge 
                      className="absolute top-3 right-3 bg-white/90 text-foreground"
                    >
                      {recipe.difficulty}
                    </Badge>
                  </div>
                  <div className="p-4">
                    <div className="flex items-center gap-2 mb-2 flex-wrap">
                      <Badge variant="outline" className="text-[#4A6C47] border-[#4A6C47]/30 text-xs">
                        {recipe.category}
                      </Badge>
                      <Badge variant="outline" className="text-xs">
                        {recipe.cuisine}
                      </Badge>
                      {recipe.origin && (
                        <Badge variant="secondary" className="text-xs">
                          <Globe className="w-3 h-3 mr-1" />
                          {recipe.origin}
                        </Badge>
                      )}
                    </div>
                    <h3 
                      className="font-semibold text-lg mb-2 line-clamp-1"
                      style={{ fontFamily: 'Playfair Display, serif' }}
                    >
                      {recipe.title}
                    </h3>
                    <p className="text-sm text-muted-foreground line-clamp-2 mb-3">
                      {recipe.description}
                    </p>
                    <div className="flex items-center gap-4 text-sm text-muted-foreground">
                      <div className="flex items-center gap-1">
                        <Clock className="w-4 h-4" />
                        <span>{recipe.prep_time + recipe.cook_time} min</span>
                      </div>
                      <div className="flex items-center gap-1">
                        <Users className="w-4 h-4" />
                        <span>{recipe.servings} servings</span>
                      </div>
                    </div>
                    {recipe.diet_tags?.length > 0 && (
                      <div className="flex gap-1 mt-3 flex-wrap">
                        {recipe.diet_tags.slice(0, 3).map((tag) => (
                          <Badge key={tag} variant="secondary" className="text-xs">
                            {tag}
                          </Badge>
                        ))}
                      </div>
                    )}
                  </div>
                </div>
              </Link>
            ))}
          </div>
        )}
      </div>
    </Layout>
  );
};

export default RecipeExplorer;
