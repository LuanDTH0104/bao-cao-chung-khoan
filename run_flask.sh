#!/bin/bash
# Start Stock Report Dashboard - Flask App
# Script để chạy Flask app trên macOS/Linux

echo ""
echo "==============================================="
echo "  STOCK REPORT DASHBOARD - FLASK APPLICATION"
echo "==============================================="
echo ""

cd "$(dirname "$0")"

echo "Checking Python environment..."
source .venv/bin/activate

if [ $? -ne 0 ]; then
    echo "Error: Cannot activate virtual environment"
    exit 1
fi

echo "✓ Python environment activated"
echo ""
echo "Starting Flask Application..."
echo "================================================"
echo "📱 Web Dashboard: http://localhost:5000"
echo "📊 Management: http://localhost:5000/groups"
echo "================================================"
echo ""

python app.py
