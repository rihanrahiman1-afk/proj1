import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';
import { Card } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Input } from '../components/ui/input';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '../components/ui/tabs';
import { BarChart, Bar, LineChart, Line, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts';
import { Users, Activity, DollarSign, TrendingUp, Settings, Palette, Image, Megaphone, FileText, Shield } from 'lucide-react';
import { toast } from 'sonner';

const API_URL = process.env.REACT_APP_BACKEND_URL + '/api';

const AdminDashboard = () => {
  const navigate = useNavigate();
  const [stats, setStats] = useState(null);
  const [users, setUsers] = useState([]);
  const [tools, setTools] = useState([]);
  const [toolPricing, setToolPricing] = useState([]);
  const [ads, setAds] = useState([]);
  const [branding, setBranding] = useState({});
  const [loading, setLoading] = useState(true);
  const [editingTool, setEditingTool] = useState(null);

  useEffect(() => {
    fetchAdminData();
  }, []);

  const fetchAdminData = async () => {
    try {
      const [statsRes, toolsRes] = await Promise.all([
        axios.get(`${API_URL}/admin/stats`),
        axios.get(`${API_URL}/tools/list`)
      ]);
      
      setStats(statsRes.data);
      setTools(toolsRes.data.tools || []);
      
      // Fetch tool pricing
      try {
        const pricingRes = await axios.get(`${API_URL}/admin/pricing/tools`);
        setToolPricing(pricingRes.data.tools || []);
      } catch (err) {
        console.log('Tool pricing not yet available');
      }
    } catch (error) {
      console.error('Failed to fetch admin data:', error);
    } finally {
      setLoading(false);
    }
  };

  const updateToolPrice = async (toolId, updates) => {
    try {
      await axios.put(`${API_URL}/admin/pricing/tool/${toolId}`, updates);
      toast.success('Tool pricing updated');
      fetchAdminData();
    } catch (error) {
      toast.error('Failed to update pricing');
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-900">
        <div className="text-white text-2xl">Loading Admin Dashboard...</div>
      </div>
    );
  }

  const usageData = stats?.usage_by_tool ? Object.entries(stats.usage_by_tool).slice(0, 10).map(([name, count]) => ({
    name: name.substring(0, 15),
    usage: count
  })) : [];

  const planData = stats?.usage_by_plan ? Object.entries(stats.usage_by_plan).map(([name, count]) => ({
    name,
    value: count
  })) : [];

  const COLORS = ['#3b82f6', '#8b5cf6', '#ec4899', '#f59e0b'];

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      {/* Header */}
      <header className="bg-slate-800 border-b border-slate-700 sticky top-0 z-50">
        <div className="container mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <Shield className="w-8 h-8 text-blue-500" />
            <h1 className="text-2xl font-bold text-white">Admin Control Center</h1>
          </div>
          <div className="flex items-center space-x-4">
            <Button variant="outline" onClick={() => navigate('/')} className="border-blue-500 text-white">
              Back to Site
            </Button>
          </div>
        </div>
      </header>

      <div className="container mx-auto px-6 py-8">
        {/* Stats Overview */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <Card className="p-6 bg-gradient-to-br from-blue-600 to-blue-700 border-0 card-hover" data-testid="total-users-card">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center">
                <Users className="w-6 h-6 text-white" />
              </div>
            </div>
            <h3 className="text-4xl font-bold text-white mb-1">{stats?.total_users || 0}</h3>
            <p className="text-blue-100">Total Users</p>
          </Card>

          <Card className="p-6 bg-gradient-to-br from-purple-600 to-purple-700 border-0 card-hover" data-testid="tools-card">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center">
                <Activity className="w-6 h-6 text-white" />
              </div>
            </div>
            <h3 className="text-4xl font-bold text-white mb-1">{stats?.available_tools || 0}</h3>
            <p className="text-purple-100">Available Tools</p>
          </Card>

          <Card className="p-6 bg-gradient-to-br from-green-600 to-green-700 border-0 card-hover" data-testid="usage-card">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center">
                <TrendingUp className="w-6 h-6 text-white" />
              </div>
            </div>
            <h3 className="text-4xl font-bold text-white mb-1">{stats?.total_tools_used || 0}</h3>
            <p className="text-green-100">Total Usage</p>
          </Card>

          <Card className="p-6 bg-gradient-to-br from-orange-600 to-orange-700 border-0 card-hover" data-testid="revenue-card">
            <div className="flex items-center justify-between mb-4">
              <div className="w-12 h-12 bg-white/20 rounded-xl flex items-center justify-center">
                <DollarSign className="w-6 h-6 text-white" />
              </div>
            </div>
            <h3 className="text-4xl font-bold text-white mb-1">$0</h3>
            <p className="text-orange-100">Revenue (Coming Soon)</p>
          </Card>
        </div>

        {/* Main Content Tabs */}
        <Tabs defaultValue="analytics" className="w-full">
          <TabsList className="mb-6 bg-slate-800 p-1">
            <TabsTrigger value="analytics" className="data-[state=active]:bg-blue-600">📊 Analytics</TabsTrigger>
            <TabsTrigger value="tools" className="data-[state=active]:bg-purple-600">🛠️ Tools Manager</TabsTrigger>
            <TabsTrigger value="pricing" className="data-[state=active]:bg-emerald-600">💰 Pricing</TabsTrigger>
            <TabsTrigger value="branding" className="data-[state=active]:bg-pink-600">🎨 Branding</TabsTrigger>
            <TabsTrigger value="ads" className="data-[state=active]:bg-green-600">📢 Ads Manager</TabsTrigger>
            <TabsTrigger value="settings" className="data-[state=active]:bg-orange-600">⚙️ Settings</TabsTrigger>
          </TabsList>

          {/* Analytics Tab */}
          <TabsContent value="analytics">
            <div className="grid lg:grid-cols-2 gap-6">
              <Card className="p-6 bg-slate-800 border-slate-700">
                <h3 className="text-xl font-semibold text-white mb-6">📈 Tool Usage Statistics</h3>
                {usageData.length > 0 ? (
                  <ResponsiveContainer width="100%" height={300}>
                    <BarChart data={usageData}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#444" />
                      <XAxis dataKey="name" stroke="#fff" />
                      <YAxis stroke="#fff" />
                      <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: 'none' }} />
                      <Bar dataKey="usage" fill="#3b82f6" />
                    </BarChart>
                  </ResponsiveContainer>
                ) : (
                  <div className="h-300 flex items-center justify-center text-gray-400">
                    No usage data yet
                  </div>
                )}
              </Card>

              <Card className="p-6 bg-slate-800 border-slate-700">
                <h3 className="text-xl font-semibold text-white mb-6">📊 Usage by Plan</h3>
                {planData.length > 0 ? (
                  <ResponsiveContainer width="100%" height={300}>
                    <PieChart>
                      <Pie
                        data={planData}
                        cx="50%"
                        cy="50%"
                        labelLine={false}
                        label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                        outerRadius={80}
                        fill="#8884d8"
                        dataKey="value"
                      >
                        {planData.map((entry, index) => (
                          <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                        ))}
                      </Pie>
                      <Tooltip contentStyle={{ backgroundColor: '#1e293b', border: 'none' }} />
                    </PieChart>
                  </ResponsiveContainer>
                ) : (
                  <div className="h-300 flex items-center justify-center text-gray-400">
                    No plan data yet
                  </div>
                )}
              </Card>
            </div>
          </TabsContent>

          {/* Tools Manager Tab */}
          <TabsContent value="tools">
            <Card className="p-6 bg-slate-800 border-slate-700">
              <div className="flex items-center justify-between mb-6">
                <h3 className="text-2xl font-semibold text-white">🛠️ Manage Tools ({tools.length})</h3>
                <Button className="bg-blue-600 hover:bg-blue-700">
                  + Add New Tool
                </Button>
              </div>

              <div className="space-y-3">
                {tools.slice(0, 20).map((tool, index) => (
                  <div key={index} className="p-4 bg-slate-700 rounded-lg flex items-center justify-between hover:bg-slate-600 transition-colors">
                    <div>
                      <h4 className="text-white font-semibold">{tool.name}</h4>
                      <p className="text-sm text-gray-400">ID: {tool.id} | Credits: {tool.credits} | Public: {tool.public ? '✅' : '❌'}</p>
                    </div>
                    <div className="flex gap-2">
                      <Button variant="outline" size="sm" className="border-blue-500 text-blue-400">
                        Edit
                      </Button>
                      <Button variant="outline" size="sm" className="border-red-500 text-red-400">
                        {tool.public ? 'Disable' : 'Enable'}
                      </Button>
                    </div>
                  </div>
                ))}
              </div>

              {tools.length > 20 && (
                <div className="mt-6 text-center">
                  <Button variant="outline" className="border-gray-500 text-gray-300">
                    Load More Tools...
                  </Button>
                </div>
              )}
            </Card>
          </TabsContent>

          {/* Pricing Tab */}
          <TabsContent value="pricing">
            <Card className="p-6 bg-slate-800 border-slate-700">
              <h3 className="text-2xl font-semibold text-white mb-6">💰 Pricing Management</h3>
              
              {/* Tool-Level Pricing Editor */}
              <div className="mb-8">
                <h4 className="text-xl font-semibold text-white mb-4">🔧 Individual Tool Pricing</h4>
                <Card className="p-4 bg-slate-700 border-slate-600">
                  <div className="mb-4 flex justify-between items-center">
                    <Input 
                      placeholder="Search tools..."
                      className="max-w-md bg-slate-900 text-white border-slate-600"
                    />
                    <span className="text-gray-400">Total: {tools.length} tools</span>
                  </div>
                  
                  <div className="max-h-96 overflow-y-auto space-y-2">
                    {tools.slice(0, 20).map((tool) => {
                      const pricing = toolPricing.find(p => p.tool_id === tool.id) || {};
                      
                      return (
                        <div key={tool.id} className="p-3 bg-slate-600 rounded-lg flex items-center justify-between">
                          <div className="flex-1">
                            <div className="flex items-center gap-3">
                              <span className="text-white font-semibold">{tool.name}</span>
                              <span className="text-xs px-2 py-1 bg-blue-600 rounded text-white">{tool.category || 'general'}</span>
                            </div>
                            <p className="text-xs text-gray-400 mt-1">ID: {tool.id}</p>
                          </div>
                          
                          <div className="flex items-center gap-3">
                            <div className="text-right">
                              <p className="text-xs text-gray-400">Credits</p>
                              <p className="text-white font-bold">{pricing.credits || tool.credits || 1}</p>
                            </div>
                            
                            <div className="text-right">
                              <p className="text-xs text-gray-400">USD</p>
                              <Input 
                                type="number"
                                step="0.01"
                                placeholder="$0.00"
                                defaultValue={pricing.custom_price_usd}
                                className="w-24 h-8 bg-slate-900 text-white border-slate-500 text-sm"
                                onBlur={(e) => {
                                  if (e.target.value) {
                                    updateToolPrice(tool.id, {
                                      tool_id: tool.id,
                                      tool_name: tool.name,
                                      credits: tool.credits,
                                      custom_price_usd: parseFloat(e.target.value),
                                      custom_price_inr: pricing.custom_price_inr,
                                      enabled: true,
                                      category: tool.category || 'general'
                                    });
                                  }
                                }}
                              />
                            </div>
                            
                            <div className="text-right">
                              <p className="text-xs text-gray-400">INR</p>
                              <Input 
                                type="number"
                                step="1"
                                placeholder="₹0"
                                defaultValue={pricing.custom_price_inr}
                                className="w-24 h-8 bg-slate-900 text-white border-slate-500 text-sm"
                                onBlur={(e) => {
                                  if (e.target.value) {
                                    updateToolPrice(tool.id, {
                                      tool_id: tool.id,
                                      tool_name: tool.name,
                                      credits: tool.credits,
                                      custom_price_usd: pricing.custom_price_usd,
                                      custom_price_inr: parseFloat(e.target.value),
                                      enabled: true,
                                      category: tool.category || 'general'
                                    });
                                  }
                                }}
                              />
                            </div>
                          </div>
                        </div>
                      );
                    })}
                  </div>
                  
                  {tools.length > 20 && (
                    <div className="mt-4 text-center">
                      <Button variant="outline" className="border-blue-500 text-blue-400">
                        Load All {tools.length} Tools
                      </Button>
                    </div>
                  )}
                </Card>
              </div>
              
              {/* Subscription Plan Pricing */}
              <h4 className="text-xl font-semibold text-white mb-4">📦 Subscription Plans</h4>
              <div className="grid md:grid-cols-3 gap-6 mb-8">
                {/* Free Plan */}
                <Card className="p-6 bg-gradient-to-br from-slate-700 to-slate-800 border-slate-600">
                  <div className="text-center">
                    <h4 className="text-xl font-bold text-white mb-2">Free Plan</h4>
                    <div className="text-3xl font-bold text-blue-400 mb-4">$0<span className="text-sm text-gray-400">/month</span></div>
                    <ul className="text-sm text-gray-300 space-y-2 mb-6">
                      <li>✅ 10 AI tool uses/month</li>
                      <li>✅ Basic support</li>
                      <li>✅ Community access</li>
                      <li>❌ Priority support</li>
                      <li>❌ Advanced features</li>
                    </ul>
                    <Button className="w-full bg-blue-600 hover:bg-blue-700">
                      Current Plan
                    </Button>
                  </div>
                </Card>

                {/* Pro Plan */}
                <Card className="p-6 bg-gradient-to-br from-emerald-600 to-emerald-700 border-emerald-500 relative">
                  <div className="absolute -top-3 left-1/2 transform -translate-x-1/2">
                    <span className="bg-emerald-500 text-white px-3 py-1 rounded-full text-xs font-bold">POPULAR</span>
                  </div>
                  <div className="text-center">
                    <h4 className="text-xl font-bold text-white mb-2">Pro Plan</h4>
                    <div className="text-3xl font-bold text-white mb-4">$29<span className="text-sm text-emerald-200">/month</span></div>
                    <ul className="text-sm text-emerald-100 space-y-2 mb-6">
                      <li>✅ 500 AI tool uses/month</li>
                      <li>✅ Priority support</li>
                      <li>✅ Advanced features</li>
                      <li>✅ API access</li>
                      <li>✅ Custom integrations</li>
                    </ul>
                    <Button className="w-full bg-white text-emerald-600 hover:bg-gray-100">
                      Upgrade to Pro
                    </Button>
                  </div>
                </Card>

                {/* Enterprise Plan */}
                <Card className="p-6 bg-gradient-to-br from-purple-600 to-purple-700 border-purple-500">
                  <div className="text-center">
                    <h4 className="text-xl font-bold text-white mb-2">Enterprise</h4>
                    <div className="text-3xl font-bold text-white mb-4">$99<span className="text-sm text-purple-200">/month</span></div>
                    <ul className="text-sm text-purple-100 space-y-2 mb-6">
                      <li>✅ Unlimited AI tool uses</li>
                      <li>✅ 24/7 dedicated support</li>
                      <li>✅ White-label solution</li>
                      <li>✅ Custom development</li>
                      <li>✅ SLA guarantee</li>
                    </ul>
                    <Button className="w-full bg-white text-purple-600 hover:bg-gray-100">
                      Contact Sales
                    </Button>
                  </div>
                </Card>
              </div>

              {/* Pricing Settings */}
              <div className="space-y-6">
                <div className="p-4 bg-slate-700 rounded-lg">
                  <h4 className="text-white font-semibold mb-3">💳 Payment Settings</h4>
                  <div className="grid md:grid-cols-2 gap-4">
                    <div>
                      <label className="text-sm text-gray-400">Stripe Publishable Key</label>
                      <Input 
                        placeholder="pk_live_..."
                        className="bg-slate-900 text-white border-slate-600 mt-1"
                      />
                    </div>
                    <div>
                      <label className="text-sm text-gray-400">Stripe Secret Key</label>
                      <Input 
                        type="password"
                        placeholder="sk_live_..."
                        className="bg-slate-900 text-white border-slate-600 mt-1"
                      />
                    </div>
                  </div>
                </div>

                <div className="p-4 bg-slate-700 rounded-lg">
                  <h4 className="text-white font-semibold mb-3">📊 Plan Limits</h4>
                  <div className="grid md:grid-cols-3 gap-4">
                    <div>
                      <label className="text-sm text-gray-400">Free Plan Limit</label>
                      <Input 
                        type="number"
                        defaultValue="10"
                        className="bg-slate-900 text-white border-slate-600 mt-1"
                      />
                    </div>
                    <div>
                      <label className="text-sm text-gray-400">Pro Plan Limit</label>
                      <Input 
                        type="number"
                        defaultValue="500"
                        className="bg-slate-900 text-white border-slate-600 mt-1"
                      />
                    </div>
                    <div>
                      <label className="text-sm text-gray-400">Enterprise Limit</label>
                      <Input 
                        placeholder="Unlimited"
                        disabled
                        className="bg-slate-900 text-white border-slate-600 mt-1"
                      />
                    </div>
                  </div>
                </div>

                <div className="p-4 bg-blue-900/30 border border-blue-500 rounded-lg">
                  <h4 className="text-white font-semibold mb-2">💡 Pricing Strategy Tips</h4>
                  <ul className="text-sm text-gray-300 space-y-1">
                    <li>• Free tier drives user acquisition</li>
                    <li>• Pro plan targets power users</li>
                    <li>• Enterprise focuses on businesses</li>
                    <li>• Consider usage-based pricing for scale</li>
                  </ul>
                </div>

                <Button className="w-full bg-gradient-to-r from-emerald-600 to-blue-600 hover:from-emerald-700 hover:to-blue-700 py-6 text-lg">
                  💾 Save Pricing Changes
                </Button>
              </div>
            </Card>
          </TabsContent>

          {/* Branding Tab */}
          <TabsContent value="branding">
            <Card className="p-6 bg-slate-800 border-slate-700">
              <h3 className="text-2xl font-semibold text-white mb-6">🎨 Customize Platform Branding</h3>
              
              <div className="space-y-6">
                <div>
                  <label className="text-white font-semibold block mb-2">Company Name</label>
                  <Input 
                    defaultValue="ToolHub AI"
                    className="bg-slate-900 text-white border-slate-600"
                    placeholder="Your Company Name"
                  />
                </div>

                <div>
                  <label className="text-white font-semibold block mb-2">Tagline</label>
                  <Input 
                    defaultValue="Your All-in-One AI Platform"
                    className="bg-slate-900 text-white border-slate-600"
                    placeholder="Your Tagline"
                  />
                </div>

                <div className="grid md:grid-cols-2 gap-6">
                  <div>
                    <label className="text-white font-semibold block mb-2">Primary Color</label>
                    <div className="flex gap-2">
                      <Input 
                        type="color"
                        defaultValue="#667eea"
                        className="w-20 h-12 bg-slate-900 border-slate-600"
                      />
                      <Input 
                        defaultValue="#667eea"
                        className="flex-1 bg-slate-900 text-white border-slate-600"
                      />
                    </div>
                  </div>

                  <div>
                    <label className="text-white font-semibold block mb-2">Secondary Color</label>
                    <div className="flex gap-2">
                      <Input 
                        type="color"
                        defaultValue="#764ba2"
                        className="w-20 h-12 bg-slate-900 border-slate-600"
                      />
                      <Input 
                        defaultValue="#764ba2"
                        className="flex-1 bg-slate-900 text-white border-slate-600"
                      />
                    </div>
                  </div>
                </div>

                <div>
                  <label className="text-white font-semibold block mb-2">Theme</label>
                  <select className="w-full p-3 bg-slate-900 text-white border border-slate-600 rounded-lg">
                    <option>Gradient</option>
                    <option>Dark</option>
                    <option>Light</option>
                    <option>Neon</option>
                  </select>
                </div>

                <div>
                  <label className="text-white font-semibold block mb-2">Font Family</label>
                  <select className="w-full p-3 bg-slate-900 text-white border border-slate-600 rounded-lg">
                    <option>Space Grotesk</option>
                    <option>Inter</option>
                    <option>Poppins</option>
                    <option>Roboto</option>
                  </select>
                </div>

                <Button className="w-full bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 py-6 text-lg">
                  💾 Save Branding Changes
                </Button>
              </div>
            </Card>
          </TabsContent>

          {/* Ads Manager Tab */}
          <TabsContent value="ads">
            <Card className="p-6 bg-slate-800 border-slate-700">
              <div className="flex items-center justify-between mb-6">
                <h3 className="text-2xl font-semibold text-white">📢 Advertisement Manager</h3>
                <Button className="bg-green-600 hover:bg-green-700">
                  + Create New Ad
                </Button>
              </div>

              <div className="grid md:grid-cols-2 gap-6 mb-6">
                <Card className="p-4 bg-slate-700 border-slate-600">
                  <h4 className="text-white font-semibold mb-2">Banner Ad - Header</h4>
                  <div className="h-32 bg-slate-600 rounded-lg flex items-center justify-center mb-3">
                    <Image className="w-12 h-12 text-gray-400" />
                  </div>
                  <div className="flex gap-2">
                    <Button size="sm" variant="outline" className="flex-1 border-blue-500 text-blue-400">
                      Edit
                    </Button>
                    <Button size="sm" variant="outline" className="flex-1 border-red-500 text-red-400">
                      Remove
                    </Button>
                  </div>
                  <p className="text-sm text-gray-400 mt-2">Clicks: 0 | Impressions: 0</p>
                </Card>

                <Card className="p-4 bg-slate-700 border-slate-600">
                  <h4 className="text-white font-semibold mb-2">Video Ad - Popup</h4>
                  <div className="h-32 bg-slate-600 rounded-lg flex items-center justify-center mb-3">
                    <Megaphone className="w-12 h-12 text-gray-400" />
                  </div>
                  <div className="flex gap-2">
                    <Button size="sm" variant="outline" className="flex-1 border-blue-500 text-blue-400">
                      Edit
                    </Button>
                    <Button size="sm" variant="outline" className="flex-1 border-red-500 text-red-400">
                      Remove
                    </Button>
                  </div>
                  <p className="text-sm text-gray-400 mt-2">Clicks: 0 | Impressions: 0</p>
                </Card>
              </div>

              <div className="p-4 bg-blue-900/30 border border-blue-500 rounded-lg">
                <h4 className="text-white font-semibold mb-2">💡 Ad Placement Tips</h4>
                <ul className="text-sm text-gray-300 space-y-1">
                  <li>• Header banners get 3x more visibility</li>
                  <li>• Video ads have 5x higher engagement</li>
                  <li>• Popup ads work best on tool completion</li>
                </ul>
              </div>
            </Card>
          </TabsContent>

          {/* Settings Tab */}
          <TabsContent value="settings">
            <Card className="p-6 bg-slate-800 border-slate-700">
              <h3 className="text-2xl font-semibold text-white mb-6">⚙️ Platform Settings</h3>
              
              <div className="space-y-6">
                <div className="p-4 bg-slate-700 rounded-lg">
                  <h4 className="text-white font-semibold mb-3">API Keys Management</h4>
                  <div className="space-y-3">
                    <div>
                      <label className="text-sm text-gray-400">OpenAI API Key</label>
                      <Input 
                        type="password"
                        placeholder="sk-..."
                        className="bg-slate-900 text-white border-slate-600 mt-1"
                      />
                    </div>
                    <div>
                      <label className="text-sm text-gray-400">Emergent LLM Key</label>
                      <Input 
                        type="password"
                        value="sk-emergent-***"
                        disabled
                        className="bg-slate-900 text-white border-slate-600 mt-1"
                      />
                    </div>
                  </div>
                </div>

                <div className="p-4 bg-slate-700 rounded-lg">
                  <h4 className="text-white font-semibold mb-3">Email Configuration</h4>
                  <div className="space-y-3">
                    <Input 
                      placeholder="SMTP Host"
                      className="bg-slate-900 text-white border-slate-600"
                    />
                    <Input 
                      placeholder="SMTP Port"
                      className="bg-slate-900 text-white border-slate-600"
                    />
                  </div>
                </div>

                <div className="p-4 bg-slate-700 rounded-lg">
                  <h4 className="text-white font-semibold mb-3">Security Settings</h4>
                  <div className="space-y-3">
                    <label className="flex items-center space-x-2 text-white">
                      <input type="checkbox" className="w-4 h-4" />
                      <span>Enable 2FA for admin</span>
                    </label>
                    <label className="flex items-center space-x-2 text-white">
                      <input type="checkbox" defaultChecked className="w-4 h-4" />
                      <span>Email verification required</span>
                    </label>
                    <label className="flex items-center space-x-2 text-white">
                      <input type="checkbox" className="w-4 h-4" />
                      <span>Rate limiting enabled</span>
                    </label>
                  </div>
                </div>

                <Button className="w-full bg-gradient-to-r from-green-600 to-blue-600 hover:from-green-700 hover:to-blue-700 py-6 text-lg">
                  💾 Save All Settings
                </Button>
              </div>
            </Card>
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
};

export default AdminDashboard;