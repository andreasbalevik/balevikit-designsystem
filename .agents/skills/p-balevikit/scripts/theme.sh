#!/bin/sh
# Export to a NEW directory. An upgrade can be inspected before any replacement.
set -eu
dest=${1:?Give a new destination directory}
src=${2:-${BALEVIKIT_THEME_DIR:-"$HOME/Development/privat/hugo/balevikit-designsystemet"}}
src=$(cd "$src" && pwd)
test -f "$src/layouts/partials/design/css.html"
rev=$(git -C "$src" rev-parse --verify --end-of-options "${BALEVIKIT_REVISION:-HEAD}^{commit}")
archive=$(mktemp)
trap 'rm -f "$archive"' EXIT HUP INT TERM
set -- LICENSE README.md DESIGN.md writing-content.md archetypes assets config.toml data i18n layouts static
for guide in AGENTS.md CHANGELOG.md PRINSIPPER.md; do
  if [ "${BALEVIKIT_PREVIEW:-0}" = 1 ]; then
    if [ -f "$src/$guide" ]; then set -- "$@" "$guide"; fi
  elif git -C "$src" cat-file -e "$rev:$guide" 2>/dev/null; then
    set -- "$@" "$guide"
  fi
done
if [ "${BALEVIKIT_PREVIEW:-0}" = 1 ]; then
  test -z "${BALEVIKIT_REVISION:-}" || { echo 'Choose preview or a revision' >&2; exit 1; }
  test -f "$src/layouts/partials/components/contact-email.html"
  tar -cf "$archive" -C "$src" "$@"
  rev="preview based on $rev"
else
  git -C "$src" cat-file -e "$rev:layouts/partials/components/contact-email.html"
  git -C "$src" archive --format=tar --output="$archive" "$rev" "$@"
fi
mkdir "$dest"
tar -xf "$archive" -C "$dest"
printf '%s\n' "$rev"
