"""The ``litreview`` package: a thin console surface over the state enforcer.

F1 exposes exactly three entrypoints -- ``--version``, ``--list-checks`` and
``validate`` -- and no retrieval, screening or synthesis capability. The engine
is ``litreview.enforce``; nothing here reimplements a check.
"""

from __future__ import annotations

__version__ = "2.1.0"

__all__ = ["__version__"]
