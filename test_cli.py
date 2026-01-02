#!/usr/bin/env python3
"""
Test the CLI functionality.
"""

import subprocess
import sys
import os

def test_cli():
    """Test basic CLI functionality."""
    print("Testing CLI functionality...")

    # Test help command
    result = subprocess.run([sys.executable, "main.py", "--help"],
                          capture_output=True, text=True)
    print(f"Help command exit code: {result.returncode}")
    if result.returncode == 0:
        print("✓ Help command works")
    else:
        print(f"✗ Help command failed: {result.stderr}")

    # Test add command (without arguments to see error handling)
    result = subprocess.run([sys.executable, "main.py"],
                          capture_output=True, text=True)
    print(f"No command exit code: {result.returncode}")
    if result.returncode != 0:
        print("✓ Proper error when no command provided")
    else:
        print("✗ Should have failed with no command")

if __name__ == "__main__":
    test_cli()