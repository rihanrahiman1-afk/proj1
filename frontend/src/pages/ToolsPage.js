import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import axios from 'axios';
import { Button } from '../components/ui/button';
import { Card } from '../components/ui/card';
import { Input } from '../components/ui/input';
import { Label } from '../components/ui/label';
import { Textarea } from '../components/ui/textarea';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '../components/ui/select';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '../components/ui/tabs';
import { toast } from 'sonner';
import { Upload, Download, Wand2, Image as ImageIcon, FileText, Zap, Loader2 } from 'lucide-react';

const API_URL = process.env.REACT_APP_BACKEND_URL + '/api';

const ToolsPage = () => {
  const { token, user } = useAuth();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  
  // Image generation
  const [imagePrompt, setImagePrompt] = useState('');
  
  // File uploads
  const [selectedFile, setSelectedFile] = useState(null);
  const [selectedFiles, setSelectedFiles] = useState([]);
  
  // AI Chat
  const [chatMessage, setChatMessage] = useState('');
  const [chatHistory, setChatHistory] = useState([]);
  
  // Calculator
  const [calcExpression, setCalcExpression] = useState('');

  const handleImageGeneration = async () => {
    if (!imagePrompt.trim()) {
      toast.error('Please enter a prompt');
      return;
    }

    setLoading(true);
    try {
      const formData = new FormData();
      formData.append('prompt', imagePrompt);
      
      const response = await axios.post(
        `${API_URL}/tools/image/generate`,
        formData,
        { headers: { Authorization: `Bearer ${token}` } }
      );
      
      setResult(response.data);
      toast.success('Image generated successfully!');
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Failed to generate image');
    } finally {
      setLoading(false);
    }
  };

  const handleImageEnhance = async () => {
    if (!selectedFile) {
      toast.error('Please select an image');
      return;
    }

    setLoading(true);
    try {
      const formData = new FormData();
      formData.append('file', selectedFile);
      
      const response = await axios.post(
        `${API_URL}/tools/image/enhance`,
        formData,
        { headers: { Authorization: `Bearer ${token}` } }
      );
      
      setResult(response.data);
      toast.success('Image enhanced successfully!');
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Failed to enhance image');
    } finally {
      setLoading(false);
    }
  };

  const handleBackgroundRemoval = async () => {
    if (!selectedFile) {
      toast.error('Please select an image');
      return;
    }

    setLoading(true);
    try {
      const formData = new FormData();
      formData.append('file', selectedFile);
      
      const response = await axios.post(
        `${API_URL}/tools/image/remove-background`,
        formData,
        { headers: { Authorization: `Bearer ${token}` } }
      );
      
      setResult(response.data);
      toast.success('Background removed successfully!');
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Failed to remove background');
    } finally {
      setLoading(false);
    }
  };

  const handlePDFMerge = async () => {
    if (selectedFiles.length < 2) {
      toast.error('Please select at least 2 PDF files');
      return;
    }

    setLoading(true);
    try {
      const formData = new FormData();
      selectedFiles.forEach(file => formData.append('files', file));
      
      const response = await axios.post(
        `${API_URL}/tools/pdf/merge`,
        formData,
        { headers: { Authorization: `Bearer ${token}` } }
      );
      
      setResult(response.data);
      toast.success('PDFs merged successfully!');
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Failed to merge PDFs');
    } finally {
      setLoading(false);
    }
  };

  const handleAIChat = async () => {
    if (!chatMessage.trim()) {
      toast.error('Please enter a message');
      return;
    }

    setLoading(true);
    const userMessage = { role: 'user', content: chatMessage };
    setChatHistory(prev => [...prev, userMessage]);
    
    try {
      const formData = new FormData();
      formData.append('message', chatMessage);
      
      const response = await axios.post(
        `${API_URL}/tools/text/ai-chat`,
        formData,
        { headers: { Authorization: `Bearer ${token}` } }
      );
      
      const aiMessage = { role: 'assistant', content: response.data.response };
      setChatHistory(prev => [...prev, aiMessage]);
      setChatMessage('');
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Failed to get AI response');
    } finally {
      setLoading(false);
    }
  };

  const handleCalculator = async () => {
    if (!calcExpression.trim()) {
      toast.error('Please enter an expression');
      return;
    }

    setLoading(true);
    try {
      const formData = new FormData();
      formData.append('expression', calcExpression);
      
      const response = await axios.post(
        `${API_URL}/tools/calculator/scientific`,
        formData,
        { headers: { Authorization: `Bearer ${token}` } }
      );
      
      setResult(response.data);
      toast.success('Calculation complete!');
    } catch (error) {
      toast.error(error.response?.data?.detail || 'Invalid calculation');
    } finally {
      setLoading(false);
    }
  };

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
            <span className="text-sm text-gray-600">Credits: {user?.credits || 0}</span>
            <Button variant="outline" onClick={() => navigate('/dashboard')} data-testid="dashboard-nav-btn">
              Dashboard
            </Button>
          </div>
        </div>
      </header>

      <div className="container mx-auto px-6 py-8">
        <h1 className="text-4xl font-bold text-gray-900 mb-8" data-testid="tools-title">AI Tools</h1>

        <Tabs defaultValue="image-gen" className="w-full">
          <TabsList className="mb-8 flex-wrap h-auto gap-2">
            <TabsTrigger value="image-gen" data-testid="tab-image-gen">Image Generator</TabsTrigger>
            <TabsTrigger value="image-edit" data-testid="tab-image-edit">Image Editor</TabsTrigger>
            <TabsTrigger value="pdf" data-testid="tab-pdf">PDF Tools</TabsTrigger>
            <TabsTrigger value="ai-chat" data-testid="tab-ai-chat">AI Chat</TabsTrigger>
            <TabsTrigger value="calculator" data-testid="tab-calculator">Calculator</TabsTrigger>
          </TabsList>

          {/* Image Generation */}
          <TabsContent value="image-gen">
            <Card className="p-6" data-testid="image-gen-card">
              <h3 className="text-2xl font-semibold mb-4 flex items-center">
                <Wand2 className="w-6 h-6 mr-2 text-blue-600" />
                AI Image Generator
              </h3>
              <div className="space-y-4">
                <div>
                  <Label>Prompt</Label>
                  <Textarea
                    placeholder="Describe the image you want to generate..."
                    value={imagePrompt}
                    onChange={(e) => setImagePrompt(e.target.value)}
                    className="mt-2"
                    rows={4}
                    data-testid="image-prompt-input"
                  />
                </div>
                <Button 
                  onClick={handleImageGeneration} 
                  disabled={loading}
                  className="bg-gradient-to-r from-blue-500 to-purple-600"
                  data-testid="generate-image-btn"
                >
                  {loading ? <Loader2 className="w-4 h-4 mr-2 animate-spin" /> : <Wand2 className="w-4 h-4 mr-2" />}
                  Generate Image
                </Button>

                {result?.image_base64 && (
                  <div className="mt-6" data-testid="generated-image-result">
                    <h4 className="font-semibold mb-2">Generated Image:</h4>
                    <img src={`data:image/png;base64,${result.image_base64}`} alt="Generated" className="max-w-full rounded-lg" />
                  </div>
                )}
                {result?.message && (
                  <div className="mt-4 p-4 bg-yellow-50 border border-yellow-200 rounded-lg" data-testid="free-tier-message">
                    <p className="text-yellow-800">{result.message}</p>
                  </div>
                )}
              </div>
            </Card>
          </TabsContent>

          {/* Image Editing */}
          <TabsContent value="image-edit">
            <Card className="p-6" data-testid="image-edit-card">
              <h3 className="text-2xl font-semibold mb-4 flex items-center">
                <ImageIcon className="w-6 h-6 mr-2 text-purple-600" />
                Image Tools
              </h3>
              <div className="space-y-4">
                <div>
                  <Label>Upload Image</Label>
                  <Input
                    type="file"
                    accept="image/*"
                    onChange={(e) => setSelectedFile(e.target.files[0])}
                    className="mt-2"
                    data-testid="image-upload-input"
                  />
                </div>
                <div className="flex gap-4">
                  <Button 
                    onClick={handleImageEnhance} 
                    disabled={loading}
                    variant="outline"
                    data-testid="enhance-image-btn"
                  >
                    {loading ? <Loader2 className="w-4 h-4 mr-2 animate-spin" /> : null}
                    Enhance Image
                  </Button>
                  <Button 
                    onClick={handleBackgroundRemoval} 
                    disabled={loading}
                    variant="outline"
                    data-testid="remove-bg-btn"
                  >
                    {loading ? <Loader2 className="w-4 h-4 mr-2 animate-spin" /> : null}
                    Remove Background
                  </Button>
                </div>

                {result?.image_base64 && (
                  <div className="mt-6" data-testid="processed-image-result">
                    <h4 className="font-semibold mb-2">Result:</h4>
                    <img src={`data:image/png;base64,${result.image_base64}`} alt="Processed" className="max-w-full rounded-lg" />
                  </div>
                )}
              </div>
            </Card>
          </TabsContent>

          {/* PDF Tools */}
          <TabsContent value="pdf">
            <Card className="p-6" data-testid="pdf-tools-card">
              <h3 className="text-2xl font-semibold mb-4 flex items-center">
                <FileText className="w-6 h-6 mr-2 text-green-600" />
                PDF Tools
              </h3>
              <div className="space-y-4">
                <div>
                  <Label>Upload PDF Files</Label>
                  <Input
                    type="file"
                    accept=".pdf"
                    multiple
                    onChange={(e) => setSelectedFiles(Array.from(e.target.files))}
                    className="mt-2"
                    data-testid="pdf-upload-input"
                  />
                  {selectedFiles.length > 0 && (
                    <p className="text-sm text-gray-600 mt-2">{selectedFiles.length} file(s) selected</p>
                  )}
                </div>
                <Button 
                  onClick={handlePDFMerge} 
                  disabled={loading}
                  variant="outline"
                  data-testid="merge-pdf-btn"
                >
                  {loading ? <Loader2 className="w-4 h-4 mr-2 animate-spin" /> : null}
                  Merge PDFs
                </Button>

                {result?.pdf_base64 && (
                  <div className="mt-6" data-testid="pdf-result">
                    <h4 className="font-semibold mb-2">PDF Ready for Download</h4>
                    <a
                      href={`data:application/pdf;base64,${result.pdf_base64}`}
                      download="merged.pdf"
                      className="inline-flex items-center px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700"
                    >
                      <Download className="w-4 h-4 mr-2" />
                      Download PDF
                    </a>
                  </div>
                )}
              </div>
            </Card>
          </TabsContent>

          {/* AI Chat */}
          <TabsContent value="ai-chat">
            <Card className="p-6" data-testid="ai-chat-card">
              <h3 className="text-2xl font-semibold mb-4 flex items-center">
                <Zap className="w-6 h-6 mr-2 text-yellow-600" />
                AI Chat Assistant
              </h3>
              
              <div className="space-y-4">
                <div className="h-96 overflow-y-auto border border-gray-200 rounded-lg p-4 bg-gray-50" data-testid="chat-history">
                  {chatHistory.length === 0 ? (
                    <p className="text-gray-500 text-center py-12">Start a conversation...</p>
                  ) : (
                    chatHistory.map((msg, index) => (
                      <div key={index} className={`mb-4 ${msg.role === 'user' ? 'text-right' : 'text-left'}`}>
                        <div className={`inline-block px-4 py-2 rounded-lg ${msg.role === 'user' ? 'bg-blue-600 text-white' : 'bg-white border border-gray-200'}`}>
                          {msg.content}
                        </div>
                      </div>
                    ))
                  )}
                </div>
                
                <div className="flex gap-2">
                  <Input
                    placeholder="Type your message..."
                    value={chatMessage}
                    onChange={(e) => setChatMessage(e.target.value)}
                    onKeyPress={(e) => e.key === 'Enter' && handleAIChat()}
                    data-testid="chat-input"
                  />
                  <Button onClick={handleAIChat} disabled={loading} data-testid="send-chat-btn">
                    {loading ? <Loader2 className="w-4 h-4 animate-spin" /> : 'Send'}
                  </Button>
                </div>
              </div>
            </Card>
          </TabsContent>

          {/* Calculator */}
          <TabsContent value="calculator">
            <Card className="p-6" data-testid="calculator-card">
              <h3 className="text-2xl font-semibold mb-4">Scientific Calculator</h3>
              <div className="space-y-4">
                <div>
                  <Label>Expression</Label>
                  <Input
                    placeholder="e.g., 2 + 2 * 3"
                    value={calcExpression}
                    onChange={(e) => setCalcExpression(e.target.value)}
                    className="mt-2"
                    data-testid="calc-input"
                  />
                </div>
                <Button onClick={handleCalculator} disabled={loading} data-testid="calculate-btn">
                  {loading ? <Loader2 className="w-4 h-4 mr-2 animate-spin" /> : null}
                  Calculate
                </Button>

                {result?.result !== undefined && (
                  <div className="mt-6 p-4 bg-green-50 border border-green-200 rounded-lg" data-testid="calc-result">
                    <p className="text-lg"><strong>Result:</strong> {result.result}</p>
                  </div>
                )}
              </div>
            </Card>
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
};

export default ToolsPage;