#!/bin/bash

# ToolHub AI Deployment Script

echo "🚀 Starting ToolHub AI Deployment..."

# Check if .env files exist
if [ ! -f "backend/.env" ]; then
    echo "⚠️  Backend .env not found. Copying from .env.example..."
    cp backend/.env.example backend/.env
    echo "⚠️  Please edit backend/.env with your configuration"
fi

if [ ! -f "frontend/.env" ]; then
    echo "⚠️  Frontend .env not found. Copying from .env.example..."
    cp frontend/.env.example frontend/.env
    echo "⚠️  Please edit frontend/.env with your configuration"
fi

# Install backend dependencies
echo "📦 Installing backend dependencies..."
cd backend
pip install -r requirements.txt
cd ..

# Install frontend dependencies
echo "📦 Installing frontend dependencies..."
cd frontend
yarn install
cd ..

echo "✅ Installation complete!"
echo ""
echo "To start the application:"
echo "1. Start MongoDB: mongod --dbpath ./data/db"
echo "2. Start Backend: cd backend && uvicorn server:app --reload --host 0.0.0.0 --port 8001"
echo "3. Start Frontend: cd frontend && yarn start"
echo ""
echo "Or use Docker: docker-compose up -d"
