#!/bin/sh
# Prepare a comparison outside the site. Never replace the installed snapshot.
set -eu
site=${1:?Give the customer project directory}
out=${2:?Give a new directory outside the project}
scripts=$(cd "$(dirname "$0")" && pwd)
installed="$site/themes/balevikit-designsystemet"
test -d "$installed" || { echo "Missing $installed" >&2; exit 1; }
old=$(cat "$site/.balevikit-theme-revision")
case "$old" in
  ''|*[!0-9a-f]*) echo "Expected a committed snapshot, found '$old'" >&2; exit 1 ;;
esac
test "${#old}" = 40 || { echo "Expected a full theme commit" >&2; exit 1; }
mkdir "$out"
export BALEVIKIT_PREVIEW=0
BALEVIKIT_REVISION="$old" sh "$scripts/theme.sh" "$out/base" > "$out/base-revision"
sh "$scripts/theme.sh" "$out/target" > "$out/target-revision"
compare() {
  git diff --no-index --no-ext-diff --no-color "$1" "$2" > "$3" || test "$?" = 1
}
compare "$out/base" "$installed" "$out/local.diff"
compare "$out/base" "$out/target" "$out/theme.diff"
printf 'Installed %s, target %s\n' "$old" "$(cat "$out/target-revision")"
wc -l "$out/local.diff" "$out/theme.diff"
