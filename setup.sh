#!/bin/bash
echo "🎯 Voice Cloning System Setup"
echo "============================="

# Check Python version
python3 --version
if [ $? -ne 0 ]; then
    echo "❌ Python not found. Please install Python 3.8-3.11"
    exit 1
fi

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv voice_pro_env

# Activate environment
echo "Activating environment..."
source voice_pro_env/bin/activate

# Install requirements
echo "Installing requirements..."
pip install --upgrade pip
pip install -r requirements.txt

# Download model
echo "Downloading XTTS v2 model (this may take 10-30 minutes)..."
python src/setup.py

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Setup failed! Check errors above."
    exit 1
fi

echo ""
echo "✅ Setup completed!"
echo ""
echo "🚀 To start the application:"
echo "   source voice_pro_env/bin/activate"
echo "   python app.py"