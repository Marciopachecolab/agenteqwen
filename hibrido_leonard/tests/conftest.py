"""Puts the hibrido_leonard folder on the import path, so tests import motor and fichas."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
