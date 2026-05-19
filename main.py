import sys
import os

# Add src directory to path so we can import campus_python package
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from campus_python.main import run

if __name__ == "__main__":
    run()

