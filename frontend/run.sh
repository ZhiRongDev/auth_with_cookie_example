#!/bin/bash

echo "🎨 Starting Frontend Server..."
echo "Frontend will run on: http://localhost:5173"
echo ""
echo "Open your browser and navigate to: http://localhost:5173"
echo "Press Ctrl+C to stop the server"
echo ""

cd "$(dirname "$0")"
python3 -m http.server 5173
