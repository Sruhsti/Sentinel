import pytest
import sys
import os

def main():
    """Run the test suite."""
    print("Running UI Sentinel Test Suite...")
    
    # Add current directory to path so imports work
    sys.path.append(os.getcwd())
    
    # Run pytest
    # -v: verbose
    # -s: allow stdout (for debugging)
    exit_code = pytest.main(["-v", "-s", "tests/"])
    
    sys.exit(exit_code)

if __name__ == "__main__":
    main()

