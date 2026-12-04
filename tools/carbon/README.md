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

## Add a component

Import the component entry in `carbon-entry.js`, rerun the build, then update the relevant Jinja template. Follow the Carbon component's official Storybook and accessibility guidance.
