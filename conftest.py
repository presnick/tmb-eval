"""Put this package dir on sys.path so the flat modules import by filename.

The directory name (`2026-eval`) is not a valid Python package name, so the
modules here are treated as top-level modules on sys.path rather than a package.
pytest's rootdir insertion usually handles this, but we make it explicit so the
suite runs the same way under `python -m pytest` from any working directory.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
