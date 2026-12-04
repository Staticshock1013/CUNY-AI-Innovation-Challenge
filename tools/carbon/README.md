# Carbon asset build

This directory builds the locally vendored Carbon Web Components used by CUNY ClubHub.

## Sources

- `@carbon/web-components` 2.69.0
- `@carbon/styles` 1.121.0
- IBM Plex Sans from `@ibm/plex-sans`
- Apache-2.0 / SIL OFL licensed assets

## Build

```powershell
npm install --prefix tools/carbon
npm run build --prefix tools/carbon
```

The build writes:

- `app/static/vendor/carbon/carbon.js`
- `app/static/vendor/carbon/theme.css`
- `app/static/vendor/carbon/fonts/`

Do not commit `tools/carbon/node_modules/`.

## Theme

`theme.scss` overrides Carbon's default cool gray / IBM blue theme with the CUNY ClubHub warm neutral map. It sets `$background`, `$layer-01`/`$layer-02`, `$border-subtle-01`, `$text-primary`/`$text-secondary`, `$button-primary` and its hover/active states, and keeps `$focus` on `blue-60` so keyboard focus stays accessible against warm surfaces. The build emits the resulting custom properties to `app/static/vendor/carbon/theme.css`; `app/static/css/styles.css` consumes those `--cds-*` tokens for the app-level palette.

## Add a component

Import the component entry in `carbon-entry.js`, rerun the build, then update the relevant Jinja template. Follow the Carbon component's official Storybook and accessibility guidance.
