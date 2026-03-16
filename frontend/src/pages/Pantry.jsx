import { useState, useEffect } from 'react';
import Layout from '../components/Layout';
import { Button } from '../components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Input } from '../components/ui/input';
import { Badge } from '../components/ui/badge';
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '../components/ui/dialog';
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from '../components/ui/select';
import { Plus, Trash2, Package, Search, Loader2 } from 'lucide-react';
import { toast } from 'sonner';

const API = process.env.REACT_APP_BACKEND_URL + '/api';

const Pantry = () => {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [dialogOpen, setDialogOpen] = useState(false);
  const [adding, setAdding] = useState(false);
  const [newItem, setNewItem] = useState({
    ingredient_name: '',
    quantity: 1,
    unit: 'piece'
  });

  useEffect(() => {
    fetchPantryItems();
  }, []);

  const fetchPantryItems = async () => {
    try {
      const res = await fetch(`${API}/pantry`, { credentials: 'include' });
      if (res.ok) {
        const data = await res.json();
        setItems(data.items || []);
      }
    } catch (error) {
      console.error('Failed to fetch pantry:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleAddItem = async () => {
    if (!newItem.ingredient_name.trim()) {
      toast.error('Please enter an ingredient name');
      return;
    }

    setAdding(true);
    try {
      const res = await fetch(`${API}/pantry`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        credentials: 'include',
        body: JSON.stringify(newItem)
      });

      if (res.ok) {
        toast.success('Item added to pantry!');
        setDialogOpen(false);
        setNewItem({ ingredient_name: '', quantity: 1, unit: 'piece' });
        await fetchPantryItems();
      }
    } catch (error) {
      console.error('Failed to add item:', error);
      toast.error('Failed to add item');
    } finally {
      setAdding(false);
    }
  };

  const handleRemoveItem = async (pantryId) => {
    try {
      const res = await fetch(`${API}/pantry/${pantryId}`, {
        method: 'DELETE',
        credentials: 'include'
      });

      if (res.ok) {
        setItems(prev => prev.filter(item => item.pantry_id !== pantryId));
        toast.success('Item removed');
      }
    } catch (error) {
      console.error('Failed to remove item:', error);
      toast.error('Failed to remove item');
    }
  };

  const filteredItems = items.filter(item =>
    item.ingredient_name.toLowerCase().includes(search.toLowerCase())
  );

  const commonUnits = [
    'piece', 'pieces', 'cups', 'tablespoons', 'teaspoons',
    'oz', 'lbs', 'grams', 'kg', 'liters', 'ml',
    'cans', 'bottles', 'packages', 'bunches'
  ];

  return (
    <Layout>
      <div className="max-w-3xl mx-auto px-4 md:px-8 animate-fade-in pb-mobile-nav">
        {/* Header */}
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6">
          <div>
            <h1 
              className="text-3xl md:text-4xl mb-2"
              style={{ fontFamily: 'Playfair Display, serif' }}
              data-testid="pantry-title"
            >
              My Pantry
            </h1>
            <p className="text-muted-foreground">
              Track items you already have at home
            </p>
          </div>
          <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
            <DialogTrigger asChild>
              <Button className="bg-[#4A6C47] hover:bg-[#3A5538]" data-testid="add-pantry-item-btn">
                <Plus className="w-4 h-4 mr-2" />
                Add Item
              </Button>
            </DialogTrigger>
            <DialogContent>
              <DialogHeader>
                <DialogTitle>Add Pantry Item</DialogTitle>
              </DialogHeader>
              <div className="space-y-4 py-4">
                <div>
                  <label className="text-sm font-medium mb-2 block">Ingredient Name</label>
                  <Input
                    placeholder="e.g., Rice, Olive Oil, Garlic..."
                    value={newItem.ingredient_name}
                    onChange={(e) => setNewItem(prev => ({ ...prev, ingredient_name: e.target.value }))}
                    data-testid="pantry-ingredient-input"
                  />
                </div>
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <label className="text-sm font-medium mb-2 block">Quantity</label>
                    <Input
                      type="number"
                      min="0"
                      step="0.5"
                      value={newItem.quantity}
                      onChange={(e) => setNewItem(prev => ({ ...prev, quantity: parseFloat(e.target.value) || 0 }))}
                      data-testid="pantry-quantity-input"
                    />
                  </div>
                  <div>
                    <label className="text-sm font-medium mb-2 block">Unit</label>
                    <Select 
                      value={newItem.unit} 
                      onValueChange={(val) => setNewItem(prev => ({ ...prev, unit: val }))}
                    >
                      <SelectTrigger data-testid="pantry-unit-select">
                        <SelectValue />
                      </SelectTrigger>
                      <SelectContent>
                        {commonUnits.map((unit) => (
                          <SelectItem key={unit} value={unit}>{unit}</SelectItem>
                        ))}
                      </SelectContent>
                    </Select>
                  </div>
                </div>
                <Button 
                  onClick={handleAddItem} 
                  disabled={adding}
                  className="w-full bg-[#4A6C47] hover:bg-[#3A5538]"
                  data-testid="confirm-add-pantry-btn"
                >
                  {adding ? (
                    <Loader2 className="w-4 h-4 mr-2 animate-spin" />
                  ) : (
                    <Plus className="w-4 h-4 mr-2" />
                  )}
                  Add to Pantry
                </Button>
              </div>
            </DialogContent>
          </Dialog>
        </div>

        {/* Search */}
        <div className="relative mb-6">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-muted-foreground" />
          <Input
            type="text"
            placeholder="Search pantry items..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="pl-10 h-12 rounded-xl"
            data-testid="pantry-search-input"
          />
        </div>

        {/* Info Card */}
        <Card className="mb-6 bg-[#4A6C47]/5 border-[#4A6C47]/20" data-testid="pantry-info-card">
          <CardContent className="py-4">
            <div className="flex items-start gap-3">
              <div className="w-8 h-8 bg-[#4A6C47]/20 rounded-full flex items-center justify-center flex-shrink-0">
                💡
              </div>
              <p className="text-sm text-muted-foreground">
                Items in your pantry will be automatically excluded from your grocery list. 
                Keep your pantry updated to avoid buying duplicates!
              </p>
            </div>
          </CardContent>
        </Card>

        {/* Pantry Items */}
        {loading ? (
          <div className="space-y-3">
            {[...Array(5)].map((_, i) => (
              <div key={i} className="animate-pulse h-16 bg-gray-100 rounded-xl" />
            ))}
          </div>
        ) : filteredItems.length === 0 ? (
          <Card data-testid="empty-pantry">
            <CardContent className="py-12 text-center">
              <Package className="w-16 h-16 mx-auto text-muted-foreground mb-4" />
              <h3 className="text-xl font-semibold mb-2">
                {search ? 'No items found' : 'Your pantry is empty'}
              </h3>
              <p className="text-muted-foreground mb-4">
                {search 
                  ? 'Try a different search term'
                  : 'Add items you already have at home to optimize your grocery list.'
                }
              </p>
              {!search && (
                <Button
                  onClick={() => setDialogOpen(true)}
                  className="bg-[#4A6C47] hover:bg-[#3A5538]"
                >
                  <Plus className="w-4 h-4 mr-2" />
                  Add Your First Item
                </Button>
              )}
            </CardContent>
          </Card>
        ) : (
          <Card data-testid="pantry-items-list">
            <CardHeader>
              <CardTitle className="flex items-center justify-between">
                <span>Pantry Items</span>
                <Badge variant="secondary">{filteredItems.length} items</Badge>
              </CardTitle>
            </CardHeader>
            <CardContent>
              <ul className="space-y-2">
                {filteredItems.map((item) => (
                  <li 
                    key={item.pantry_id}
                    className="flex items-center justify-between p-3 bg-[#F9F8F6] rounded-lg group"
                    data-testid={`pantry-item-${item.pantry_id}`}
                  >
                    <div className="flex items-center gap-3">
                      <div className="w-8 h-8 bg-white rounded-full flex items-center justify-center border">
                        🥫
                      </div>
                      <span className="font-medium">{item.ingredient_name}</span>
                    </div>
                    <div className="flex items-center gap-3">
                      <span className="text-sm text-muted-foreground">
                        {item.quantity} {item.unit}
                      </span>
                      <Button
                        variant="ghost"
                        size="icon"
                        className="h-8 w-8 opacity-0 group-hover:opacity-100 transition-opacity"
                        onClick={() => handleRemoveItem(item.pantry_id)}
                        data-testid={`remove-pantry-${item.pantry_id}`}
                      >
                        <Trash2 className="w-4 h-4 text-red-500" />
                      </Button>
                    </div>
                  </li>
                ))}
              </ul>
            </CardContent>
          </Card>
        )}

        {/* Quick Add Common Items */}
        {!loading && items.length < 10 && (
          <Card className="mt-6" data-testid="quick-add-section">
            <CardHeader>
              <CardTitle className="text-base">Quick Add Common Items</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="flex flex-wrap gap-2">
                {['Salt', 'Pepper', 'Olive Oil', 'Garlic', 'Onions', 'Rice', 'Pasta', 'Flour', 'Sugar', 'Butter'].map((item) => {
                  const exists = items.some(i => i.ingredient_name.toLowerCase() === item.toLowerCase());
                  if (exists) return null;
                  return (
                    <Button
                      key={item}
                      variant="outline"
                      size="sm"
                      className="rounded-full"
                      onClick={() => {
                        setNewItem({ ingredient_name: item, quantity: 1, unit: 'piece' });
                        setDialogOpen(true);
                      }}
                      data-testid={`quick-add-${item.toLowerCase()}`}
                    >
                      <Plus className="w-3 h-3 mr-1" />
                      {item}
                    </Button>
                  );
                })}
              </div>
            </CardContent>
          </Card>
        )}
      </div>
    </Layout>
  );
};

export default Pantry;
