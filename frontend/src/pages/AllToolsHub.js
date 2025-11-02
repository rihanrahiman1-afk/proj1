import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Card } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Input } from '../components/ui/input';
import { useNavigate } from 'react-router-dom';
import { Grid, List, Search, Filter, Zap, FileText, Image, Video, Music, Calculator, Code, Palette, Sparkles } from 'lucide-react';

const API_URL = process.env.REACT_APP_BACKEND_URL + '/api';

const AllToolsHub = () => {
  const [tools, setTools] = useState([]);
  const [filteredTools, setFilteredTools] = useState([]);
  const [search, setSearch] = useState('');
  const [viewMode, setViewMode] = useState('grid');
  const navigate = useNavigate();

  useEffect(() => {
    fetchTools();
  }, []);

  useEffect(() => {
    if (search) {
      setFilteredTools(tools.filter(t => 
        t.name.toLowerCase().includes(search.toLowerCase()) ||
        t.id.toLowerCase().includes(search.toLowerCase())
      ));
    } else {
      setFilteredTools(tools);
    }
  }, [search, tools]);

  const fetchTools = async () => {
    try {
      const res = await axios.get(`${API_URL}/tools/list`);
      setTools(res.data.tools || []);
      setFilteredTools(res.data.tools || []);
    } catch (err) {
      console.error(err);
    }
  };

  const getCategoryIcon = (toolId) => {
    if (toolId.includes('calc')) return <Calculator className="w-5 h-5" />;
    if (toolId.includes('image') || toolId.includes('photo')) return <Image className="w-5 h-5" />;
    if (toolId.includes('video')) return <Video className="w-5 h-5" />;
    if (toolId.includes('audio') || toolId.includes('sound')) return <Music className="w-5 h-5" />;
    if (toolId.includes('pdf') || toolId.includes('doc')) return <FileText className="w-5 h-5" />;
    if (toolId.includes('code') || toolId.includes('json')) return <Code className="w-5 h-5" />;
    if (toolId.includes('ai') || toolId.includes('chat')) return <Sparkles className="w-5 h-5" />;
    return <Zap className="w-5 h-5" />;
  };

  const groupedTools = {};
  filteredTools.forEach(tool => {
    const cat = tool.id.includes('calc') ? 'Calculators' :
                tool.id.includes('image') ? 'Image Tools' :
                tool.id.includes('video') ? 'Video Tools' :
                tool.id.includes('audio') ? 'Audio Tools' :
                tool.id.includes('pdf') || tool.id.includes('doc') ? 'Document Tools' :
                tool.id.includes('ai') || tool.id.includes('chat') ? 'AI Tools' :
                'Other Tools';
    if (!groupedTools[cat]) groupedTools[cat] = [];
    groupedTools[cat].push(tool);
  });

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-purple-950 to-slate-950">
      <header className="bg-slate-900/80 backdrop-blur border-b border-slate-700 sticky top-0 z-50">
        <div className="container mx-auto px-6 py-4">
          <div className="flex justify-between items-center mb-4">
            <div>
              <h1 className="text-3xl font-bold text-white">All Tools Hub</h1>
              <p className="text-gray-400 mt-1">{tools.length} Premium Tools Available</p>
            </div>
            <Button onClick={() => navigate('/')} className="bg-slate-800 hover:bg-slate-700 border border-slate-600">
              ← Home
            </Button>
          </div>

          <div className="flex gap-4">
            <div className="flex-1 relative">
              <Search className="absolute left-3 top-3 text-gray-400" />
              <Input
                placeholder="Search tools..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                className="pl-10 bg-slate-800 border-slate-600 text-white"
              />
            </div>
            <div className="flex gap-2">
              <Button
                onClick={() => setViewMode('grid')}
                className={viewMode === 'grid' ? 'bg-blue-600' : 'bg-slate-800'}
              >
                <Grid className="w-4 h-4" />
              </Button>
              <Button
                onClick={() => setViewMode('list')}
                className={viewMode === 'list' ? 'bg-blue-600' : 'bg-slate-800'}
              >
                <List className="w-4 h-4" />
              </Button>
            </div>
          </div>
        </div>
      </header>

      <div className="container mx-auto px-6 py-8">
        {Object.entries(groupedTools).map(([category, categoryTools]) => (
          <div key={category} className="mb-12">
            <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-3">
              <div className="w-10 h-10 rounded-lg bg-gradient-to-r from-blue-600 to-purple-600 flex items-center justify-center">
                {getCategoryIcon(categoryTools[0]?.id)}
              </div>
              {category}
              <span className="text-sm text-gray-400 font-normal">({categoryTools.length})</span>
            </h2>

            <div className={viewMode === 'grid' ? 'grid md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4' : 'space-y-3'}>
              {categoryTools.map(tool => (
                <Card
                  key={tool.id}
                  className="p-4 bg-slate-900/50 border-slate-700 hover:border-blue-500 hover:shadow-lg hover:shadow-blue-500/20 transition-all cursor-pointer backdrop-blur"
                  onClick={() => {
                    // Navigate based on tool category
                    if (tool.id.includes('calc') || tool.id.includes('calculator')) {
                      navigate('/calculators');
                    } else if (tool.id.includes('converter') || tool.id.includes('universal')) {
                      navigate('/converter');
                    } else {
                      // Execute tool directly or show modal
                      window.alert(`Tool: ${tool.name} - Use API: /api/tools/execute with tool_id: ${tool.id}`);
                    }
                  }}
                >
                  <div className="flex items-start gap-3">
                    <div className="w-10 h-10 rounded-lg bg-gradient-to-br from-blue-600 to-purple-600 flex items-center justify-center flex-shrink-0">
                      {getCategoryIcon(tool.id)}
                    </div>
                    <div className="flex-1 min-w-0">
                      <h3 className="font-semibold text-white mb-1 truncate">{tool.name}</h3>
                      <div className="flex items-center gap-2 text-xs">
                        <span className="px-2 py-1 bg-blue-600/20 text-blue-400 rounded">
                          {tool.credits} credits
                        </span>
                        {tool.public && (
                          <span className="px-2 py-1 bg-green-600/20 text-green-400 rounded">
                            Public
                          </span>
                        )}
                      </div>
                    </div>
                  </div>
                </Card>
              ))}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default AllToolsHub;