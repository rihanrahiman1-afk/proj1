import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Card } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Input } from '../components/ui/input';
import { useNavigate } from 'react-router-dom';
import { 
  FileText, Image, Video, Music, Calculator, Code, Palette, 
  Wand2, Globe, QrCode, Hash, Zap, Search, Filter 
} from 'lucide-react';

const API_URL = process.env.REACT_APP_BACKEND_URL + '/api';

const AllToolsPage = () => {
  const [tools, setTools] = useState([]);
  const [filteredTools, setFilteredTools] = useState([]);
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('all');
  const navigate = useNavigate();

  useEffect(() => {
    fetchTools();
  }, []);

  useEffect(() => {
    filterTools();
  }, [searchQuery, selectedCategory, tools]);

  const fetchTools = async () => {
    try {
      const response = await axios.get(`${API_URL}/tools/list`);
      setTools(response.data.tools || []);
      setFilteredTools(response.data.tools || []);
    } catch (error) {
      console.error('Failed to fetch tools:', error);
    }
  };

  const filterTools = () => {
    let filtered = tools;

    if (searchQuery) {
      filtered = filtered.filter(tool =>
        tool.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
        tool.id.toLowerCase().includes(searchQuery.toLowerCase())
      );
    }

    if (selectedCategory !== 'all') {
      filtered = filtered.filter(tool => 
        tool.id.startsWith(selectedCategory)
      );
    }

    setFilteredTools(filtered);
  };

  const categories = [
    { id: 'all', name: 'All Tools', icon: Zap, color: 'blue' },
    { id: 'pdf', name: 'PDF Tools', icon: FileText, color: 'red' },
    { id: 'image', name: 'Image Tools', icon: Image, color: 'purple' },
    { id: 'video', name: 'Video Tools', icon: Video, color: 'pink' },
    { id: 'audio', name: 'Audio Tools', icon: Music, color: 'green' },
    { id: 'calculator', name: 'Calculators', icon: Calculator, color: 'orange' },
    { id: 'ai', name: 'AI Tools', icon: Wand2, color: 'indigo' },
    { id: 'developer', name: 'Developer', icon: Code, color: 'cyan' },
  ];

  const getCategoryColor = (toolId) => {
    if (toolId.includes('pdf')) return 'from-red-500 to-red-600';
    if (toolId.includes('image')) return 'from-purple-500 to-purple-600';
    if (toolId.includes('video')) return 'from-pink-500 to-pink-600';
    if (toolId.includes('audio')) return 'from-green-500 to-green-600';
    if (toolId.includes('calculator')) return 'from-orange-500 to-orange-600';
    if (toolId.includes('generator') || toolId.includes('chatbot')) return 'from-indigo-500 to-indigo-600';
    return 'from-blue-500 to-blue-600';
  };

  const getIcon = (toolId) => {
    if (toolId.includes('pdf')) return FileText;
    if (toolId.includes('image')) return Image;
    if (toolId.includes('video')) return Video;
    if (toolId.includes('audio')) return Music;
    if (toolId.includes('calculator')) return Calculator;
    if (toolId.includes('qr')) return QrCode;
    if (toolId.includes('hash')) return Hash;
    if (toolId.includes('json') || toolId.includes('formatter')) return Code;
    return Wand2;
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      {/* Header */}
      <header className="bg-slate-800 border-b border-slate-700 sticky top-0 z-50">
        <div className="container mx-auto px-6 py-4">
          <div className="flex items-center justify-between mb-4">
            <h1 className="text-3xl font-bold text-white" data-testid="tools-page-title">
              <Zap className="inline-block w-8 h-8 mr-2 text-blue-500" />
              All Tools ({filteredTools.length})
            </h1>
            <Button 
              onClick={() => navigate('/')} 
              variant="outline"
              className="border-blue-500 text-white"
            >
              Back to Home
            </Button>
          </div>

          {/* Search Bar */}
          <div className="relative">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
            <Input
              placeholder="Search tools by name or ID..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="pl-10 bg-slate-900 text-white border-slate-600 py-6 text-lg"
              data-testid="tools-search-input"
            />
          </div>
        </div>
      </header>

      <div className="container mx-auto px-6 py-8">
        {/* Category Filter */}
        <div className="mb-8 overflow-x-auto">
          <div className="flex gap-3 pb-3">
            {categories.map((cat) => {
              const Icon = cat.icon;
              return (
                <Button
                  key={cat.id}
                  onClick={() => setSelectedCategory(cat.id)}
                  variant={selectedCategory === cat.id ? 'default' : 'outline'}
                  className={`flex items-center gap-2 whitespace-nowrap ${
                    selectedCategory === cat.id 
                      ? `bg-${cat.color}-600 hover:bg-${cat.color}-700` 
                      : 'border-slate-600 text-white hover:bg-slate-700'
                  }`}
                  data-testid={`category-${cat.id}`}
                >
                  <Icon className="w-4 h-4" />
                  {cat.name}
                </Button>
              );
            })}
          </div>
        </div>

        {/* Tools Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
          {filteredTools.map((tool, index) => {
            const Icon = getIcon(tool.id);
            const gradientClass = getCategoryColor(tool.id);

            return (
              <Card
                key={tool.id}
                className="p-6 bg-slate-800 border-slate-700 hover:border-blue-500 transition-all duration-300 card-hover cursor-pointer group"
                onClick={() => navigate(`/tool/${tool.id}`)}
                data-testid={`tool-card-${tool.id}`}
              >
                <div className={`w-16 h-16 bg-gradient-to-br ${gradientClass} rounded-xl flex items-center justify-center mb-4 group-hover:scale-110 transition-transform`}>
                  <Icon className="w-8 h-8 text-white" />
                </div>

                <h3 className="text-xl font-semibold text-white mb-2 group-hover:text-blue-400 transition-colors">
                  {tool.name}
                </h3>

                <div className="flex items-center justify-between mb-3">
                  <span className="text-sm text-gray-400">ID: {tool.id}</span>
                  {tool.public ? (
                    <span className="px-2 py-1 bg-green-500/20 text-green-400 text-xs rounded-full">
                      Free
                    </span>
                  ) : (
                    <span className="px-2 py-1 bg-purple-500/20 text-purple-400 text-xs rounded-full">
                      Premium
                    </span>
                  )}
                </div>

                <div className="flex items-center justify-between">
                  <span className="text-sm text-blue-400">{tool.credits} credit{tool.credits !== 1 ? 's' : ''}</span>
                  <Button 
                    size="sm" 
                    className={`bg-gradient-to-r ${gradientClass}`}
                    onClick={(e) => {
                      e.stopPropagation();
                      navigate(`/tool/${tool.id}`);
                    }}
                  >
                    Use Tool →
                  </Button>
                </div>
              </Card>
            );
          })}
        </div>

        {filteredTools.length === 0 && (
          <div className="text-center py-20">
            <Filter className="w-20 h-20 text-gray-600 mx-auto mb-4" />
            <h3 className="text-2xl font-semibold text-gray-400">No tools found</h3>
            <p className="text-gray-500 mt-2">Try adjusting your search or filter</p>
          </div>
        )}
      </div>

      {/* Quick Stats Footer */}
      <div className="bg-slate-800 border-t border-slate-700 py-6 mt-12">
        <div className="container mx-auto px-6">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-6 text-center">
            <div>
              <div className="text-3xl font-bold text-blue-500">{tools.length}+</div>
              <div className="text-gray-400">Total Tools</div>
            </div>
            <div>
              <div className="text-3xl font-bold text-green-500">{tools.filter(t => t.public).length}+</div>
              <div className="text-gray-400">Free Tools</div>
            </div>
            <div>
              <div className="text-3xl font-bold text-purple-500">100+</div>
              <div className="text-gray-400">Languages</div>
            </div>
            <div>
              <div className="text-3xl font-bold text-orange-500">2000+</div>
              <div className="text-gray-400">File Formats</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default AllToolsPage;
