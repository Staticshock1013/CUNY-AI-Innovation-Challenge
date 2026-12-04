# Design System

CUNY ClubHub uses a warm neutral design built on the IBM Carbon Design System v11 token model: warm gray surfaces and text, warm-neutral primary actions, and blue-60 reserved for focus. Cards stay white over a warm white page background, with photo-like category artwork and clear match/fit badges.

## Design tokens

The Carbon token map is the source of truth. It is defined in `tools/carbon/theme.scss` and compiled to `app/static/vendor/carbon/theme.css`. The app-level tokens below reference those Carbon custom properties, with the literal value shown as a fallback.

| Token | Value | Use |
|---|---|---|
| `--navy` | `#171414` (warmGray-100) | Sidebar, dark surfaces |
| `--navy-2` | `#272525` (warmGray-90) | Sidebar gradient |
| `--navy-3` | `#3c3838` (warmGray-80) | Raised dark surfaces |
| `--blue` | `var(--cds-button-primary)` → `#272525` | Primary actions, links, active accents |
| `--blue-2` | `var(--cds-button-primary-hover)` → `#3c3838` | Primary action hover |
| `--blue-soft` | `var(--cds-layer-01)` → `#f7f3f2` | Secondary buttons, icon tiles |
| `--bg` | `var(--cds-background)` → `#faf9f8` | Page background |
| `--surface` | `var(--cds-layer-02)` → `#ffffff` | Cards, panels |
| `--surface-2` | `var(--cds-layer-01)` → `#f7f3f2` | Insets, hovers |
| `--text` | `var(--cds-text-primary)` → `#171414` | Primary text |
| `--muted` | `var(--cds-text-secondary)` → `#565151` | Metadata |
| `--border` | `var(--cds-border-subtle-01)` → `#e5e0df` | Borders and dividers |
| `--green` | `#0f9f6e` | Fit/match success |
| `--amber` | `#d97706` | Warnings, partial overlap |
| `--red` | `#dc2626` | Errors, conflicts |
| `--violet` | `#7c3aed` | Officer accents, AI badges |

### Carbon theme map

| Carbon token | Value | Carbon source |
|---|---|---|
| `$background` | `#faf9f8` | Custom warm white base |
| `$layer-01` | `#f7f3f2` | `warm-gray-10` |
| `$layer-02` | `#ffffff` | `white` |
| `$layer-hover-01` | `#f0e8e6` | `warm-gray-10-hover` |
| `$layer-selected-01` | `#e5e0df` | `warm-gray-20` |
| `$field-01` | `#f7f3f2` | `warm-gray-10` |
| `$field-hover-01` | `#e5e0df` | `warm-gray-20` |
| `$border-subtle-01` | `#e5e0df` | `warm-gray-20` |
| `$border-strong-01` | `#8f8b8b` | `warm-gray-50` |
| `$text-primary` | `#171414` | `warm-gray-100` |
| `$text-secondary` | `#565151` | `warm-gray-70` |
| `$text-helper` | `#726e6e` | `warm-gray-60` |
| `$icon-primary` | `#171414` | `warm-gray-100` |
| `$button-primary` | `#272525` | `warm-gray-90` |
| `$button-primary-hover` | `#3c3838` | `warm-gray-80` |
| `$button-primary-active` | `#171414` | `warm-gray-100` |
| `$focus` | `#0f62fe` | `blue-60` (kept for accessibility) |

Rebuild the theme after editing the map:

```bash
npm install --prefix tools/carbon
npm run build --prefix tools/carbon
```

Spacing follows an 8px base with 12/16/20/24/32px gaps. Cards use 14–22px radii and light warm shadows. Typography is IBM Plex Sans, vendored locally.

## Layout

- **Desktop:** fixed 274px sidebar; sticky topbar; content max-width 1540px; dashboard with a main column and 330px right rail.
- **Tablet:** sidebars and rails stack; club grids move to two columns.
- **Mobile:** off-canvas sidebar drawer; fixed bottom navigation; single-column cards; shorter hero; modals become near-full-width.
- **Auth:** split navy-branded panel and white form panel on desktop; compact brand header and form on mobile.

