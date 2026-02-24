#!/bin/bash
# Run RAGAS tests and generate detailed reports

echo "🧪 Running RAGAS Evaluation Tests..."
echo "======================================"

# Activate virtual environment
if [ -d ".venv" ]; then
    echo "Activating virtual environment..."
    source .venv/bin/activate
else
    echo "❌ Virtual environment not found!"
    echo "Run ./setup_ragas.sh first"
    exit 1
fi

# Check if dependencies are installed
python -c "import ragas" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ RAGAS not installed!"
    echo "Run ./setup_ragas.sh first"
    exit 1
fi

# Create reports directory
mkdir -p test-reports

# Run RAGAS tests with HTML report
.venv/bin/pytest tests/ragas/test_ragas_evaluation.py \
    -v \
    --html=test-reports/ragas-report.html \
    --self-contained-html \
    --tb=short \
    -s

echo ""
echo "✅ Tests complete!"
echo "📊 View report: test-reports/ragas-report.html"
echo ""
echo "To open the report:"
echo "  open test-reports/ragas-report.html"

