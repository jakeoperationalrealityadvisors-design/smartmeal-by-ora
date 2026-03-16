import { Link, useLocation } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { 
  Utensils, 
  LayoutDashboard, 
  ChefHat, 
  Calendar, 
  ShoppingCart, 
  Package,
  BookmarkIcon,
  User,
  LogOut,
  Menu,
  X,
  Home
} from 'lucide-react';
import { Button } from './ui/button';
import { Avatar, AvatarFallback, AvatarImage } from './ui/avatar';
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from './ui/dropdown-menu';
import { useState } from 'react';

// Main navigation items for bottom tab bar (mobile-first, thumb-friendly)
const mobileNavItems = [
  { path: '/dashboard', label: 'Home', icon: Home },
  { path: '/recipes', label: 'Recipes', icon: ChefHat },
  { path: '/meal-planner', label: 'Plan', icon: Calendar },
  { path: '/grocery-list', label: 'Grocery', icon: ShoppingCart },
  { path: '/account', label: 'Account', icon: User },
];

// Full navigation for desktop
const desktopNavItems = [
  { path: '/dashboard', label: 'Dashboard', icon: LayoutDashboard },
  { path: '/recipes', label: 'Recipes', icon: ChefHat },
  { path: '/meal-planner', label: 'Meal Plan', icon: Calendar },
  { path: '/grocery-list', label: 'Grocery', icon: ShoppingCart },
  { path: '/pantry', label: 'Pantry', icon: Package },
  { path: '/collections', label: 'Collections', icon: BookmarkIcon },
];

