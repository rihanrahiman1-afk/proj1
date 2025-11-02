import React, { useState } from 'react';
import { Card } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Input } from '../components/ui/input';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '../components/ui/tabs';
import { Calculator, Plus, Minus, X, Divide, Equal } from 'lucide-react';

const ScientificCalculator = () => {
  const [display, setDisplay] = useState('0');
  const [memory, setMemory] = useState(0);
  const [mode, setMode] = useState('basic'); // basic, scientific, graphing

  const handleNumber = (num) => {
    setDisplay(display === '0' ? String(num) : display + num);
  };

  const handleOperation = (op) => {
    setDisplay(display + op);
  };

  const calculate = () => {
    try {
      const result = eval(display.replace('×', '*').replace('÷', '/'));
      setDisplay(String(result));
    } catch {
      setDisplay('Error');
    }
  };

  const clear = () => setDisplay('0');

  const scientificFunctions = [
    { label: 'sin', func: (x) => Math.sin(x) },
    { label: 'cos', func: (x) => Math.cos(x) },
    { label: 'tan', func: (x) => Math.tan(x) },
    { label: 'log', func: (x) => Math.log10(x) },
    { label: 'ln', func: (x) => Math.log(x) },
    { label: '√', func: (x) => Math.sqrt(x) },
    { label: 'x²', func: (x) => x * x },
    { label: 'xʸ', func: null },
    { label: 'π', value: Math.PI },
    { label: 'e', value: Math.E },
  ];

  const CalcButton = ({ children, onClick, className = '', variant = 'default' }) => (
    <Button
      onClick={onClick}
      className={`h-16 text-lg font-semibold transition-all hover:scale-105 ${className}`}
      variant={variant}
      data-testid={`calc-btn-${children}`}
    >
      {children}
    </Button>
  );

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 p-6">
      <div className="max-w-6xl mx-auto">
        <div className="mb-6 text-center">
          <h1 className="text-4xl font-bold text-white mb-2" data-testid="calc-title">
            <Calculator className="inline-block w-10 h-10 mr-3" />
            Scientific Calculator Pro
          </h1>
          <p className="text-gray-300">Advanced calculations with graphing capabilities</p>
        </div>

        <Tabs value={mode} onValueChange={setMode} className="w-full">
          <TabsList className="grid w-full grid-cols-3 mb-6 bg-slate-800">
            <TabsTrigger value="basic" data-testid="tab-basic">Basic</TabsTrigger>
            <TabsTrigger value="scientific" data-testid="tab-scientific">Scientific</TabsTrigger>
            <TabsTrigger value="graphing" data-testid="tab-graphing">Graphing</TabsTrigger>
          </TabsList>

          <TabsContent value="basic">
            <Card className="p-6 bg-slate-800 border-slate-700">
              {/* Display */}
              <div className="mb-6 p-6 bg-slate-900 rounded-lg border-2 border-blue-500">
                <div className="text-right text-4xl font-mono text-white break-all" data-testid="calc-display">
                  {display}
                </div>
              </div>

              {/* Basic Calculator Grid */}
              <div className="grid grid-cols-4 gap-3">
                <CalcButton onClick={clear} variant="destructive" className="col-span-2">AC</CalcButton>
                <CalcButton onClick={() => setDisplay(display.slice(0, -1))} variant="secondary">DEL</CalcButton>
                <CalcButton onClick={() => handleOperation('÷')} variant="secondary">÷</CalcButton>

                <CalcButton onClick={() => handleNumber(7)}>7</CalcButton>
                <CalcButton onClick={() => handleNumber(8)}>8</CalcButton>
                <CalcButton onClick={() => handleNumber(9)}>9</CalcButton>
                <CalcButton onClick={() => handleOperation('×')} variant="secondary">×</CalcButton>

                <CalcButton onClick={() => handleNumber(4)}>4</CalcButton>
                <CalcButton onClick={() => handleNumber(5)}>5</CalcButton>
                <CalcButton onClick={() => handleNumber(6)}>6</CalcButton>
                <CalcButton onClick={() => handleOperation('-')} variant="secondary">−</CalcButton>

                <CalcButton onClick={() => handleNumber(1)}>1</CalcButton>
                <CalcButton onClick={() => handleNumber(2)}>2</CalcButton>
                <CalcButton onClick={() => handleNumber(3)}>3</CalcButton>
                <CalcButton onClick={() => handleOperation('+')} variant="secondary">+</CalcButton>

                <CalcButton onClick={() => handleNumber(0)} className="col-span-2">0</CalcButton>
                <CalcButton onClick={() => handleNumber('.')}>.</CalcButton>
                <CalcButton onClick={calculate} className="bg-blue-600 hover:bg-blue-700">=</CalcButton>
              </div>
            </Card>
          </TabsContent>

          <TabsContent value="scientific">
            <Card className="p-6 bg-slate-800 border-slate-700">
              {/* Display */}
              <div className="mb-6 p-6 bg-slate-900 rounded-lg border-2 border-purple-500">
                <div className="text-right text-4xl font-mono text-white break-all" data-testid="sci-calc-display">
                  {display}
                </div>
              </div>

              <div className="grid grid-cols-2 gap-6">
                {/* Scientific Functions */}
                <div>
                  <h3 className="text-white font-semibold mb-3">Scientific Functions</h3>
                  <div className="grid grid-cols-2 gap-2">
                    {scientificFunctions.map((fn, idx) => (
                      <CalcButton
                        key={idx}
                        onClick={() => {
                          if (fn.value !== undefined) {
                            setDisplay(String(fn.value));
                          } else if (fn.func) {
                            try {
                              const result = fn.func(parseFloat(display));
                              setDisplay(String(result));
                            } catch {
                              setDisplay('Error');
                            }
                          }
                        }}
                        variant="outline"
                        className="bg-purple-900 hover:bg-purple-800 text-white"
                      >
                        {fn.label}
                      </CalcButton>
                    ))}
                  </div>
                </div>

                {/* Number Pad */}
                <div>
                  <h3 className="text-white font-semibold mb-3">Number Pad</h3>
                  <div className="grid grid-cols-4 gap-2">
                    <CalcButton onClick={clear} variant="destructive" className="col-span-2">AC</CalcButton>
                    <CalcButton onClick={() => setDisplay(display.slice(0, -1))} variant="secondary">DEL</CalcButton>
                    <CalcButton onClick={() => handleOperation('÷')} variant="secondary">÷</CalcButton>

                    {[7, 8, 9].map(n => <CalcButton key={n} onClick={() => handleNumber(n)}>{n}</CalcButton>)}
                    <CalcButton onClick={() => handleOperation('×')} variant="secondary">×</CalcButton>

                    {[4, 5, 6].map(n => <CalcButton key={n} onClick={() => handleNumber(n)}>{n}</CalcButton>)}
                    <CalcButton onClick={() => handleOperation('-')} variant="secondary">−</CalcButton>

                    {[1, 2, 3].map(n => <CalcButton key={n} onClick={() => handleNumber(n)}>{n}</CalcButton>)}
                    <CalcButton onClick={() => handleOperation('+')} variant="secondary">+</CalcButton>

                    <CalcButton onClick={() => handleNumber(0)} className="col-span-2">0</CalcButton>
                    <CalcButton onClick={() => handleNumber('.')}>.</CalcButton>
                    <CalcButton onClick={calculate} className="bg-blue-600 hover:bg-blue-700">=</CalcButton>
                  </div>
                </div>
              </div>
            </Card>
          </TabsContent>

          <TabsContent value="graphing">
            <Card className="p-6 bg-slate-800 border-slate-700">
              <div className="space-y-4">
                <div>
                  <label className="text-white font-semibold block mb-2">Enter function (e.g., x^2, sin(x))</label>
                  <Input 
                    className="bg-slate-900 text-white border-green-500 text-lg"
                    placeholder="f(x) = "
                    data-testid="graph-function-input"
                  />
                </div>
                
                <div className="aspect-square bg-slate-900 rounded-lg border-2 border-green-500 flex items-center justify-center">
                  <svg viewBox="-10 -10 20 20" className="w-full h-full">
                    {/* Grid */}
                    <line x1="-10" y1="0" x2="10" y2="0" stroke="#444" strokeWidth="0.1" />
                    <line x1="0" y1="-10" x2="0" y2="10" stroke="#444" strokeWidth="0.1" />
                    
                    {/* Sample parabola */}
                    <path
                      d="M -5,12.5 Q 0,-5 5,12.5"
                      stroke="#3b82f6"
                      strokeWidth="0.2"
                      fill="none"
                    />
                  </svg>
                </div>

                <div className="grid grid-cols-3 gap-3">
                  <Button className="bg-green-600 hover:bg-green-700">Plot</Button>
                  <Button variant="outline" className="border-green-500 text-white">Zoom In</Button>
                  <Button variant="outline" className="border-green-500 text-white">Zoom Out</Button>
                </div>
              </div>
            </Card>
          </TabsContent>
        </Tabs>

        {/* Quick Actions */}
        <Card className="mt-6 p-4 bg-slate-800 border-slate-700">
          <h3 className="text-white font-semibold mb-3">Quick Calculators</h3>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
            <Button variant="outline" className="border-blue-500 text-white">BMI Calculator</Button>
            <Button variant="outline" className="border-purple-500 text-white">Loan Calculator</Button>
            <Button variant="outline" className="border-green-500 text-white">Unit Converter</Button>
            <Button variant="outline" className="border-orange-500 text-white">Currency</Button>
          </div>
        </Card>
      </div>
    </div>
  );
};

export default ScientificCalculator;