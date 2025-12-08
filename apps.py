#!/usr/bin/env python
"""
Shortcut to run the entire project
Usage: python apps.py
"""
import subprocess
import sys

if __name__ == '__main__':
    subprocess.run([sys.executable, 'run.py'])
