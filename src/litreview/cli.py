"""``litreview`` command line (F1).

Three surfaces, nothing else: ``--version``, ``--list-checks`` and
``validate STATE [--json]``. ``validate`` dispatches to
:func:`litreview.enforce.main` and propagates its exit codes unchanged
(``0`` all applicable checks passed, ``1`` at least one failed, ``2`` the input
or the schema could not be loaded). This module never reimplements, relaxes or
reorders a check: the enforcer is the single implementation, so a CLI change
cannot silently change a verdict.
"""

from __future__ import annotations

import sys

from . import __version__
from . import enforce

USAGE = """usage: litreview COMMAND

A protocol-governed literature-review engine. F1 ships the validator only.

commands:
  validate STATE [--json]   recompute equations, gates and completion status for
                            a run's working state; exit 0 pass, 1 fail, 2 unloadable
  --list-checks             print every check ID with its governing rule
  --version                 print the package version

The corpus starts at v2/LitReviewE_v2.0.0.md; the review protocol, the gates and
the output contract are normative there, not here.
"""


def main(argv: list[str] | None = None) -> int:
    """Entrypoint for the ``litreview`` console script and ``python -m litreview``."""
    args = list(sys.argv[1:] if argv is None else argv)

    if not args:
        print(USAGE, file=sys.stderr)
        return 2

    head, rest = args[0], args[1:]

    if head in {"-h", "--help", "help"}:
        print(USAGE)
        return 0

    if head in {"-V", "--version", "version"}:
        print("litreview %s" % __version__)
        return 0

    if head == "--list-checks":
        return enforce.main(["--list-checks", *rest])

    if head == "validate":
        if not rest:
            print(
                "error: validate needs a state file (see --help)",
                file=sys.stderr,
            )
            return 2
        return enforce.main(rest)

    print("error: unknown command %r" % head, file=sys.stderr)
    print(USAGE, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
