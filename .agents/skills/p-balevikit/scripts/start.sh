#!/bin/sh
set -eu
site=${1:?Oppgi ny prosjektmappe}
theme=balevikit-designsystemet
src=${2:-${BALEVIKIT_THEME_DIR:-"$HOME/Development/privat/hugo/$theme"}}
src=$(cd "$src" && pwd)
scripts=$(cd "$(dirname "$0")" && pwd)
profile_file=${BALEVIKIT_CONFIG:-}
case "$profile_file" in
  ""|/*) ;;
  *) profile_file="$PWD/$profile_file" ;;
esac
mkdir "$site"
cd "$site"
mkdir themes assets content
sh "$scripts/theme.sh" "themes/$theme" "$src" > .balevikit-theme-revision
cp "$scripts/site-agents.md" AGENTS.md
printf '%s\n' '/node_modules/' '/public/' '/resources/' '/hugo_stats.json' '/.hugo_build.lock' > .gitignore
cat > package.json <<'JSON'
{
  "name": "balevikit-site",
  "private": true,
  "engines": { "node": ">=22.12.0" },
  "scripts": {
    "dev": "hugo server --bind 127.0.0.1",
    "build": "hugo --minify",
    "design:generate": "designsystemet --config designsystemet.config.json"
  },
  "devDependencies": {
    "@digdir/designsystemet": "1.26.0",
    "@digdir/designsystemet-css": "1.26.0",
    "@tailwindcss/cli": "^4.2.2",
    "@tailwindcss/typography": "^0.5.19",
    "tailwindcss": "^4.2.2"
  },
  "overrides": {
    "@tailwindcss/typography": { "postcss-selector-parser": "^6.1.5" }
  }
}
JSON
if [ -n "$profile_file" ]; then
  profile=$(python3 "$scripts/profile.py" "$profile_file")
else
  profile=kunde
  cat > designsystemet.config.json <<'JSON'
{
  "$schema": "node_modules/@digdir/designsystemet/dist/config.schema.json",
  "output": [{ "type": "css", "dir": "assets/css/profiles" }],
  "themes": {
    "kunde": {
      "colors": { "primary": "#265b57", "neutral": "#293230", "support": "#a09174" },
      "typography": { "fontFamily": "Inter" },
      "borderRadius": 6
    }
  }
}
JSON
fi
cat > hugo.toml <<TOML
baseURL = 'https://example.invalid/'
title = 'Utkast'
theme = 'balevikit-designsystemet'
defaultContentLanguage = 'nb'
disableKinds = ['taxonomy', 'term']

[params]
  design_profile = '$profile'

[security.exec]
  allow = ['^(dart-)?sass(-embedded)?$', '^go$', '^git$', '^npx$', '^node$', '^postcss$', '^tailwindcss$']

[build.buildStats]
  enable = true
[[build.cachebusters]]
  source = 'assets/notwatching/hugo_stats\.json'
  target = 'css'
[[build.cachebusters]]
  source = 'layouts/.*'
  target = 'css'
[[module.mounts]]
  source = 'assets'
  target = 'assets'
[[module.mounts]]
  source = 'node_modules/@digdir/designsystemet-css/dist/src/index.css'
  target = 'assets/css/digdir.css'
[[module.mounts]]
  source = 'hugo_stats.json'
  target = 'assets/notwatching/hugo_stats.json'
  disableWatch = true
TOML
printf '%s\n' '---' 'title: Utkast' 'description: Lokalt kundeutkast.' '---' > content/_index.md
