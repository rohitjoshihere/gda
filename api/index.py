"""
Vercel Serverless Function Entry Point for GDA
"""

import sys
import os

# Add parent directory to path to import app modules
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app import app

# Vercel serverless function handler
def handler(request, context):
    return app(request, context)

# For local testing
if __name__ == "__main__":
    app.run()
