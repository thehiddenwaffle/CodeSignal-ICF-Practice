# /// script
# requires-python = ">=3.12"
# dependencies = ["pytest"]
# ///
import sys
from pathlib import Path

import pytest

if __name__ == "__main__":
    n = int(sys.argv[1])
    here = Path(__file__).resolve().parent
    levels = [str(here / f"level_{i}") for i in range(1, n + 1)]
    sys.exit(pytest.main([*levels, "-v"]))
