# Balevikit for Designsystemet

Hugo theme for small business sites. It uses [Digdir Designsystemet](https://designsystemet.no/) profiles and component CSS. Hugo and Tailwind handle page layout.

## Requirements

- Hugo Extended 0.160.1 or later
- Node.js 22.12 or later
- npm

## Install

From the Hugo site root:

```sh
git submodule add https://github.com/andreasbalevik/balevikit-designsystem.git themes/balevikit-designsystem
```

Set the theme in the site config. The value must match the directory name under `themes/`:

```toml
theme = 'balevikit-designsystem'
```

Install the generator and component CSS in the site, not in the theme:

```sh
npm install -D @digdir/designsystemet@1.26.0 @digdir/designsystemet-css@1.26.0 tailwindcss@^4.2.2 @tailwindcss/cli@^4.2.2 @tailwindcss/typography@^0.5.19
```

Add a `design:generate` script:

```json
"design:generate": "designsystemet --config designsystemet.config.json"
```

Create `designsystemet.config.json` with one theme. The theme name is the profile name:

```json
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
```

Mount the component CSS and generated profile, then build:

```toml
[params]
  design_profile = 'kunde'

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

[build.buildStats]
  enable = true
```

```sh
npm run design:generate
hugo --minify
```

Hugo 0.165 and later need `tailwindcss` on the exec allow list:

```toml
[security.exec]
  allow = ['^(dart-)?sass$', '^go$', '^git$', '^node$', '^postcss$', '^tailwindcss$']
```

## Configuration

`params.design_profile` is required. It must match a generated file at `assets/css/profiles/<name>.css`.

Common optional params:

| Param | Use |
| --- | --- |
| `description` | Default meta description |
| `email`, `phone`, `address` | Contact details in the footer and structured data |
| `logo`, `logo_title` | Header logo |
| `header.primary` | Primary header action with `label`, `url` and optional `icon` |
| `footer.columns` | Footer columns. A column can set `contact`, `social`, `links` or `text` |
| `brand_image` or `ogimage` | Default social image |

Site-specific CSS belongs in the site's `assets/css/custom.css`.

Landing pages can use `layout: landing` and the patterns in `data/patterns.yaml`. See [DESIGN.md](DESIGN.md), [PRINSIPPER.md](PRINSIPPER.md) and [writing-content.md](writing-content.md).

## Override layouts

Hugo uses a file in the site before the same path in the theme. Copy only the files you need to change, for example:

```
layouts/partials/layout/header.html
layouts/partials/custom-script.html
layouts/partials/custom-script-head.html
```

Keep `layouts/_default/baseof.html` in the theme unless you are replacing the page shell. After an upgrade, compare local overrides with [CHANGELOG.md](CHANGELOG.md).

## Example site

```sh
git clone https://github.com/andreasbalevik/balevikit-designsystem.git
cd balevikit-designsystem/exampleSite
npm ci
npm run design:generate
npm run dev
```

## License

[MIT](LICENSE). Heroicons in `assets/icons/heroicons/` keep their own license. Inter fonts in `static/fonts/` are under the SIL Open Font License.
