import React, { useState } from 'react';
import { Card } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Input } from '../components/ui/input';
import { useNavigate } from 'react-router-dom';
import { Calculator, TrendingUp, Heart, GraduationCap, Zap, Beaker } from 'lucide-react';
import axios from 'axios';
import { toast } from 'sonner';

const API_URL = process.env.REACT_APP_BACKEND_URL + '/api';

const GraphicalCalculator = () => {
  const navigate = useNavigate();
  const [activeCategory, setActiveCategory] = useState('financial');
  const [selectedCalc, setSelectedCalc] = useState(null);
  const [inputs, setInputs] = useState({});
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const categories = [
    { id: 'financial', name: 'Financial', icon: <TrendingUp className="w-5 h-5" />, color: 'from-green-600 to-emerald-600' },
    { id: 'health', name: 'Health', icon: <Heart className="w-5 h-5" />, color: 'from-red-600 to-pink-600' },
    { id: 'academic', name: 'Academic', icon: <GraduationCap className="w-5 h-5" />, color: 'from-blue-600 to-indigo-600' },
    { id: 'engineering', name: 'Engineering', icon: <Zap className="w-5 h-5" />, color: 'from-yellow-600 to-orange-600' },
    { id: 'chemistry', name: 'Chemistry', icon: <Beaker className="w-5 h-5" />, color: 'from-purple-600 to-violet-600' }
  ];

  const calculators = {
    financial: [
      { id: 'mortgage_calculator', name: 'Mortgage Calculator', fields: [{n:'principal',l:'Loan Amount ($)',t:'number'},{n:'annual_rate',l:'Interest Rate (%)',t:'number'},{n:'years',l:'Years',t:'number'}] },
      { id: 'emi_calculator', name: 'EMI Calculator', fields: [{n:'principal',l:'Loan Amount',t:'number'},{n:'annual_rate',l:'Rate (%)',t:'number'},{n:'months',l:'Months',t:'number'}] },
      { id: 'loan_calculator', name: 'Loan Calculator', fields: [{n:'principal',l:'Principal',t:'number'},{n:'rate',l:'Rate (%)',t:'number'},{n:'term',l:'Term (months)',t:'number'}] },
      { id: 'roi_calculator', name: 'ROI Calculator', fields: [{n:'initial_investment',l:'Initial Investment',t:'number'},{n:'final_value',l:'Final Value',t:'number'}] },
      { id: 'retirement_calculator', name: 'Retirement Calculator', fields: [{n:'current_age',l:'Current Age',t:'number'},{n:'retirement_age',l:'Retirement Age',t:'number'},{n:'current_savings',l:'Current Savings',t:'number'},{n:'monthly_contribution',l:'Monthly Contribution',t:'number'},{n:'annual_return',l:'Annual Return (%)',t:'number'}] },
      { id: 'tax_calculator', name: 'Tax Calculator', fields: [{n:'income',l:'Annual Income',t:'number'},{n:'filing_status',l:'Status',t:'text'}] },
      { id: 'tip_calculator', name: 'Tip Calculator', fields: [{n:'bill_amount',l:'Bill Amount',t:'number'},{n:'tip_percent',l:'Tip %',t:'number'},{n:'num_people',l:'Split Between',t:'number'}] },
      { id: 'discount_calculator', name: 'Discount Calculator', fields: [{n:'original_price',l:'Original Price',t:'number'},{n:'discount_percent',l:'Discount %',t:'number'}] }
    ],
    health: [
      { id: 'bmi_calculator', name: 'BMI Calculator', fields: [{n:'weight',l:'Weight (kg)',t:'number'},{n:'height',l:'Height (cm)',t:'number'},{n:'age',l:'Age',t:'number'},{n:'gender',l:'Gender',t:'text'}] },
      { id: 'bmr_calculator', name: 'BMR Calculator', fields: [{n:'weight',l:'Weight (kg)',t:'number'},{n:'height',l:'Height (cm)',t:'number'},{n:'age',l:'Age',t:'number'},{n:'gender',l:'Gender (male/female)',t:'text'}] },
      { id: 'body_fat_calculator', name: 'Body Fat Calculator', fields: [{n:'gender',l:'Gender',t:'text'},{n:'height',l:'Height (cm)',t:'number'},{n:'waist',l:'Waist (cm)',t:'number'},{n:'neck',l:'Neck (cm)',t:'number'}] },
      { id: 'ideal_weight', name: 'Ideal Weight Calculator', fields: [{n:'height',l:'Height (cm)',t:'number'},{n:'gender',l:'Gender',t:'text'}] },
      { id: 'water_intake', name: 'Water Intake Calculator', fields: [{n:'weight',l:'Weight (kg)',t:'number'},{n:'activity_level',l:'Activity Level',t:'text'}] },
      { id: 'calorie_calculator', name: 'Calorie Calculator', fields: [{n:'weight',l:'Weight (kg)',t:'number'},{n:'height',l:'Height (cm)',t:'number'},{n:'age',l:'Age',t:'number'},{n:'activity',l:'Activity Level',t:'text'}] }
    ],
    academic: [
      { id: 'gpa_calculator', name: 'GPA Calculator', fields: [{n:'grades',l:'Grades JSON',t:'text',p:'[{"grade":"A","credits":3}]'},{n:'scale',l:'Scale',t:'text',p:'4.0'}] },
      { id: 'grade_calculator', name: 'Grade Calculator', fields: [{n:'assignments',l:'Assignments JSON',t:'text',p:'[{"score":85,"total":100,"weight":20}]'}] },
      { id: 'percentage_calculator', name: 'Percentage Calculator', fields: [{n:'value',l:'Value',t:'number'},{n:'total',l:'Total',t:'number'}] },
      { id: 'age_calculator', name: 'Age Calculator', fields: [{n:'birthdate',l:'Birthdate (YYYY-MM-DD)',t:'text'}] }
    ],
    engineering: [
      { id: 'electrical_resistance', name: 'Resistance Calculator', fields: [{n:'resistances',l:'Resistances JSON',t:'text',p:'[10,20,30]'},{n:'connection',l:'Connection (series/parallel)',t:'text'}] },
      { id: 'electrical_power', name: 'Power Calculator', fields: [{n:'voltage',l:'Voltage (V)',t:'number'},{n:'current',l:'Current (A)',t:'number'}] },
      { id: 'ohms_law', name: "Ohm's Law Calculator", fields: [{n:'voltage',l:'Voltage (V)',t:'number'},{n:'current',l:'Current (A)',t:'number'}] }
    ],
    chemistry: [
      { id: 'molecular_weight', name: 'Molecular Weight', fields: [{n:'formula',l:'Chemical Formula',t:'text',p:'H2O'}] },
      { id: 'ph_calculator', name: 'pH Calculator', fields: [{n:'concentration',l:'H+ Concentration (M)',t:'number'}] },
      { id: 'molarity_calculator', name: 'Molarity Calculator', fields: [{n:'moles',l:'Moles',t:'number'},{n:'volume',l:'Volume (L)',t:'number'}] }
    ]
  };

  const calculate = async () => {
    if (!selectedCalc) return;
    setLoading(true);
    try {
      const res = await axios.post(`${API_URL}/tools/execute`, {
        tool_id: selectedCalc.id,
        params: inputs
      });
      setResult(res.data.result);
      toast.success('✓ Calculated!');
    } catch (err) {
      toast.error('Calculation failed');
    }
    setLoading(false);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 via-blue-950 to-slate-950">
      <header className="bg-slate-900/80 backdrop-blur border-b border-slate-700 sticky top-0 z-50">
        <div className="container mx-auto px-6 py-4 flex justify-between items-center">
          <div className="flex items-center space-x-3">
            <Calculator className="w-8 h-8 text-blue-400" />
            <h1 className="text-2xl font-bold text-white">Advanced Calculators</h1>
          </div>
          <Button onClick={() => navigate('/')} className="bg-slate-800 hover:bg-slate-700 text-white border border-slate-600">
            ← Back
          </Button>
        </div>
      </header>

      <div className="container mx-auto px-6 py-8">
        {/* Category Selection */}
        <div className="flex gap-3 mb-8 overflow-x-auto pb-2">
          {categories.map(cat => (
            <button
              key={cat.id}
              onClick={() => { setActiveCategory(cat.id); setSelectedCalc(null); setResult(null); }}
              className={`flex items-center gap-2 px-6 py-3 rounded-xl font-semibold whitespace-nowrap transition-all ${
                activeCategory === cat.id
                  ? `bg-gradient-to-r ${cat.color} text-white shadow-lg scale-105`
                  : 'bg-slate-800 text-gray-400 hover:bg-slate-700'
              }`}
            >
              {cat.icon}
              {cat.name}
            </button>
          ))}
        </div>

        <div className="grid lg:grid-cols-3 gap-6">
          {/* Calculator List */}
          <div className="lg:col-span-1">
            <Card className="p-4 bg-slate-900/50 border-slate-700 backdrop-blur">
              <h3 className="text-lg font-bold text-white mb-4">
                {categories.find(c => c.id === activeCategory)?.name} Calculators
              </h3>
              <div className="space-y-2 max-h-[600px] overflow-y-auto">
                {calculators[activeCategory]?.map(calc => (
                  <button
                    key={calc.id}
                    onClick={() => { setSelectedCalc(calc); setInputs({}); setResult(null); }}
                    className={`w-full p-3 text-left rounded-lg transition-all ${
                      selectedCalc?.id === calc.id
                        ? `bg-gradient-to-r ${categories.find(c => c.id === activeCategory).color} text-white shadow-lg`
                        : 'bg-slate-800 text-gray-300 hover:bg-slate-700'
                    }`}
                  >
                    {calc.name}
                  </button>
                ))}
              </div>
            </Card>
          </div>

          {/* Calculator Interface */}
          <div className="lg:col-span-2">
            {selectedCalc ? (
              <Card className="p-8 bg-gradient-to-br from-slate-900 to-slate-800 border-slate-700 shadow-2xl">
                <h2 className="text-3xl font-bold text-white mb-6 flex items-center gap-3">
                  {categories.find(c => c.id === activeCategory)?.icon}
                  {selectedCalc.name}
                </h2>

                <div className="space-y-5 mb-8">
                  {selectedCalc.fields.map(field => (
                    <div key={field.n} className="relative">
                      <label className="block text-sm font-semibold text-gray-300 mb-2">{field.l}</label>
                      <Input
                        type={field.t}
                        placeholder={field.p || ''}
                        value={inputs[field.n] || ''}
                        onChange={(e) => setInputs({...inputs, [field.n]: e.target.value})}
                        className="bg-slate-800/50 border-slate-600 text-white text-lg py-3 focus:border-blue-500 focus:ring-2 focus:ring-blue-500/20"
                      />
                    </div>
                  ))}
                </div>

                <Button
                  onClick={calculate}
                  disabled={loading}
                  className={`w-full bg-gradient-to-r ${categories.find(c => c.id === activeCategory).color} hover:shadow-xl py-6 text-lg font-bold transition-all`}
                >
                  {loading ? '⚡ Calculating...' : '🔮 Calculate'}
                </Button>

                {result && (
                  <div className="mt-8 p-6 bg-gradient-to-br from-green-900/30 to-emerald-900/30 border-2 border-green-500/50 rounded-xl backdrop-blur">
                    <h3 className="text-2xl font-bold text-green-400 mb-4 flex items-center gap-2">
                      ✓ Results
                    </h3>
                    <div className="space-y-3">
                      {Object.entries(result).map(([key, value]) => (
                        <div key={key} className="flex justify-between items-center p-3 bg-slate-800/50 rounded-lg">
                          <span className="text-gray-300 font-medium capitalize">{key.replace(/_/g, ' ')}:</span>
                          <span className="text-white font-bold text-lg">{typeof value === 'number' ? value.toLocaleString() : value}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </Card>
            ) : (
              <Card className="p-12 bg-slate-900/50 border-slate-700 text-center backdrop-blur">
                <div className={`w-20 h-20 mx-auto mb-6 rounded-full bg-gradient-to-r ${categories.find(c => c.id === activeCategory).color} flex items-center justify-center`}>
                  <Calculator className="w-10 h-10 text-white" />
                </div>
                <h3 className="text-2xl font-bold text-white mb-2">Select a Calculator</h3>
                <p className="text-gray-400">Choose from {calculators[activeCategory]?.length || 0} calculators</p>
              </Card>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default GraphicalCalculator;