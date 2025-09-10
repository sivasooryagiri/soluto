import sys
import os

# Add your app directory to sys.path
sys.path.insert(0, os.path.dirname(__file__))

# Import the Flask app instance from app.py
from app import application  # 'application' is your Flask() object in app.py
