# Design System

## Overview

The CUNY AI Innovation Platform uses **IBM Carbon Design System** (v11) for all UI components. Carbon provides accessible, production-ready React/Web components. We use the Thymeleaf server-side rendered version with Carbon's vanilla CSS + CDN assets.

---

## Carbon Integration

- CDN: `@carbon/styles` v11 via unpkg
- Icons: `@carbon/icons` SVG sprite
- Grid: Carbon's 16-column responsive grid

See [CARBON_INTEGRATION.md](CARBON_INTEGRATION.md) for setup details and component usage patterns.

---

## Colors

We use Carbon's built-in `g10` (light) theme. Custom brand overrides:

| Token | Value | Usage |
|-------|-------|-------|
| `--cds-brand-01` | `#003399` | CUNY blue — primary actions |
| `--cds-brand-02` | `#ffcc00` | CUNY gold — highlights, badges |
| `--cds-ui-background` | `#ffffff` | Page background |
| `--cds-text-primary` | `#1a1a1a` | Body text |
| `--cds-text-secondary` | `#6b7280` | Captions, metadata |
| `--cds-ui-04` | `#e5e7eb` | Borders, dividers |
| `--cds-support-error` | `#dc2626` | Validation errors |
| `--cds-support-success` | `#16a34a` | Confirmations |

---

## Typography

Carbon's default type scale is used. Project-specific assignments:

| Carbon Token | Size | Use |
|-------------|------|-----|
| `productive-heading-06` | 2rem | Page titles (h1) |
| `productive-heading-04` | 1.5rem | Section headings (h2) |
| `productive-heading-02` | 1.25rem | Card headings (h3) |
| `body-long-01` | 1rem | Default body text |
| `helper-text-01` | 0.75rem | Form hints, metadata |

Font family: `IBM Plex Sans` (loaded via Carbon CDN)

---

## Spacing

Carbon 8px base grid. Standard spacers used in this project:

| Token | Value | Use |
|-------|-------|-----|
| `$spacing-03` | 8px | Tight gaps |
| `$spacing-05` | 16px | Component padding |
| `$spacing-06` | 24px | Card padding |
| `$spacing-08` | 32px | Section gaps |
| `$spacing-10` | 48px | Page section margins |

---

## Components

### Used Carbon Components

| Component | Carbon Name | Usage |
|-----------|------------|-------|
| Navigation bar | `Header` | Top navigation |
| Search input | `Search` | Club/event search |
| Club card | `Tile` | Club listing card |
| Button | `Button` | Primary / secondary actions |
| Notification | `InlineNotification` | Success/error feedback |
| Form input | `TextInput` | Registration, event forms |
| Dropdown | `Dropdown` | Category filter |
| Data table | `DataTable` | Analytics view |
| Modal | `Modal` | Confirm RSVP |
| Tag / Badge | `Tag` | Category labels |
| Loading | `InlineLoading` | AI processing states |
| Progress indicator | `ProgressIndicator` | Multi-step onboarding |

### Custom Components

| Component | File | Description |
|-----------|------|-------------|
| Club Card | `src/main/resources/static/components/club-card.html` | Extends Carbon Tile with RSVP action |
| AI Recommendation Strip | `src/main/resources/templates/fragments/recommendations.html` | Horizontal scroll of recommended clubs |
| Flyer Uploader | `src/main/resources/templates/fragments/flyer-upload.html` | Drop zone + extraction result panel |

---

## Accessibility

- All components follow WCAG 2.1 AA (Carbon compliant by default)
- Minimum contrast ratio: 4.5:1 for body text
- All form inputs have associated `<label>` elements
- Focus rings are always visible
- ARIA roles provided by Carbon components

---

## Iconography

Use Carbon Icons (SVG sprite). Common icons used:

- `add` — Join club CTA
- `calendar` — RSVP / scheduling
- `upload` — Flyer upload
- `chart-bar` — Analytics
- `notification` — Alerts
- `user-avatar` — Profile
