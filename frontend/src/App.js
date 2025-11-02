import React from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import LandingPage from './pages/LandingPage';
import AuthPage from './pages/AuthPage';
import Dashboard from './pages/Dashboard';
import ToolsPage from './pages/ToolsPage';
import AllToolsPage from './pages/AllToolsPage';
import AdminDashboard from './pages/AdminDashboard';
import PricingPage from './pages/PricingPage';
import ScientificCalculator from './pages/ScientificCalculator';
import UniversalConverter from './pages/UniversalConverter';
import GraphicalCalculator from './pages/GraphicalCalculator';
import AllToolsHub from './pages/AllToolsHub';
import { AuthProvider, useAuth } from './context/AuthContext';
import { Toaster } from './components/ui/sonner';
import './App.css';

const PrivateRoute = ({ children }) => {
  const { user, loading } = useAuth();
  
  if (loading) {
    return <div className="flex items-center justify-center min-h-screen">Loading...</div>;
  }
  
  return user ? children : <Navigate to="/auth" />;
};

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <div className="App">
          <Routes>
            <Route path="/" element={<LandingPage />} />
            <Route path="/auth" element={<AuthPage />} />
            <Route path="/pricing" element={<PricingPage />} />
            <Route path="/converter" element={<UniversalConverter />} />
            <Route path="/calculators" element={<GraphicalCalculator />} />
            <Route path="/tools/all" element={<AllToolsHub />} />
            <Route path="/calculator" element={<ScientificCalculator />} />
            <Route path="/admin" element={<AdminDashboard />} />
            
            {/* Protected Routes */}
            <Route 
              path="/dashboard" 
              element={
                <PrivateRoute>
                  <Dashboard />
                </PrivateRoute>
              } 
            />
            <Route 
              path="/tools" 
              element={
                <PrivateRoute>
                  <ToolsPage />
                </PrivateRoute>
              } 
            />
          </Routes>
          <Toaster position="top-right" />
        </div>
      </BrowserRouter>
    </AuthProvider>
  );
}

export default App;