import { useState, useEffect } from 'react';
import Layout from '../components/Layout';
import { Button } from '../components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Checkbox } from '../components/ui/checkbox';
import { Badge } from '../components/ui/badge';
import { 
  ShoppingCart, 
  RefreshCw, 
  Loader2,
  Check,
  ChevronDown,
  ChevronUp,
  Package
} from 'lucide-react';
import { toast } from 'sonner';
import { format, startOfWeek } from 'date-fns';

const API = process.env.REACT_APP_BACKEND_URL + '/api';

const GroceryList = () => {
  const [groceryList, setGroceryList] = useState(null);
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);
  const [pushingToSmartShop, setPushingToSmartShop] = useState(false);
  const [expandedSections, setExpandedSections] = useState({});

  const currentWeekStart = format(
    startOfWeek(new Date(), { weekStartsOn: 0 }),
    'yyyy-MM-dd'
  );

  useEffect(() => {
    fetchGroceryList();
  }, []);

  const fetchGroceryList = async () => {
    setLoading(true);
    try {
      const res = await fetch(`${API}/grocery-lists?week_start=${currentWeekStart}`, {
        credentials: 'include'
      });
      
      if (res.ok) {
        const data = await res.json();
        setGroceryList(data);
        
        // Expand all sections by default
        if (data?.items) {
          const sections = [...new Set(data.items.map(item => item.section))];
          const expanded = {};
          sections.forEach(s => expanded[s] = true);
          setExpandedSections(expanded);
        }
      }
    } catch (error) {
      console.error('Failed to fetch grocery list:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleGenerateList = async () => {
    setGenerating(true);
    try {
      const res = await fetch(`${API}/grocery-lists/generate?week_start=${currentWeekStart}`, {
        method: 'POST',
        credentials: 'include'
      });

      if (res.ok) {
        const data = await res.json();
        toast.success(`Generated ${data.items?.length || 0} items!`);
        await fetchGroceryList();
      }
    } catch (error) {
      console.error('Failed to generate grocery list:', error);
      toast.error('Failed to generate grocery list');
    } finally {
      setGenerating(false);
    }
  };

  const handleToggleItem = async (itemId, checked) => {
    try {
      await fetch(`${API}/grocery-lists/items/${itemId}?checked=${checked}`, {
        method: 'PATCH',
        credentials: 'include'
      });

      setGroceryList(prev => ({
        ...prev,
        items: prev.items.map(item => 
          item.item_id === itemId ? { ...item, checked } : item
        )
      }));
    } catch (error) {
      console.error('Failed to toggle item:', error);
    }
  };

  const handlePushToSmartShop = async () => {
    if (!groceryList?.items?.length) return;
    
    setPushingToSmartShop(true);
    try {
      const items = groceryList.items
        .filter(item => !item.checked)
        .map(item => ({
          name: item.ingredient_name,
          quantity: item.quantity,
          unit: item.unit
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
      }
    } catch (error) {
      console.error('Failed to push to SmartShop:', error);
      toast.error('Failed to send to SmartShop');
    } finally {
      setPushingToSmartShop(false);
    }
  };

  const toggleSection = (section) => {
    setExpandedSections(prev => ({
      ...prev,
      [section]: !prev[section]
    }));
  };

  // Group items by section
  const groupedItems = groceryList?.items?.reduce((acc, item) => {
    const section = item.section || 'other';
    if (!acc[section]) acc[section] = [];
    acc[section].push(item);
    return acc;
  }, {}) || {};

  const sectionOrder = ['produce', 'meat', 'dairy', 'bakery', 'pantry', 'frozen', 'beverages', 'other'];
  const sortedSections = Object.keys(groupedItems).sort((a, b) => {
    const aIndex = sectionOrder.indexOf(a);
    const bIndex = sectionOrder.indexOf(b);
    return (aIndex === -1 ? 999 : aIndex) - (bIndex === -1 ? 999 : bIndex);
  });

  const totalItems = groceryList?.items?.length || 0;
  const checkedItems = groceryList?.items?.filter(item => item.checked).length || 0;

  const sectionIcons = {
    produce: '🥬',
    meat: '🥩',
    dairy: '🧀',
    bakery: '🍞',
    pantry: '🥫',
    frozen: '🧊',
    beverages: '🥤',
    other: '📦'
  };

  return (
    <Layout>
      <div className="max-w-3xl mx-auto px-4 md:px-8 animate-fade-in pb-mobile-nav">
        {/* Header */}
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6">
          <div>
            <h1 
              className="text-3xl md:text-4xl mb-2"
              style={{ fontFamily: 'Playfair Display, serif' }}
              data-testid="grocery-list-title"
            >
              Grocery List
            </h1>
            <p className="text-muted-foreground">
              Week of {format(new Date(currentWeekStart), 'MMM d, yyyy')}
            </p>
          </div>
          <div className="flex gap-2">
            <Button 
              variant="outline" 
              onClick={handleGenerateList}
              disabled={generating}
              data-testid="regenerate-list-btn"
            >
              {generating ? (
                <Loader2 className="w-4 h-4 mr-2 animate-spin" />
              ) : (
                <RefreshCw className="w-4 h-4 mr-2" />
              )}
              Regenerate
            </Button>
            <Button
              onClick={handlePushToSmartShop}
              disabled={pushingToSmartShop || !groceryList?.items?.length}
              className="smartshop-btn text-white border-0"
              data-testid="push-to-smartshop-btn"
            >
              {pushingToSmartShop ? (
                <Loader2 className="w-4 h-4 mr-2 animate-spin" />
              ) : (
                <ShoppingCart className="w-4 h-4 mr-2" />
              )}
              Send to SmartShop
            </Button>
          </div>
        </div>

        {/* Progress */}
        {totalItems > 0 && (
          <Card className="mb-6" data-testid="progress-card">
            <CardContent className="py-4">
              <div className="flex items-center justify-between mb-2">
                <span className="text-sm font-medium">Shopping Progress</span>
                <span className="text-sm text-muted-foreground">
                  {checkedItems} of {totalItems} items
                </span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div 
                  className="bg-[#4A6C47] h-2 rounded-full transition-all duration-300"
                  style={{ width: `${(checkedItems / totalItems) * 100}%` }}
                />
              </div>
            </CardContent>
          </Card>
        )}

        {/* Grocery List */}
        {loading ? (
          <div className="space-y-4">
            {[...Array(3)].map((_, i) => (
              <div key={i} className="animate-pulse">
                <div className="h-12 bg-gray-200 rounded mb-2" />
                <div className="h-20 bg-gray-100 rounded" />
              </div>
            ))}
          </div>
        ) : !groceryList?.items?.length ? (
          <Card data-testid="empty-grocery-list">
            <CardContent className="py-12 text-center">
              <Package className="w-16 h-16 mx-auto text-muted-foreground mb-4" />
              <h3 className="text-xl font-semibold mb-2">No grocery list yet</h3>
              <p className="text-muted-foreground mb-4">
                Add recipes to your meal plan, then generate your grocery list.
              </p>
              <Button
                onClick={handleGenerateList}
                disabled={generating}
                className="bg-[#4A6C47] hover:bg-[#3A5538]"
              >
                Generate Grocery List
              </Button>
            </CardContent>
          </Card>
        ) : (
          <div className="space-y-4" data-testid="grocery-sections">
            {sortedSections.map((section) => {
              const items = groupedItems[section];
              const sectionChecked = items.filter(i => i.checked).length;
              const isExpanded = expandedSections[section];

              return (
                <Card key={section} data-testid={`section-${section}`}>
                  <CardHeader 
                    className="py-3 cursor-pointer"
                    onClick={() => toggleSection(section)}
                  >
                    <CardTitle className="flex items-center justify-between text-base">
                      <div className="flex items-center gap-2">
                        <span>{sectionIcons[section] || '📦'}</span>
                        <span className="capitalize">{section}</span>
                        <Badge variant="secondary" className="ml-2">
                          {sectionChecked}/{items.length}
                        </Badge>
                      </div>
                      {isExpanded ? (
                        <ChevronUp className="w-5 h-5 text-muted-foreground" />
                      ) : (
                        <ChevronDown className="w-5 h-5 text-muted-foreground" />
                      )}
                    </CardTitle>
                  </CardHeader>
                  
                  {isExpanded && (
                    <CardContent className="pt-0">
                      <ul className="space-y-1">
                        {items.map((item) => (
                          <li 
                            key={item.item_id}
                            className={`flex items-center gap-3 p-3 rounded-lg transition-colors ${
                              item.checked ? 'bg-gray-50' : 'hover:bg-gray-50'
                            }`}
                            data-testid={`grocery-item-${item.item_id}`}
                          >
                            <Checkbox
                              checked={item.checked}
                              onCheckedChange={(checked) => handleToggleItem(item.item_id, checked)}
                              data-testid={`checkbox-${item.item_id}`}
                            />
                            <span className={`flex-1 ${item.checked ? 'line-through text-muted-foreground' : ''}`}>
                              {item.ingredient_name}
                            </span>
                            <span className="text-sm text-muted-foreground whitespace-nowrap">
                              {item.quantity} {item.unit}
                            </span>
                            {item.checked && (
                              <Check className="w-4 h-4 text-[#4A6C47]" />
                            )}
                          </li>
                        ))}
                      </ul>
                    </CardContent>
                  )}
                </Card>
              );
            })}
          </div>
        )}
      </div>
    </Layout>
  );
};

export default GroceryList;
