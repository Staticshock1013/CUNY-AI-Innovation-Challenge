# Design System

CUNY ClubHub uses a custom responsive design inspired by the supplied reference screens: a deep navy sidebar, bright blue actions, white cards on a cool gray background, photo-like category artwork, and clear match/fit badges.

## Design tokens

| Token | Value | Use |
|---|---|---|
| `--navy` | `#081f3d` | Sidebar, dark surfaces |
| `--navy-2` | `#0b2a4a` | Sidebar gradient |
| `--blue` | `#0b63f6` | Primary actions, active nav |
| `--blue-soft` | `#e8f0ff` | Secondary buttons, icon tiles |
| `--bg` | `#f4f7fc` | Page background |
| `--surface` | `#ffffff` | Cards, panels |
| `--text` | `#0f172a` | Primary text |
| `--muted` | `#64748b` | Metadata |
| `--border` | `#e2e8f0` | Borders and dividers |
| `--green` | `#0f9f6e` | Fit/match success |
| `--amber` | `#d97706` | Warnings, partial overlap |
| `--red` | `#dc2626` | Errors, conflicts |
| `--violet` | `#7c3aed` | Officer accents, AI badges |

Spacing follows an 8px base with 12/16/20/24/32px gaps. Cards use 14–22px radii and light shadows. Typography is an Inter-style system stack.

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

The topbar campus selector follows the Carbon Dropdown anatomy while retaining the CUNY ClubHub palette. Reference: [Carbon Dropdown guidelines](https://www.carbondesignsystem.com/components/dropdown/usage/).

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

The rest of the application keeps the existing navy/blue CUNY ClubHub theme; only the dropdown behavior and styling align with Carbon.



## Locally vendored Carbon components

CUNY ClubHub uses official Carbon Web Components where they improve behavior and accessibility without replacing the Flask/Jinja architecture.

- Built from `@carbon/web-components` 2.69.0 and `@carbon/styles` 1.121.0.
- Assets live in `app/static/vendor/carbon/`.
- IBM Plex Sans is vendored locally.
- Carbon theme tokens are emitted from `@carbon/styles`; the existing ClubHub palette remains the primary visual theme.
- Active adoption: Carbon skip-to-content and Carbon buttons on authentication, preferences, notification settings, club forms, and modal publishing actions.
- Vendored for subsequent page migrations: search, toggle, tag, notification, and modal component modules.
- The Carbon MCP server is disabled; the theme and components are built locally from the public Carbon repository.

See `tools/carbon/README.md` for the asset build workflow.
