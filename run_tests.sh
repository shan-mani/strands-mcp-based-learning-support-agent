#!/bin/bash

# Script to run tests using local .venv

# Activate virtual environment
source .venv/bin/activate

# Run unit tests (fast, no API calls)
echo "=========================================="
echo "Running Unit Tests"
echo "=========================================="
pytest tests/unit/ -v

# Ask before running RAGAS tests (they cost money)
echo ""
echo "=========================================="
echo "RAGAS Tests (requires API key, costs $)"
echo "=========================================="
read -p "Run RAGAS tests? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]
then
    pytest tests/ragas/ -v -m ragas
fi

echo ""
echo "Done!"
