#!/bin/bash
# Start the nanochat 3D Presentation Server

echo "============================================================"
echo "🚀 Starting nanochat 3D Presentation Server"
echo "============================================================"
echo ""

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed"
    exit 1
fi

# Check if required packages are installed
echo "📦 Checking dependencies..."
python3 -c "import fastapi, uvicorn" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "⚠️  Installing required packages..."
    python3 -m pip install fastapi uvicorn --user
    if [ $? -ne 0 ]; then
        echo "❌ Error: Failed to install dependencies"
        exit 1
    fi
    echo "✅ Dependencies installed successfully"
else
    echo "✅ Dependencies already installed"
fi

echo ""
echo "============================================================"
echo "🌐 Starting server at http://localhost:8001"
echo "============================================================"
echo ""
echo "📖 Controls:"
echo "   • Arrow Keys / Space: Navigate sections"
echo "   • Mouse: Interactive camera movement"
echo "   • R: Reset camera view"
echo "   • Buttons: Previous/Next/Reset"
echo ""
echo "🛑 Press Ctrl+C to stop the server"
echo ""
echo "============================================================"
echo ""

# Start the server
cd "$(dirname "$0")"
python3 -m scripts.presentation_server
