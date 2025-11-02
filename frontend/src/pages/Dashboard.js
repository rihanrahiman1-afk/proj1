import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import axios from 'axios';
import { Button } from '../components/ui/button';
import { Card } from '../components/ui/card';
import { toast } from 'sonner';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { LogOut, Zap, CreditCard, Activity, TrendingUp } from 'lucide-react';

const API_URL = process.env.REACT_APP_BACKEND_URL + '/api';

const Dashboard = () => {
  const { user, logout, token } = useAuth();
  const navigate = useNavigate();
  const [stats, setStats] = useState(null);
  const [usage, setUsage] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchDashboardData();
  }, []);

  const fetchDashboardData = async () => {
    try {
      const [statsRes, usageRes] = await Promise.all([
        axios.get(`${API_URL}/dashboard/stats`, {
          headers: { Authorization: `Bearer ${token}` }
        }),
        axios.get(`${API_URL}/dashboard/usage`, {
          headers: { Authorization: `Bearer ${token}` }
        })
      ]);
      
      setStats(statsRes.data);
      setUsage(usageRes.data.usage);
    } catch (error) {
      toast.error('Failed to fetch dashboard data');
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    logout();
    navigate('/');
    toast.success('Logged out successfully');
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="spinner"></div>
      </div>
    );
  }

  const usageChartData = usage.slice(0, 10).reverse().map((item, index) => ({
    name: `Tool ${index + 1}`,
    credits: item.credits_used
  }));

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white border-b border-gray-200 sticky top-0 z-10">
        <div className="container mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-2">
            <div className="w-10 h-10 bg-gradient-to-br from-blue-500 to-purple-600 rounded-xl flex items-center justify-center">
              <Zap className="w-6 h-6 text-white" />
            </div>
            <span className="text-2xl font-bold text-gray-900">ToolHub AI</span>
          </div>

          <div className="flex items-center space-x-4">
            <Button 
              variant="outline" 
              onClick={() => navigate('/tools')}
              data-testid="tools-nav-btn"
            >
              Tools
            </Button>
            <Button 
              variant="outline" 
              onClick={() => navigate('/pricing')}
              data-testid="pricing-nav-btn"
            >
              Upgrade
            </Button>
            <Button 
              variant="ghost" 
              onClick={handleLogout}
              data-testid="logout-btn"
            >
              <LogOut className="w-4 h-4 mr-2" />
              Logout
            </Button>
          </div>
        </div>
      </header>

      <div className="container mx-auto px-6 py-8">
        {/* Welcome Section */}
        <div className="mb-8" data-testid="welcome-section">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">Welcome back, {user?.full_name}!</h1>
          <p className="text-gray-600">Here's your activity overview</p>
        </div>

        {/* Stats Cards */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <Card className="p-6 card-hover" data-testid="credits-card">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-blue-100 rounded-xl flex items-center justify-center">
                <CreditCard className="w-6 h-6 text-blue-600" />
              </div>
            </div>
            <h3 className="text-3xl font-bold text-gray-900 mb-1">{user?.credits || 0}</h3>
            <p className="text-gray-600">Credits Remaining</p>
          </Card>

          <Card className="p-6 card-hover" data-testid="plan-card">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-purple-100 rounded-xl flex items-center justify-center">
                <Zap className="w-6 h-6 text-purple-600" />
              </div>
            </div>
            <h3 className="text-3xl font-bold text-gray-900 mb-1 capitalize">{stats?.plan?.name || 'Free'}</h3>
            <p className="text-gray-600">Current Plan</p>
          </Card>

          <Card className="p-6 card-hover" data-testid="usage-card">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-green-100 rounded-xl flex items-center justify-center">
                <Activity className="w-6 h-6 text-green-600" />
              </div>
            </div>
            <h3 className="text-3xl font-bold text-gray-900 mb-1">{stats?.total_tools_used || 0}</h3>
            <p className="text-gray-600">Tools Used</p>
          </Card>

          <Card className="p-6 card-hover" data-testid="trend-card">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-orange-100 rounded-xl flex items-center justify-center">
                <TrendingUp className="w-6 h-6 text-orange-600" />
              </div>
            </div>
            <h3 className="text-3xl font-bold text-gray-900 mb-1">Active</h3>
            <p className="text-gray-600">Account Status</p>
          </Card>
        </div>

        {/* Usage Chart */}
        <Card className="p-6 mb-8" data-testid="usage-chart">
          <h3 className="text-xl font-semibold text-gray-900 mb-6">Recent Activity</h3>
          {usageChartData.length > 0 ? (
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={usageChartData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" />
                <YAxis />
                <Tooltip />
                <Bar dataKey="credits" fill="#667eea" />
              </BarChart>
            </ResponsiveContainer>
          ) : (
            <p className="text-center text-gray-500 py-12">No usage data yet. Start using tools!</p>
          )}
        </Card>

        {/* Recent Usage Table */}
        <Card className="p-6" data-testid="recent-usage-table">
          <h3 className="text-xl font-semibold text-gray-900 mb-6">Recent Usage</h3>
          {usage.length > 0 ? (
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-gray-200">
                    <th className="text-left py-3 px-4 text-gray-600 font-medium">Tool</th>
                    <th className="text-left py-3 px-4 text-gray-600 font-medium">Credits</th>
                    <th className="text-left py-3 px-4 text-gray-600 font-medium">Status</th>
                    <th className="text-left py-3 px-4 text-gray-600 font-medium">Date</th>
                  </tr>
                </thead>
                <tbody>
                  {usage.slice(0, 10).map((item, index) => (
                    <tr key={index} className="border-b border-gray-100 hover:bg-gray-50">
                      <td className="py-3 px-4 text-gray-900">{item.tool_name}</td>
                      <td className="py-3 px-4 text-gray-900">{item.credits_used}</td>
                      <td className="py-3 px-4">
                        <span className="px-3 py-1 bg-green-100 text-green-700 rounded-full text-sm">
                          {item.status}
                        </span>
                      </td>
                      <td className="py-3 px-4 text-gray-600">
                        {new Date(item.timestamp).toLocaleDateString()}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ) : (
            <p className="text-center text-gray-500 py-12">No recent activity</p>
          )}
        </Card>
      </div>
    </div>
  );
};

export default Dashboard;