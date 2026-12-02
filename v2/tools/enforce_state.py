#!/usr/bin/env python3
"""Compatibility shim for the historical enforcer path.

The implementation now lives in ``src/litreview/enforce.py`` and is reachable as
``litreview validate``. This file is kept because two consumers depend on this
exact path with zero installation:

* the command documented in the specification corpus
  (``spec/03.1-execution-assurance.md``), and
* the inherited suite ``v2/test_enforce_state.py``, which runs this path as a
  subprocess.

Behaviour is identical: this shim only makes ``litreview`` importable from a
plain checkout and delegates to the same ``main()``.
"""

from __future__ import annotations

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SRC = REPO_ROOT / "src"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from litreview.enforce import main  # noqa: E402  (import after sys.path setup)

if __name__ == "__main__":
    sys.exit(main())
