#!/bin/bash
# Run RAGAS evaluations and generate beautiful HTML report

echo "🧪 Running RAGAS Evaluation Tests..."
echo "======================================"

# Activate virtual environment if it exists
if [ -d ".venv" ]; then
    source .venv/bin/activate
fi

# Create reports directory
mkdir -p test-reports

# Run the HTML report generator
python tests/ragas/generate_html_report.py

# Check if successful
if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Report generated successfully!"
    echo ""
    echo "Opening report in browser..."
    
    # Open based on OS
    if [[ "$OSTYPE" == "darwin"* ]]; then
        open test-reports/ragas-report.html
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        xdg-open test-reports/ragas-report.html
    else
        echo "Please open: test-reports/ragas-report.html"
    fi
else
    echo ""
    echo "❌ Report generation failed"
    exit 1
fi
