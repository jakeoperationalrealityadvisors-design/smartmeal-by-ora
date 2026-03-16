import { BrowserRouter, Routes, Route, useLocation, Navigate } from "react-router-dom";
import { Toaster } from "./components/ui/sonner";
import { AuthProvider, useAuth } from "./context/AuthContext";

// Pages
import Landing from "./pages/Landing";
import Dashboard from "./pages/Dashboard";
import RecipeExplorer from "./pages/RecipeExplorer";
import RecipeDetail from "./pages/RecipeDetail";
import CookMode from "./pages/CookMode";
import MealPlanner from "./pages/MealPlanner";
import GroceryList from "./pages/GroceryList";
import Pantry from "./pages/Pantry";
import Collections from "./pages/Collections";
import Account from "./pages/Account";
import SharedMealPlan from "./pages/SharedMealPlan";
import AuthCallback from "./pages/AuthCallback";

import "./App.css";

// REMINDER: DO NOT HARDCODE THE URL, OR ADD ANY FALLBACKS OR REDIRECT URLS, THIS BREAKS THE AUTH

// Protected Route wrapper
const ProtectedRoute = ({ children }) => {
  const { user, loading } = useAuth();
  const location = useLocation();

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-[#F9F8F6]">
        <div className="animate-pulse text-center">
          <div className="w-16 h-16 bg-[#4A6C47] rounded-full mx-auto mb-4 flex items-center justify-center">
            <span className="text-white text-2xl">🍽️</span>
          </div>
          <p className="text-muted-foreground">Loading SmartMeal...</p>
        </div>
      </div>
    );
  }

  if (!user) {
    return <Navigate to="/" state={{ from: location }} replace />;
  }

  return children;
};

// App Router with session_id detection
function AppRouter() {
  const location = useLocation();

  // Check URL fragment for session_id BEFORE rendering routes
  // This synchronous check prevents race conditions
  if (location.hash?.includes('session_id=')) {
    return <AuthCallback />;
  }

  return (
    <Routes>
      <Route path="/" element={<Landing />} />
      <Route path="/auth/callback" element={<AuthCallback />} />
      <Route path="/shared/meal-plan/:shareId" element={<SharedMealPlan />} />
      
      {/* Protected Routes */}
      <Route path="/dashboard" element={
        <ProtectedRoute><Dashboard /></ProtectedRoute>
      } />
      <Route path="/recipes" element={
        <ProtectedRoute><RecipeExplorer /></ProtectedRoute>
      } />
      <Route path="/recipes/:recipeId" element={
        <ProtectedRoute><RecipeDetail /></ProtectedRoute>
      } />
      <Route path="/recipes/:recipeId/cook" element={
        <ProtectedRoute><CookMode /></ProtectedRoute>
      } />
      <Route path="/meal-planner" element={
        <ProtectedRoute><MealPlanner /></ProtectedRoute>
      } />
      <Route path="/grocery-list" element={
        <ProtectedRoute><GroceryList /></ProtectedRoute>
      } />
      <Route path="/pantry" element={
        <ProtectedRoute><Pantry /></ProtectedRoute>
      } />
      <Route path="/collections" element={
        <ProtectedRoute><Collections /></ProtectedRoute>
      } />
      <Route path="/account" element={
        <ProtectedRoute><Account /></ProtectedRoute>
      } />
    </Routes>
  );
}

function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <AppRouter />
        <Toaster position="top-center" richColors />
      </AuthProvider>
    </BrowserRouter>
  );
}

export default App;
