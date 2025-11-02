import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Card } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Input } from '../components/ui/input';
import { useNavigate } from 'react-router-dom';
import { Calculator, Search } from 'lucide-react';
import { toast } from 'sonner';

const API_URL = process.env.REACT_APP_BACKEND_URL + '/api';

const CalculatorsPage = () => {
  const [tools, setTools] = useState([]);
  const [selectedTool, setSelectedTool] = useState(null);
  const [params, setParams] = useState({});
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    fetchCalculators();
  }, []);

  const fetchCalculators = async () => {
    try {
      const response = await axios.get(`${API_URL}/tools/list`);
      const allTools = response.data.tools || [];
      const calculators = allTools.filter(t => 
        t.name.toLowerCase().includes('calculator') || 
        t.id.includes('calculator') ||
        t.id.includes('calc')
      );
      setTools(calculators);
    } catch (error) {
      console.error('Failed to fetch calculators:', error);
    }
  };

  const executeCalculator = async () => {
    if (!selectedTool) return;
    
    setLoading(true);
    try {
      const response = await axios.post(`${API_URL}/tools/execute`, {
        tool_id: selectedTool.id,
        params: params
      });
      
      setResult(response.data.result);
      toast.success('Calculation complete!');
    } catch (error) {
      toast.error('Calculation failed: ' + error.message);
    } finally {
      setLoading(false);
    }
  };

  const getCommonFields = (toolId) => {
    const fields = {
      'bmi_calculator': [{ name: 'weight', label: 'Weight (kg)', type: 'number' }, { name: 'height', label: 'Height (cm)', type: 'number' }, { name: 'age', label: 'Age', type: 'number' }],
      'mortgage_calculator': [{ name: 'principal', label: 'Loan Amount', type: 'number' }, { name: 'annual_rate', label: 'Interest Rate (%)', type: 'number' }, { name: 'years', label: 'Loan Term (years)', type: 'number' }],
      'loan_calculator': [{ name: 'principal', label: 'Loan Amount', type: 'number' }, { name: 'rate', label: 'Interest Rate (%)', type: 'number' }, { name: 'term', label: 'Term (months)', type: 'number' }],
      'gpa_calculator': [{ name: 'grades', label: 'Grades (JSON array)', type: 'text', placeholder: '[{"grade":"A","credits":3}]' }],
      'percentage_calculator': [{ name: 'value', label: 'Value', type: 'number' }, { name: 'total', label: 'Total', type: 'number' }]
    };
    return fields[toolId] || [{ name: 'value', label: 'Value', type: 'number' }];
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      <header className="bg-slate-800 border-b border-slate-700 sticky top-0 z-50">
        <div className="container mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <Calculator className="w-8 h-8 text-blue-500" />
            <h1 className="text-2xl font-bold text-white">100+ Calculators</h1>
          </div>
          <Button variant="outline" onClick={() => navigate('/')} className="border-blue-500 text-white">
            Back to Home
          </Button>
        </div>
      </header>

      <div className="container mx-auto px-6 py-8">
        <div className="grid md:grid-cols-3 gap-6">
          <div className="md:col-span-1">
            <Card className="p-4 bg-slate-800 border-slate-700">
              <h2 className="text-xl font-bold text-white mb-4">Select Calculator</h2>
              <div className="space-y-2 max-h-[600px] overflow-y-auto">
                {tools.map(tool => (
                  <button
                    key={tool.id}
                    onClick={() => { setSelectedTool(tool); setResult(null); setParams({}); }}
                    className={`w-full p-3 text-left rounded-lg transition-all ${
                      selectedTool?.id === tool.id
                        ? 'bg-blue-600 text-white'
                        : 'bg-slate-700 text-gray-300 hover:bg-slate-600'
                    }`}
                  >
                    <div className="font-semibold">{tool.name}</div>
                    <div className="text-xs opacity-75">{tool.credits} credits</div>
                  </button>
                ))}
              </div>
            </Card>
          </div>

          <div className="md:col-span-2">
            {selectedTool ? (
              <Card className="p-6 bg-slate-800 border-slate-700">
                <h2 className="text-2xl font-bold text-white mb-6">{selectedTool.name}</h2>
                
                <div className="space-y-4 mb-6">
                  {getCommonFields(selectedTool.id).map(field => (
                    <div key={field.name}>
                      <label className="text-white font-semibold block mb-2">{field.label}</label>
                      <Input
                        type={field.type}
                        placeholder={field.placeholder || ''}
                        className="bg-slate-700 text-white border-slate-600"
                        onChange={(e) => setParams({ ...params, [field.name]: e.target.value })}
                      />
                    </div>
                  ))}
                </div>

                <Button
                  onClick={executeCalculator}
                  disabled={loading}
                  className="w-full bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 py-6 text-lg"
                >
                  {loading ? 'Calculating...' : 'Calculate'}
                </Button>

                {result && (
                  <div className="mt-6 p-6 bg-green-900/30 border border-green-500 rounded-lg">
                    <h3 className="text-xl font-bold text-white mb-4">✅ Result</h3>
                    <pre className="text-green-300 whitespace-pre-wrap">
                      {JSON.stringify(result, null, 2)}
                    </pre>
                  </div>
                )}
              </Card>
            ) : (
              <Card className="p-12 bg-slate-800 border-slate-700 text-center">
                <Calculator className="w-16 h-16 text-gray-500 mx-auto mb-4" />
                <h3 className="text-xl text-white mb-2">Select a Calculator</h3>
                <p className="text-gray-400">Choose from {tools.length}+ calculators</p>
              </Card>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default CalculatorsPage;