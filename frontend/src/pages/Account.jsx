import Layout from '../components/Layout';
import { useAuth } from '../context/AuthContext';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Badge } from '../components/ui/badge';
import { Avatar, AvatarFallback, AvatarImage } from '../components/ui/avatar';
import { Separator } from '../components/ui/separator';
import { User, Mail, Home, LogOut, Crown, Check } from 'lucide-react';

const Account = () => {
  const { user, household, logout } = useAuth();

  const freePlanFeatures = [
    'Browse recipes',
    'Create grocery lists',
    'Push to SmartShop',
    'Basic meal planning'
  ];

  const premiumFeatures = [
    'Unlimited meal plans',
    'Pantry tracking',
    'Budget meal planning',
    'Family sharing',
    'Advanced filtering',
    'Recipe collections'
  ];

  return (
    <Layout>
      <div className="max-w-2xl mx-auto px-4 md:px-8 animate-fade-in pb-mobile-nav">
        {/* Header */}
        <div className="mb-8">
          <h1 
            className="text-3xl md:text-4xl mb-2"
            style={{ fontFamily: 'Playfair Display, serif' }}
            data-testid="account-title"
          >
            Account Settings
          </h1>
          <p className="text-muted-foreground">
            Manage your profile and subscription
          </p>
        </div>

        {/* Profile Card */}
        <Card className="mb-6" data-testid="profile-card">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <User className="w-5 h-5" />
              Profile
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-6">
            <div className="flex items-center gap-4">
              <Avatar className="w-16 h-16">
                <AvatarImage src={user?.picture} alt={user?.name} />
                <AvatarFallback className="bg-[#4A6C47] text-white text-xl">
                  {user?.name?.charAt(0) || 'U'}
                </AvatarFallback>
              </Avatar>
              <div>
                <h3 className="text-lg font-semibold">{user?.name || 'User'}</h3>
                <div className="flex items-center gap-2 text-muted-foreground">
                  <Mail className="w-4 h-4" />
                  <span className="text-sm">{user?.email}</span>
                </div>
              </div>
            </div>

            <Separator />

            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Home className="w-5 h-5 text-muted-foreground" />
                <span>Household</span>
              </div>
              <span className="text-muted-foreground">
                {household?.name || 'Not set up'}
              </span>
            </div>
          </CardContent>
        </Card>

        {/* Subscription Card */}
        <Card className="mb-6" data-testid="subscription-card">
          <CardHeader>
            <CardTitle className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Crown className="w-5 h-5" />
                Subscription
              </div>
              <Badge className="bg-[#4A6C47]">
                {user?.subscription_status === 'premium' ? 'Premium' : 'Free'}
              </Badge>
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="grid md:grid-cols-2 gap-6">
              {/* Free Plan */}
              <div className={`p-4 rounded-xl border-2 ${user?.subscription_status !== 'premium' ? 'border-[#4A6C47] bg-[#4A6C47]/5' : 'border-gray-200'}`}>
                <h4 className="font-semibold mb-1">Free Plan</h4>
                <p className="text-sm text-muted-foreground mb-4">Get started with basics</p>
                <ul className="space-y-2">
                  {freePlanFeatures.map((feature, i) => (
                    <li key={i} className="flex items-center gap-2 text-sm">
                      <Check className="w-4 h-4 text-[#4A6C47]" />
                      {feature}
                    </li>
                  ))}
                </ul>
              </div>

              {/* Premium Plan */}
              <div className={`p-4 rounded-xl border-2 ${user?.subscription_status === 'premium' ? 'border-[#E67E22] bg-[#E67E22]/5' : 'border-gray-200'}`}>
                <div className="flex items-center justify-between mb-1">
                  <h4 className="font-semibold">Premium</h4>
                  <Badge variant="outline" className="text-[#E67E22] border-[#E67E22]">
                    $9.99/mo
                  </Badge>
                </div>
                <p className="text-sm text-muted-foreground mb-4">Full meal planning power</p>
                <ul className="space-y-2">
                  {premiumFeatures.map((feature, i) => (
                    <li key={i} className="flex items-center gap-2 text-sm">
                      <Check className="w-4 h-4 text-[#E67E22]" />
                      {feature}
                    </li>
                  ))}
                </ul>
                {user?.subscription_status !== 'premium' && (
                  <Button 
                    className="w-full mt-4 bg-[#E67E22] hover:bg-[#D35400]"
                    data-testid="upgrade-btn"
                  >
                    Upgrade to Premium
                  </Button>
                )}
              </div>
            </div>
          </CardContent>
        </Card>

        {/* SmartShop Integration */}
        <Card className="mb-6" data-testid="smartshop-card">
          <CardHeader>
            <CardTitle>SmartShop Integration</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-3">
                <div className="w-10 h-10 bg-[#E67E22]/10 rounded-full flex items-center justify-center">
                  🛒
                </div>
                <div>
                  <p className="font-medium">Connected to SmartShop</p>
                  <p className="text-sm text-muted-foreground">
                    Push grocery lists for price optimization
                  </p>
                </div>
              </div>
              <Badge variant="outline" className="text-green-600 border-green-600">
                Active
              </Badge>
            </div>
          </CardContent>
        </Card>

        {/* Sign Out */}
        <Card data-testid="signout-card">
          <CardContent className="py-4">
            <Button 
              variant="outline" 
              className="w-full text-red-600 border-red-200 hover:bg-red-50"
              onClick={logout}
              data-testid="signout-btn"
            >
              <LogOut className="w-4 h-4 mr-2" />
              Sign Out
            </Button>
          </CardContent>
        </Card>
      </div>
    </Layout>
  );
};

export default Account;
