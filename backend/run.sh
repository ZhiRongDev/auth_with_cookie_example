#!/bin/bash

echo "🚀 Starting FastAPI Backend Server..."
echo "Backend will run on: http://localhost:8000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

cd "$(dirname "$0")"
pip install -r requirements.txt --break-system-packages -q
python main.py
