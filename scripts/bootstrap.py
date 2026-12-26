"""Dispatch Furbai setup to the selected bootstrap version.
Preserve the interpreter, arguments, signals and exit status across exec.
"""
import os
from pathlib import Path
import sys

version = Path(__file__).with_name("bootstrap-v1.py")
os.execv(sys.executable, [sys.executable, "-B", str(version), *sys.argv[1:]])
