#!/bin/bash
# Setup script for RAGAS testing

echo "🔧 Setting up RAGAS testing environment..."
echo "=========================================="

# Check if .venv exists, create if not
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "To run RAGAS tests:"
echo "  1. Activate venv: source .venv/bin/activate"
echo "  2. Run tests: pytest tests/ragas/test_ragas_evaluation.py -v -s"
echo ""
echo "Or use the convenience script:"
echo "  ./run_ragas_with_report.sh"
