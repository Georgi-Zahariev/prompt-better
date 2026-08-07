#!/bin/bash

echo "🚀 Starting Prompt Better Application..."
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 16 or higher."
    exit 1
fi

echo "✅ Prerequisites check passed"
echo ""

# Clean up old backend venv if it exists
if [ -d "backend/venv" ]; then
    echo "⚠️  Found old virtual environment in backend/, removing..."
    rm -rf backend/venv
    echo "✅ Cleaned up old virtual environment"
fi

# Create virtual environment at root level if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment at root level..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Backend setup
echo "📦 Setting up backend..."
cd backend
pip install -q -r requirements.txt

echo "🔧 Starting backend server on http://localhost:8000"
python main.py &
BACKEND_PID=$!

cd ..

# Frontend setup
echo "📦 Setting up frontend..."
cd frontend

if [ ! -d "node_modules" ]; then
    echo "Installing frontend dependencies..."
    npm install
fi

echo "🎨 Starting frontend server on http://localhost:5173"
npm run dev &
FRONTEND_PID=$!

cd ..

echo ""
echo "✅ Application is running!"
echo "   Frontend: http://localhost:5173"
echo "   Backend:  http://localhost:8000"
echo ""
echo "Press Ctrl+C to stop both servers"

# Cleanup function
cleanup() {
    echo ""
    echo "🛑 Stopping servers..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    exit 0
}

trap cleanup INT

# Wait for both processes
wait
