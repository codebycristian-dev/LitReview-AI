"""``litreview`` command line.

Two kinds of surface, kept apart on purpose:

* ``validate`` dispatches to :func:`litreview.enforce.main` and propagates its exit
  codes unchanged. The enforcer is the single implementation of every check, so a CLI
  change cannot silently change a verdict.
* ``init``, ``status``, ``gate`` and ``scaffold`` write files or report what the
  enforcer already computed. They never judge a run, and they never fabricate a value
  the specification marks as required.

``--version`` and ``--list-checks`` stay where F1 put them.
"""

from __future__ import annotations

import argparse
import sys

from . import __version__
from . import enforce
from . import protocol
from . import workflow

USAGE = """usage: litreview COMMAND

A protocol-governed literature-review engine.

workflow:
  init QUESTION --subtopics A,B --sources NAME:P:direct [--sources ...] [--contexts X,Y]
                [--methods M] [--profile standard|extended]
                [--window 2022-2026] [--language English] [--dir PATH] [--force]
                            create a run: protocol draft + schema-valid empty state
  status [RUN] [--verbose]  report gates, counters and the delivery verdict for a run
  gate G0..G5 --approve --dir RUN [--evidence TEXT] [--force]
                            record a human approval, freezing the protocol digest
  scaffold [--dir PATH] [--force]
                            install the skill into .agents/skills and link the other agents

validation:
  validate STATE [--json]   recompute equations, gates and completion status
                            exit 0 pass, 1 fail, 2 unloadable
  --list-checks             print every check ID with its governing rule
  --version                 print the package version

The corpus starts at the installed skill's SKILL.md; the review protocol, the gates and
the output contract are normative there, not here.
"""


def _positive_version(args: argparse.Namespace) -> int:
    print("litreview %s" % __version__)
    return 0


def _window(text: str) -> list[int]:
    for separator in ("-", "..", ":"):
        if separator in text:
            start, _, end = text.partition(separator)
            try:
                return [int(start), int(end)]
            except ValueError:
                break
    raise argparse.ArgumentTypeError("expected a window like 2022-2026")


def _window_ok(values: list[int]) -> bool:
    return len(values) == 2 and values[0] <= values[1]


def _parser_for_init() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="litreview init", description="Create a run.")
    parser.add_argument("question", help="the review question")
    parser.add_argument("--subtopics", required=True, help="comma-separated scope subtopics")
    parser.add_argument("--contexts", default="", help="comma-separated contexts or populations")
    parser.add_argument("--methods", default="", help="comma-separated approved method families")
    parser.add_argument(
        "--sources",
        required=True,
        action="append",
        default=[],
        metavar="NAME:CLASS:ROUTE",
        help="a search source, repeatable: name, class (P/I/G) and route (direct|web_search)",
    )
    parser.add_argument(
        "--profile", default="standard", choices=list(protocol.EXECUTION_PROFILES)
    )
    parser.add_argument("--window", type=_window, default=None, help="publication window, e.g. 2022-2026")
    parser.add_argument("--language", default=protocol.DEFAULT_LANGUAGE)
    parser.add_argument("--dir", default=None, dest="directory", help="run directory (default runs/<slug>)")
    parser.add_argument("--force", action="store_true", help="replace an existing run directory")
    return parser


def _parser_for_status() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="litreview status", description="Report a run.")
    parser.add_argument("run", nargs="?", default=".", help="run directory or its state.json")
    parser.add_argument("--verbose", action="store_true", help="explain each failing check")
    return parser


def _parser_for_gate() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="litreview gate", description="Record a gate approval.")
    parser.add_argument("gate", help="one of %s" % ", ".join(protocol.GATES))
    parser.add_argument("--approve", action="store_true", required=True, help="record the approval")
    parser.add_argument("--dir", default=".", dest="directory", help="run directory")
    parser.add_argument("--evidence", default=None, help="what the approver saw")
    parser.add_argument("--force", action="store_true", help="re-record an already passed gate")
    return parser


def _parser_for_scaffold() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="litreview scaffold", description="Install the skill.")
    parser.add_argument("--dir", default=".", dest="directory", help="project directory")
    parser.add_argument("--force", action="store_true", help="overwrite an installed skill")
    return parser


def _split(text: str) -> list[str]:
    return [item.strip() for item in text.split(",") if item.strip()]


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
            print("error: validate needs a state file (see --help)", file=sys.stderr)
            return 2
        return enforce.main(rest)

    try:
        if head == "init":
            parsed = _parser_for_init().parse_args(rest)
            window = parsed.window
            if window is not None and not _window_ok(window):
                print("error: --window needs two years in ascending order", file=sys.stderr)
                return 2
            return workflow.cmd_init(
                question=parsed.question,
                subtopics=_split(parsed.subtopics),
                contexts=_split(parsed.contexts),
                methods=_split(parsed.methods),
                sources=parsed.sources,
                profile=parsed.profile,
                directory=parsed.directory,
                publication_window=window,
                language=parsed.language,
                force=parsed.force,
            )

        if head == "status":
            parsed = _parser_for_status().parse_args(rest)
            return workflow.cmd_status(directory=parsed.run, verbose=parsed.verbose)

        if head == "gate":
            parsed = _parser_for_gate().parse_args(rest)
            return workflow.cmd_gate(
                gate=parsed.gate.upper(),
                directory=parsed.directory,
                evidence=parsed.evidence,
                force=parsed.force,
            )

        if head == "scaffold":
            parsed = _parser_for_scaffold().parse_args(rest)
            return workflow.cmd_scaffold(directory=parsed.directory, force=parsed.force)

    except workflow.WorkflowError as error:
        print("error: %s" % error, file=sys.stderr)
        return error.code

    print("error: unknown command %r" % head, file=sys.stderr)
    print(USAGE, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
