import { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { Button } from '../components/ui/button';
import { ChefHat, Calendar, ShoppingCart, Utensils, ArrowRight, Check, Sparkles } from 'lucide-react';

const Landing = () => {
  const { user, login, loading } = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    if (user && !loading) {
      navigate('/dashboard');
    }
  }, [user, loading, navigate]);

  const features = [
    {
      icon: <ChefHat className="w-6 h-6" />,
      title: "Recipe Library",
      description: "Browse 200+ recipes across cuisines with smart filters and search"
    },
    {
      icon: <Calendar className="w-6 h-6" />,
      title: "Weekly Meal Planning",
      description: "Drag and drop recipes to plan your entire week in minutes"
    },
    {
      icon: <ShoppingCart className="w-6 h-6" />,
      title: "Smart Grocery Lists",
      description: "Auto-generate shopping lists with ingredient aggregation"
    },
    {
      icon: <Sparkles className="w-6 h-6" />,
      title: "SmartShop Integration",
      description: "Push your list to SmartShop for price optimization"
    }
  ];

  const benefits = [
    "Save hours on meal planning each week",
    "Reduce food waste with smart portioning",
    "Never forget an ingredient again",
    "Share meal plans with family",
    "Track your pantry inventory",
    "Get ingredient substitution suggestions"
  ];

  return (
    <div className="min-h-screen bg-[#F9F8F6]">
      {/* Navigation */}
      <nav className="fixed top-0 left-0 right-0 z-50 glass border-b border-white/20">
        <div className="max-w-7xl mx-auto px-4 md:px-8 py-4 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="w-10 h-10 bg-[#4A6C47] rounded-xl flex items-center justify-center">
              <Utensils className="w-5 h-5 text-white" />
            </div>
            <span className="font-semibold text-xl" style={{ fontFamily: 'Playfair Display, serif' }}>
              SmartMeal
            </span>
          </div>
          <Button
            data-testid="nav-login-btn"
            onClick={login}
            className="bg-[#4A6C47] hover:bg-[#3A5538] text-white rounded-full px-6"
          >
            Get Started
          </Button>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="relative pt-32 pb-20 px-4 md:px-8 overflow-hidden">
        <div className="absolute inset-0 z-0">
          <img
            src="https://images.unsplash.com/photo-1543362905-bddfadc3d44f?auto=format&fit=crop&q=80"
            alt="Fresh vegetables"
            className="w-full h-full object-cover opacity-20"
          />
        </div>
        
        <div className="max-w-7xl mx-auto relative z-10">
          <div className="max-w-3xl">
            <h1 
              className="text-4xl md:text-6xl lg:text-7xl tracking-tight leading-tight mb-6"
              style={{ fontFamily: 'Playfair Display, serif' }}
            >
              Plan meals.<br />
              <span className="text-[#4A6C47]">Shop smarter.</span>
            </h1>
            <p className="text-lg md:text-xl text-muted-foreground mb-8 max-w-xl">
              SmartMeal transforms how you plan meals and shop for groceries. 
              Create weekly meal plans and send ingredients directly to SmartShop.
            </p>
            <div className="flex flex-col sm:flex-row gap-4">
              <Button
                data-testid="hero-get-started-btn"
                onClick={login}
                size="lg"
                className="bg-[#4A6C47] hover:bg-[#3A5538] text-white rounded-full px-8 py-6 text-lg"
              >
                Start Planning Free
                <ArrowRight className="w-5 h-5 ml-2" />
              </Button>
              <Button
                data-testid="hero-explore-btn"
                variant="outline"
                size="lg"
                onClick={login}
                className="rounded-full px-8 py-6 text-lg border-2"
              >
                Explore Recipes
              </Button>
            </div>
          </div>
        </div>
      </section>

      {/* Features Grid */}
      <section className="py-20 px-4 md:px-8 bg-white">
        <div className="max-w-7xl mx-auto">
          <div className="text-center mb-16">
            <h2 
              className="text-3xl md:text-4xl mb-4"
              style={{ fontFamily: 'Playfair Display, serif' }}
            >
              Everything you need to plan meals
            </h2>
            <p className="text-muted-foreground text-lg max-w-2xl mx-auto">
              From recipe discovery to grocery shopping, SmartMeal streamlines your entire food planning workflow.
            </p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            {features.map((feature, index) => (
              <div 
                key={index}
                className="p-6 rounded-2xl border border-border/40 hover:border-[#4A6C47]/30 hover:shadow-lg transition-all duration-200"
                data-testid={`feature-card-${index}`}
              >
                <div className="w-12 h-12 bg-[#4A6C47]/10 rounded-xl flex items-center justify-center text-[#4A6C47] mb-4">
                  {feature.icon}
                </div>
                <h3 className="font-semibold text-lg mb-2">{feature.title}</h3>
                <p className="text-muted-foreground text-sm">{feature.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Benefits Section */}
      <section className="py-20 px-4 md:px-8">
        <div className="max-w-7xl mx-auto">
          <div className="grid md:grid-cols-2 gap-12 items-center">
            <div>
              <h2 
                className="text-3xl md:text-4xl mb-6"
                style={{ fontFamily: 'Playfair Display, serif' }}
              >
                Simplify your food life
              </h2>
              <p className="text-muted-foreground text-lg mb-8">
                Join thousands of families who have transformed their meal planning routine with SmartMeal.
              </p>
              <ul className="space-y-4">
                {benefits.map((benefit, index) => (
                  <li key={index} className="flex items-center gap-3">
                    <div className="w-6 h-6 bg-[#4A6C47] rounded-full flex items-center justify-center flex-shrink-0">
                      <Check className="w-4 h-4 text-white" />
                    </div>
                    <span>{benefit}</span>
                  </li>
                ))}
              </ul>
            </div>
            <div className="relative">
              <img
                src="https://images.unsplash.com/photo-1734120582669-21e3cf15c23b?auto=format&fit=crop&q=80"
                alt="Cooking lifestyle"
                className="rounded-2xl shadow-xl w-full"
              />
            </div>
          </div>
        </div>
      </section>

      {/* SmartShop Integration Highlight */}
      <section className="py-20 px-4 md:px-8 bg-[#4A6C47] text-white">
        <div className="max-w-7xl mx-auto text-center">
          <h2 
            className="text-3xl md:text-4xl mb-6"
            style={{ fontFamily: 'Playfair Display, serif' }}
          >
            Powered by SmartShop
          </h2>
          <p className="text-white/80 text-lg max-w-2xl mx-auto mb-8">
            SmartMeal integrates seamlessly with SmartShop to compare prices across stores, 
            optimize your shopping route, and save money on every grocery trip.
          </p>
          <div className="flex flex-wrap justify-center gap-4">
            <div className="bg-white/10 rounded-full px-6 py-3 text-sm">
              Price Comparison
            </div>
            <div className="bg-white/10 rounded-full px-6 py-3 text-sm">
              Store Optimization
            </div>
            <div className="bg-white/10 rounded-full px-6 py-3 text-sm">
              Smart Lists
            </div>
            <div className="bg-white/10 rounded-full px-6 py-3 text-sm">
              Budget Tracking
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="py-20 px-4 md:px-8">
        <div className="max-w-4xl mx-auto text-center">
          <h2 
            className="text-3xl md:text-4xl mb-6"
            style={{ fontFamily: 'Playfair Display, serif' }}
          >
            Ready to transform your meal planning?
          </h2>
          <p className="text-muted-foreground text-lg mb-8">
            Start planning your meals today. It's free to get started.
          </p>
          <Button
            data-testid="cta-get-started-btn"
            onClick={login}
            size="lg"
            className="bg-[#4A6C47] hover:bg-[#3A5538] text-white rounded-full px-10 py-6 text-lg"
          >
            Get Started — It's Free
            <ArrowRight className="w-5 h-5 ml-2" />
          </Button>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-12 px-4 md:px-8 border-t">
        <div className="max-w-7xl mx-auto">
          <div className="flex flex-col md:flex-row items-center justify-between gap-4">
            <div className="flex items-center gap-2">
              <div className="w-8 h-8 bg-[#4A6C47] rounded-lg flex items-center justify-center">
                <Utensils className="w-4 h-4 text-white" />
              </div>
              <span className="font-semibold" style={{ fontFamily: 'Playfair Display, serif' }}>
                SmartMeal
              </span>
            </div>
            <p className="text-sm text-muted-foreground">
              Part of the SmartShop Ecosystem
            </p>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default Landing;