const Layout = ({ children }) => {
  const { user, logout } = useAuth();
  const location = useLocation();
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  return (
    <div className="min-h-screen bg-[#F9F8F6]">
      {/* Desktop Header */}
      <header className="hidden md:block fixed top-0 left-0 right-0 z-50 glass border-b border-white/20">
        <div className="max-w-7xl mx-auto px-6 py-3 flex items-center justify-between">
          <Link to="/dashboard" className="flex items-center gap-2">
            <div className="w-9 h-9 bg-[#4A6C47] rounded-xl flex items-center justify-center">
              <Utensils className="w-5 h-5 text-white" />
            </div>
            <span className="font-semibold text-lg" style={{ fontFamily: 'Playfair Display, serif' }}>
              SmartMeal
            </span>
          </Link>

          <nav className="flex items-center gap-1">
            {desktopNavItems.map((item) => {
              const Icon = item.icon;
              const isActive = location.pathname === item.path;
              return (
                <Link
                  key={item.path}
                  to={item.path}
                  data-testid={`nav-${item.label.toLowerCase().replace(' ', '-')}`}
                  className={`flex items-center gap-2 px-4 py-2 rounded-full text-sm font-medium transition-all ${
                    isActive 
                      ? 'bg-[#4A6C47] text-white' 
                      : 'text-muted-foreground hover:bg-gray-100'
                  }`}
                >
                  <Icon className="w-4 h-4" />
                  <span className="hidden lg:inline">{item.label}</span>
                </Link>
              );
            })}
          </nav>

          <DropdownMenu>
            <DropdownMenuTrigger asChild>
              <Button variant="ghost" className="rounded-full p-1" data-testid="user-menu-trigger">
                <Avatar className="w-8 h-8">
                  <AvatarImage src={user?.picture} alt={user?.name} />
                  <AvatarFallback className="bg-[#4A6C47] text-white text-sm">
                    {user?.name?.charAt(0) || 'U'}
                  </AvatarFallback>
                </Avatar>
              </Button>
            </DropdownMenuTrigger>
            <DropdownMenuContent align="end" className="w-56">
              <div className="px-3 py-2">
                <p className="font-medium">{user?.name}</p>
                <p className="text-sm text-muted-foreground truncate">{user?.email}</p>
              </div>
              <DropdownMenuSeparator />
              <DropdownMenuItem asChild>
                <Link to="/account" className="cursor-pointer" data-testid="account-menu-item">
                  <User className="w-4 h-4 mr-2" />
                  Account Settings
                </Link>
              </DropdownMenuItem>
              <DropdownMenuSeparator />
              <DropdownMenuItem onClick={logout} className="cursor-pointer text-red-600" data-testid="logout-menu-item">
                <LogOut className="w-4 h-4 mr-2" />
                Sign Out
              </DropdownMenuItem>
            </DropdownMenuContent>
          </DropdownMenu>
        </div>
      </header>

      {/* Mobile Header - Simplified for PWA */}
      <header className="md:hidden fixed top-0 left-0 right-0 z-50 bg-white/95 backdrop-blur-sm border-b border-gray-200 safe-area-top">
        <div className="px-4 py-3 flex items-center justify-between">
          <Link to="/dashboard" className="flex items-center gap-2">
            <div className="w-8 h-8 bg-[#4A6C47] rounded-lg flex items-center justify-center">
              <Utensils className="w-4 h-4 text-white" />
            </div>
            <span className="font-semibold" style={{ fontFamily: 'Playfair Display, serif' }}>
              SmartMeal
            </span>
          </Link>
          <Button 
            variant="ghost" 
            size="icon"
            onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
            data-testid="mobile-menu-toggle"
          >
            {mobileMenuOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
          </Button>
        </div>
        
        {/* Mobile Menu Dropdown - Secondary items */}
        {mobileMenuOpen && (
          <div className="absolute top-full left-0 right-0 bg-white border-b shadow-lg py-2 animate-fade-in">
            <Link
              to="/pantry"
              onClick={() => setMobileMenuOpen(false)}
              className={`flex items-center gap-3 px-4 py-3 ${
                location.pathname === '/pantry' ? 'bg-[#4A6C47]/10 text-[#4A6C47]' : 'text-foreground'
              }`}
            >
              <Package className="w-5 h-5" />
              <span>Pantry</span>
            </Link>
            <Link
              to="/collections"
              onClick={() => setMobileMenuOpen(false)}
              className={`flex items-center gap-3 px-4 py-3 ${
                location.pathname === '/collections' ? 'bg-[#4A6C47]/10 text-[#4A6C47]' : 'text-foreground'
              }`}
            >
              <BookmarkIcon className="w-5 h-5" />
              <span>Collections</span>
            </Link>
            <div className="border-t mt-2 pt-2 px-4">
              <Button 
                variant="ghost" 
                className="w-full justify-start text-red-600"
                onClick={() => { logout(); setMobileMenuOpen(false); }}
                data-testid="mobile-logout-btn"
              >
                <LogOut className="w-5 h-5 mr-3" />
                Sign Out
              </Button>
            </div>
          </div>
        )}
      </header>

      {/* Main Content - Adjusted padding for mobile navigation */}
      <main className="pt-16 md:pt-16 pb-28 md:pb-8">
        {children}
      </main>

      {/* Mobile Bottom Navigation - PWA-style thumb-first design */}
      <nav className="md:hidden fixed bottom-0 left-0 right-0 z-50 bg-white border-t border-gray-200 safe-area-bottom">
        <div className="flex items-center justify-around py-2 px-1">
          {mobileNavItems.map((item) => {
            const Icon = item.icon;
            const isActive = location.pathname === item.path;
            return (
              <Link
                key={item.path}
                to={item.path}
                data-testid={`mobile-nav-${item.label.toLowerCase()}`}
                className={`flex flex-col items-center justify-center gap-0.5 min-w-[64px] py-2 px-2 rounded-xl transition-all ${
                  isActive 
                    ? 'text-[#4A6C47] bg-[#4A6C47]/10' 
                    : 'text-gray-500 active:bg-gray-100'
                }`}
              >
                <Icon className={`w-6 h-6 ${isActive ? 'stroke-[2.5]' : ''}`} />
                <span className={`text-[10px] font-medium ${isActive ? 'text-[#4A6C47]' : ''}`}>
                  {item.label}
                </span>
              </Link>
            );
          })}
        </div>
      </nav>
    </div>
  );
};

export default Layout;
