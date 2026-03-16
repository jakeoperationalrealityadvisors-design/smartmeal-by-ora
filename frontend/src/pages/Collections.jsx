import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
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
import { Plus, BookmarkIcon, Clock, Loader2 } from 'lucide-react';
import { toast } from 'sonner';

const API = process.env.REACT_APP_BACKEND_URL + '/api';

const Collections = () => {
  const [collections, setCollections] = useState([]);
  const [loading, setLoading] = useState(true);
  const [dialogOpen, setDialogOpen] = useState(false);
  const [creating, setCreating] = useState(false);
  const [newCollectionName, setNewCollectionName] = useState('');

  useEffect(() => {
    fetchCollections();
  }, []);

  const fetchCollections = async () => {
    try {
      const res = await fetch(`${API}/collections`, { credentials: 'include' });
      if (res.ok) {
        const data = await res.json();
        setCollections(data.collections || []);
      }
    } catch (error) {
      console.error('Failed to fetch collections:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateCollection = async () => {
    if (!newCollectionName.trim()) {
      toast.error('Please enter a collection name');
      return;
    }

    setCreating(true);
    try {
      const res = await fetch(`${API}/collections`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        credentials: 'include',
        body: JSON.stringify({ title: newCollectionName })
      });

      if (res.ok) {
        toast.success('Collection created!');
        setDialogOpen(false);
        setNewCollectionName('');
        await fetchCollections();
      }
    } catch (error) {
      console.error('Failed to create collection:', error);
      toast.error('Failed to create collection');
    } finally {
      setCreating(false);
    }
  };

  const defaultCollections = [
    { title: 'Quick Meals', icon: '⚡', description: 'Recipes under 30 minutes' },
    { title: 'Family Favorites', icon: '👨‍👩‍👧‍👦', description: 'Kid-approved meals' },
    { title: 'Budget Meals', icon: '💰', description: 'Affordable recipes' },
    { title: 'Healthy Eating', icon: '🥗', description: 'Nutritious options' },
  ];

  return (
    <Layout>
      <div className="max-w-4xl mx-auto px-4 md:px-8 animate-fade-in pb-mobile-nav">
        {/* Header */}
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6">
          <div>
            <h1 
              className="text-3xl md:text-4xl mb-2"
              style={{ fontFamily: 'Playfair Display, serif' }}
              data-testid="collections-title"
            >
              My Collections
            </h1>
            <p className="text-muted-foreground">
              Organize your favorite recipes into collections
            </p>
          </div>
          <Dialog open={dialogOpen} onOpenChange={setDialogOpen}>
            <DialogTrigger asChild>
              <Button className="bg-[#4A6C47] hover:bg-[#3A5538]" data-testid="create-collection-btn">
                <Plus className="w-4 h-4 mr-2" />
                New Collection
              </Button>
            </DialogTrigger>
            <DialogContent>
              <DialogHeader>
                <DialogTitle>Create Collection</DialogTitle>
              </DialogHeader>
              <div className="space-y-4 py-4">
                <div>
                  <label className="text-sm font-medium mb-2 block">Collection Name</label>
                  <Input
                    placeholder="e.g., Weeknight Dinners, Party Foods..."
                    value={newCollectionName}
                    onChange={(e) => setNewCollectionName(e.target.value)}
                    data-testid="collection-name-input"
                  />
                </div>
                <Button 
                  onClick={handleCreateCollection} 
                  disabled={creating}
                  className="w-full bg-[#4A6C47] hover:bg-[#3A5538]"
                  data-testid="confirm-create-collection-btn"
                >
                  {creating ? (
                    <Loader2 className="w-4 h-4 mr-2 animate-spin" />
                  ) : (
                    <Plus className="w-4 h-4 mr-2" />
                  )}
                  Create Collection
                </Button>
              </div>
            </DialogContent>
          </Dialog>
        </div>

        {/* Collections Grid */}
        {loading ? (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {[...Array(4)].map((_, i) => (
              <div key={i} className="animate-pulse h-32 bg-gray-100 rounded-xl" />
            ))}
          </div>
        ) : collections.length === 0 ? (
          <div>
            {/* Empty State with Suggestions */}
            <Card className="mb-8" data-testid="empty-collections">
              <CardContent className="py-12 text-center">
                <BookmarkIcon className="w-16 h-16 mx-auto text-muted-foreground mb-4" />
                <h3 className="text-xl font-semibold mb-2">No collections yet</h3>
                <p className="text-muted-foreground mb-4">
                  Create collections to organize your favorite recipes
                </p>
                <Button
                  onClick={() => setDialogOpen(true)}
                  className="bg-[#4A6C47] hover:bg-[#3A5538]"
                >
                  <Plus className="w-4 h-4 mr-2" />
                  Create Your First Collection
                </Button>
              </CardContent>
            </Card>

            {/* Suggested Collections */}
            <h3 className="text-lg font-semibold mb-4">Suggested Collections</h3>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {defaultCollections.map((collection, index) => (
                <Card 
                  key={index}
                  className="cursor-pointer hover:shadow-md transition-shadow"
                  onClick={() => {
                    setNewCollectionName(collection.title);
                    setDialogOpen(true);
                  }}
                  data-testid={`suggested-collection-${index}`}
                >
                  <CardContent className="flex items-center gap-4 py-6">
                    <div className="w-12 h-12 bg-[#F9F8F6] rounded-xl flex items-center justify-center text-2xl">
                      {collection.icon}
                    </div>
                    <div>
                      <h4 className="font-semibold">{collection.title}</h4>
                      <p className="text-sm text-muted-foreground">{collection.description}</p>
                    </div>
                    <Plus className="w-5 h-5 text-muted-foreground ml-auto" />
                  </CardContent>
                </Card>
              ))}
            </div>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4" data-testid="collections-grid">
            {collections.map((collection) => (
              <Link 
                key={collection.collection_id} 
                to={`/recipes`}
                data-testid={`collection-${collection.collection_id}`}
              >
                <Card className="h-full hover:shadow-md transition-shadow cursor-pointer">
                  <CardContent className="py-6">
                    <div className="flex items-start justify-between mb-4">
                      <div className="w-12 h-12 bg-[#4A6C47]/10 rounded-xl flex items-center justify-center">
                        <BookmarkIcon className="w-6 h-6 text-[#4A6C47]" />
                      </div>
                      <Badge variant="secondary">
                        {collection.recipe_ids?.length || 0} recipes
                      </Badge>
                    </div>
                    <h3 
                      className="font-semibold text-lg mb-1"
                      style={{ fontFamily: 'Playfair Display, serif' }}
                    >
                      {collection.title}
                    </h3>
                    <div className="flex items-center gap-2 text-sm text-muted-foreground">
                      <Clock className="w-4 h-4" />
                      <span>Updated recently</span>
                    </div>
                  </CardContent>
                </Card>
              </Link>
            ))}
            
            {/* Add New Collection Card */}
            <Card 
              className="border-dashed cursor-pointer hover:border-[#4A6C47] transition-colors"
              onClick={() => setDialogOpen(true)}
              data-testid="add-collection-card"
            >
              <CardContent className="flex flex-col items-center justify-center py-12 text-muted-foreground">
                <Plus className="w-8 h-8 mb-2" />
                <span>Add Collection</span>
              </CardContent>
            </Card>
          </div>
        )}
      </div>
    </Layout>
  );
};

export default Collections;
