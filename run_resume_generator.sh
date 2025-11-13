#!/bin/bash
# Resume Generator Startup Script

# Change to the application directory
cd "$(dirname "$0")"

# Activate virtual environment and run the application
source venv/bin/activate
python main.py