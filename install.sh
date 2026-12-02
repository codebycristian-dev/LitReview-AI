#!/usr/bin/env bash
# litreview installer.
#
# Installs the `litreview` command with `uv tool`, which keeps it in its own
# environment and puts a single executable on PATH. Nothing here runs as root, and
# nothing is written outside the uv tool directory and one marked block in your shell
# rc file.
#
#   ./install.sh                 install
#   ./install.sh --dry-run       print every command, change nothing
#   ./install.sh --uninstall     remove the tool and the PATH block
#   ./install.sh --help          this text

set -euo pipefail

REPO_URL="git+https://github.com/codebycristian-dev/litreview-ai-gcpds"
TOOL_NAME="litreview"
PACKAGE_NAME="litreview-ai"
MARKER_BEGIN="# >>> litreview >>>"
MARKER_END="# <<< litreview <<<"

DRY_RUN=0
UNINSTALL=0
REF=""

usage() {
  sed -n '2,11p' "$0" | sed 's/^# \{0,1\}//'
  cat <<'TEXT'

options:
  --dry-run          print the commands that would run, then stop
  --uninstall        remove the tool and the PATH block
  --ref TAG          install a specific tag, branch or commit (default: default branch)
  --from URL         install from a different git URL
  --help             show this text

requirements: bash, git, and uv (https://docs.astral.sh/uv). The script never uses sudo.
TEXT
}

log() { printf '%s\n' "$*"; }
run() {
  if [ "$DRY_RUN" -eq 1 ]; then
    printf '  would run: %s\n' "$*"
  else
    printf '  running: %s\n' "$*"
    "$@"
  fi
}

while [ $# -gt 0 ]; do
  case "$1" in
    --help|-h) usage; exit 0 ;;
    --dry-run) DRY_RUN=1; shift ;;
    --uninstall) UNINSTALL=1; shift ;;
    --ref) REF="${2:?--ref needs a value}"; shift 2 ;;
    --from) REPO_URL="${2:?--from needs a value}"; shift 2 ;;
    *) log "error: unknown option: $1"; log "run --help"; exit 2 ;;
  esac
done

if [ -n "$REF" ]; then
  TARGET="${REPO_URL}@${REF}"
else
  TARGET="$REPO_URL"
fi

detect_rc() {
  case "$(basename "${SHELL:-bash}")" in
    zsh) printf '%s' "$HOME/.zshrc" ;;
    bash) if [ "$(uname -s)" = "Darwin" ]; then printf '%s' "$HOME/.bash_profile"; else printf '%s' "$HOME/.bashrc"; fi ;;
    fish) printf '%s' "${XDG_CONFIG_HOME:-$HOME/.config}/fish/config.fish" ;;
    *) printf '%s' "$HOME/.profile" ;;
  esac
}

path_block_present() {
  local rc="$1"
  [ -f "$rc" ] && grep -qF "$MARKER_BEGIN" "$rc"
}

remove_path_block() {
  local rc
  rc="$(detect_rc)"
  if ! path_block_present "$rc"; then
    log "PATH block: not present in $rc"
    return 0
  fi
  if [ "$DRY_RUN" -eq 1 ]; then
    log "PATH block: would remove the marked block from $rc"
    return 0
  fi
  cp "$rc" "$rc.litreview-backup"
  awk -v b="$MARKER_BEGIN" -v e="$MARKER_END" '
    $0 == b { skip = 1; next }
    $0 == e { skip = 0; next }
    skip != 1 { print }
  ' "$rc.litreview-backup" > "$rc"
  log "PATH block: removed from $rc (backup kept at $rc.litreview-backup)"
}

want_path_block() {
  case ":$PATH:" in
    *":$HOME/.local/bin:"*) return 1 ;;
    *) return 0 ;;
  esac
}

add_path_block() {
  want_path_block || { log "PATH: $HOME/.local/bin already on PATH"; return 0; }
  local rc
  rc="$(detect_rc)"
  if path_block_present "$rc"; then
    log "PATH: block already present in $rc"
    return 0
  fi
  if [ "$DRY_RUN" -eq 1 ]; then
    log "PATH: would append a marked block to $rc"
    return 0
  fi
  mkdir -p "$(dirname "$rc")"
  {
    printf '\n%s\n' "$MARKER_BEGIN"
    printf 'export PATH="$HOME/.local/bin:$PATH"\n'
    printf '%s\n' "$MARKER_END"
  } >> "$rc"
  log "PATH: appended a marked block to $rc (restart the shell or source it)"
}

if [ "$UNINSTALL" -eq 1 ]; then
  log "uninstalling $TOOL_NAME"
  if command -v uv >/dev/null 2>&1; then
    run uv tool uninstall "$PACKAGE_NAME" || log "note: $PACKAGE_NAME was not installed by uv"
  else
    log "uv not found; nothing to uninstall with it"
  fi
  remove_path_block
  log "done"
  exit 0
fi

log "installing $TOOL_NAME from $TARGET"
if [ "$DRY_RUN" -eq 1 ]; then
  log "  uv present: $(command -v uv >/dev/null 2>&1 && echo yes || echo no)"
else
  if ! command -v git >/dev/null 2>&1; then
    log "error: git is required"; exit 1
  fi
  if ! command -v uv >/dev/null 2>&1; then
    cat <<'TEXT'
error: uv is required and was not found on PATH.

Install it first, then re-run this script:

  curl -LsSf https://astral.sh/uv/install.sh | sh

This installer deliberately does not pipe a remote script into a shell for you.
TEXT
    exit 1
  fi
fi

run uv tool install --force "$TARGET"

if [ "$DRY_RUN" -eq 0 ]; then
  if ! command -v "$TOOL_NAME" >/dev/null 2>&1; then
    add_path_block
    log ""
    log "installed, but $TOOL_NAME is not on PATH in this shell yet."
    log "open a new shell, or run: export PATH=\"\$HOME/.local/bin:\$PATH\""
    exit 0
  fi
  log ""
  log "$("$TOOL_NAME" --version)"
  log "checks available: $("$TOOL_NAME" --list-checks | wc -l | tr -d ' ')"
  log ""
  log "next:"
  log "  litreview scaffold --dir .        # install the skill for your agent"
  log "  litreview init \"your question\" --subtopics a,b --sources OpenAlex:P:direct"
fi