## Core components

| Component | Usage |
|---|---|
| Sidebar + mobile nav | Global navigation, role-aware officer tools, notification badge |
| Topbar | Search, campus chip, notification bell, profile |
| Hero | Welcome, interests, campus stats |
| Stat cards | My Clubs, Upcoming Events, Recommendations |
| Recommendation card | Artwork, match %, tags, explanation, join state |
| Event card | Date badge, title, time/location, schedule fit, RSVP, Google Calendar, ICS |
| Club card | Artwork, category, match %, meeting schedule, membership state |
| Quick actions | Find clubs, browse events, upload flyer, settings |
| Notification panel | Bell dropdown and full notification history |
| Notification settings | SMS primary, calendar email optional, alert types |
| Toggle switch | Accessible checkbox switch for preferences |
| Officer tools | Flyer upload, create event, announcements, outbox, analytics |
| Flyer review | Confidence chips, pre-filled form, raw OCR text, source preview |
| Analytics card | Health score, member/event/RSVP metrics, insights |
| Toasts | Success, info, error feedback |
| Empty states | Contextual guidance when lists are empty |

## Accessibility

- Semantic headings and landmarks.
- Visible focus rings and keyboard-operable dialogs/menus.
- Form labels and inline errors; error text tied to fields.
- ARIA live toast region.
- Sufficient text contrast; no meaning conveyed by color alone (fit badges include icons and labels).
- `prefers-reduced-motion` disables animations.
- Responsive verification at approximately 1440, 1024, 768, and 390 px.

## HTMX interaction rules

- Preserve stable fragment IDs.
- Update only the relevant card/panel.
- Use out-of-band swaps for global counters.
- Use server-rendered state, not optimistic client state.
- Provide normal POST/redirect behavior for primary forms.
- Show validation errors inline and a toast for successful actions.

## Carbon-aligned CUNY campus picker

The topbar campus selector follows the Carbon Dropdown anatomy in the shared warm neutral palette. Reference: [Carbon Dropdown guidelines](https://www.carbondesignsystem.com/components/dropdown/usage/).

- Visible `Campus` label on wide screens; accessible label retained on compact screens.
- 40px field and 40px menu options.
- 14px field/option text; 12px label and helper text.
- Carbon field background/hover/focus/selected tokens.
- Menu elevation `0 2px 6px 0 rgba(0,0,0,.2)`.
- Alphabetical options; selected option uses a checkmark.
- No decorative icons inside options.
- Scrollable menu with a search/filter field for the 19 undergraduate colleges.
- "All CUNY colleges" option for cross-campus browsing.
- Short labels in the menu; full college names are available to assistive technology and tooltips.
- Desktop menu is anchored to the field; mobile menu becomes a fixed sheet.
- Keyboard support: Enter/Space/Down opens, Up/Down navigates, Home/End jumps, Enter selects, Esc closes, Tab closes.
- Focus returns to the trigger after closing.
- Native `<noscript>` select fallback.

The rest of the application uses the same warm neutral palette; the dropdown inherits the Carbon field, layer, border, text, and focus tokens.



## Locally vendored Carbon components

CUNY ClubHub uses official Carbon Web Components where they improve behavior and accessibility without replacing the Flask/Jinja architecture.

- Built from `@carbon/web-components` 2.69.0 and `@carbon/styles` 1.121.0.
- Assets live in `app/static/vendor/carbon/`.
- IBM Plex Sans is vendored locally.
- Carbon theme tokens are emitted from the warm neutral map in `tools/carbon/theme.scss`, which drives both Carbon components and the app-level palette.
- Active adoption: Carbon skip-to-content and Carbon buttons on authentication, preferences, notification settings, club forms, and modal publishing actions.
- Vendored for subsequent page migrations: search, toggle, tag, notification, and modal component modules.
- The Carbon MCP server is configured in `opencode.json` and requires a one-time IBMid sign-in; builds and tests do not depend on it.

See `tools/carbon/README.md` for the asset build workflow.
