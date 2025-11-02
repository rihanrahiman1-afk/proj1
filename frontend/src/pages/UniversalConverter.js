import React, { useState } from 'react';
import { Card } from '../components/ui/card';
import { Button } from '../components/ui/button';
import { Input } from '../components/ui/input';
import { useNavigate } from 'react-router-dom';
import { Upload, FileType, Download, ArrowRight, Sparkles, Zap, Shield } from 'lucide-react';
import axios from 'axios';
import { toast } from 'sonner';

const API_URL = process.env.REACT_APP_BACKEND_URL + '/api';

const UniversalConverter = () => {
  const navigate = useNavigate();
  const [selectedFile, setSelectedFile] = useState(null);
  const [targetFormat, setTargetFormat] = useState('');
  const [converting, setConverting] = useState(false);
  const [result, setResult] = useState(null);

  const popularFormats = {
    'Documents': ['pdf', 'docx', 'txt', 'xlsx', 'pptx', 'odt', 'rtf'],
    'Images': ['jpg', 'png', 'gif', 'webp', 'svg', 'bmp', 'ico', 'heic'],
    'Videos': ['mp4', 'avi', 'mov', 'mkv', 'webm', 'flv', 'wmv'],
    'Audio': ['mp3', 'wav', 'flac', 'aac', 'ogg', 'm4a', 'wma'],
    'Archives': ['zip', 'rar', '7z', 'tar', 'gz'],
    'Data': ['json', 'xml', 'csv', 'yaml', 'sql']
  };

  const handleFileSelect = (event) => {
    const file = event.target.files[0];
    if (file) {
      setSelectedFile(file);
      toast.success(`File selected: ${file.name}`);
    }
  };

  const handleConvert = async () => {
    if (!selectedFile || !targetFormat) {
      toast.error('Please select a file and target format');
      return;
    }

    setConverting(true);
    setResult(null);

    try {
      // Convert file to base64
      const reader = new FileReader();
      reader.onload = async (e) => {
        const base64 = e.target.result.split(',')[1];
        
        const response = await axios.post(`${API_URL}/tools/execute`, {
          tool_id: 'universal_converter',
          params: {
            file_data: base64,
            filename: selectedFile.name,
            target_format: targetFormat
          }
        });

        if (response.data.result) {
          setResult(response.data.result);
          toast.success('Conversion completed!');
        } else {
          toast.error('Conversion failed');
        }
        setConverting(false);
      };

      reader.readAsDataURL(selectedFile);
    } catch (error) {
      console.error('Conversion error:', error);
      toast.error('Conversion failed: ' + (error.response?.data?.detail || error.message));
      setConverting(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      {/* Header */}
      <header className="bg-slate-800 border-b border-slate-700 sticky top-0 z-50">
        <div className="container mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <FileType className="w-8 h-8 text-purple-500" />
            <h1 className="text-2xl font-bold text-white">Universal File Converter</h1>
          </div>
          <div className="flex items-center space-x-4">
            <Button variant="outline" onClick={() => navigate('/')} className="border-purple-500 text-white">
              Back to Home
            </Button>
          </div>
        </div>
      </header>

      <div className="container mx-auto px-6 py-12">
        {/* Main Converter Card */}
        <Card className="p-8 bg-slate-800 border-slate-700 max-w-4xl mx-auto mb-8">
          <div className="text-center mb-8">
            <h2 className="text-3xl font-bold text-white mb-3">
              Convert Any File Format
            </h2>
            <p className="text-gray-400">
              Support for 2000+ file formats including documents, images, videos, audio, and more
            </p>
          </div>

          {/* File Upload Area */}
          <div className="mb-8">
            <label className="block">
              <div className={`border-2 border-dashed rounded-lg p-12 text-center cursor-pointer transition-all ${
                selectedFile ? 'border-green-500 bg-green-500/10' : 'border-gray-600 hover:border-purple-500 bg-slate-700/50'
              }`}>
                <input 
                  type="file" 
                  className="hidden" 
                  onChange={handleFileSelect}
                  accept="*/*"
                />
                <Upload className={`w-16 h-16 mx-auto mb-4 ${selectedFile ? 'text-green-500' : 'text-gray-400'}`} />
                {selectedFile ? (
                  <>
                    <p className="text-white font-semibold text-lg mb-2">{selectedFile.name}</p>
                    <p className="text-green-400">File size: {(selectedFile.size / 1024).toFixed(2)} KB</p>
                    <Button 
                      variant="outline" 
                      className="mt-4 border-purple-500 text-purple-400"
                      onClick={(e) => {
                        e.preventDefault();
                        setSelectedFile(null);
                      }}
                    >
                      Change File
                    </Button>
                  </>
                ) : (
                  <>
                    <p className="text-white font-semibold text-lg mb-2">Click to upload or drag and drop</p>
                    <p className="text-gray-400">Any file type supported</p>
                  </>
                )}
              </div>
            </label>
          </div>

          {/* Target Format Selection */}
          <div className="mb-8">
            <label className="text-white font-semibold block mb-3">Convert to:</label>
            <Input 
              placeholder="Enter target format (e.g., pdf, jpg, mp4, mp3)..."
              value={targetFormat}
              onChange={(e) => setTargetFormat(e.target.value.toLowerCase())}
              className="bg-slate-700 text-white border-slate-600 text-lg p-6"
            />
          </div>

          {/* Popular Formats */}
          <div className="mb-8">
            <h3 className="text-white font-semibold mb-4">Popular Formats:</h3>
            <div className="space-y-4">
              {Object.entries(popularFormats).map(([category, formats]) => (
                <div key={category}>
                  <p className="text-gray-400 text-sm mb-2">{category}</p>
                  <div className="flex flex-wrap gap-2">
                    {formats.map((format) => (
                      <Button
                        key={format}
                        size="sm"
                        variant="outline"
                        className="border-purple-500 text-purple-400 hover:bg-purple-500 hover:text-white"
                        onClick={() => setTargetFormat(format)}
                      >
                        {format}
                      </Button>
                    ))}
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Convert Button */}
          <Button 
            className="w-full bg-gradient-to-r from-purple-600 to-blue-600 hover:from-purple-700 hover:to-blue-700 py-6 text-lg font-semibold"
            onClick={handleConvert}
            disabled={!selectedFile || !targetFormat || converting}
          >
            {converting ? (
              <>
                <Sparkles className="w-5 h-5 mr-2 animate-spin" />
                Converting...
              </>
            ) : (
              <>
                Convert File <ArrowRight className="w-5 h-5 ml-2" />
              </>
            )}
          </Button>
        </Card>

        {/* Result Card */}
        {result && (
          <Card className="p-6 bg-slate-800 border-slate-700 max-w-4xl mx-auto">
            <div className="text-center">
              <h3 className="text-2xl font-bold text-white mb-4">✅ Conversion Complete!</h3>
              
              <div className="bg-slate-700 rounded-lg p-6 mb-6">
                <div className="grid md:grid-cols-2 gap-4 text-left">
                  <div>
                    <p className="text-gray-400 text-sm">Original File:</p>
                    <p className="text-white font-semibold">{result.original_file}</p>
                  </div>
                  <div>
                    <p className="text-gray-400 text-sm">Converted File:</p>
                    <p className="text-white font-semibold">{result.converted_file}</p>
                  </div>
                  <div>
                    <p className="text-gray-400 text-sm">Source Format:</p>
                    <p className="text-purple-400 font-semibold uppercase">{result.source_format}</p>
                  </div>
                  <div>
                    <p className="text-gray-400 text-sm">Target Format:</p>
                    <p className="text-green-400 font-semibold uppercase">{result.target_format}</p>
                  </div>
                </div>
              </div>

              {result.mock_mode && (
                <div className="p-4 bg-yellow-900/30 border border-yellow-500 rounded-lg mb-6">
                  <p className="text-yellow-300 text-sm">
                    ⚠️ {result.message}
                  </p>
                </div>
              )}

              <div className="flex gap-4 justify-center">
                <Button 
                  className="bg-green-600 hover:bg-green-700"
                  disabled={result.mock_mode}
                >
                  <Download className="w-5 h-5 mr-2" />
                  Download File
                </Button>
                <Button 
                  variant="outline"
                  className="border-purple-500 text-purple-400"
                  onClick={() => {
                    setSelectedFile(null);
                    setTargetFormat('');
                    setResult(null);
                  }}
                >
                  Convert Another File
                </Button>
              </div>
            </div>
          </Card>
        )}

        {/* Features Section */}
        <div className="mt-12 grid md:grid-cols-3 gap-6 max-w-4xl mx-auto">
          <Card className="p-6 bg-slate-800 border-slate-700 text-center">
            <Sparkles className="w-12 h-12 text-purple-500 mx-auto mb-3" />
            <h3 className="text-white font-semibold mb-2">2000+ Formats</h3>
            <p className="text-gray-400 text-sm">
              Support for virtually any file format you can think of
            </p>
          </Card>

          <Card className="p-6 bg-slate-800 border-slate-700 text-center">
            <Zap className="w-12 h-12 text-blue-500 mx-auto mb-3" />
            <h3 className="text-white font-semibold mb-2">Fast Processing</h3>
            <p className="text-gray-400 text-sm">
              Lightning-fast conversion powered by advanced algorithms
            </p>
          </Card>

          <Card className="p-6 bg-slate-800 border-slate-700 text-center">
            <Shield className="w-12 h-12 text-green-500 mx-auto mb-3" />
            <h3 className="text-white font-semibold mb-2">Secure & Private</h3>
            <p className="text-gray-400 text-sm">
              Your files are processed securely and deleted after conversion
            </p>
          </Card>
        </div>
      </div>
    </div>
  );
};

export default UniversalConverter;
