# Design System

## Colors

| Token | Hex | Usage |
|-------|-----|-------|
| `--color-primary` | `#003399` | CUNY blue — primary actions, links |
| `--color-secondary` | `#ffffff` | Backgrounds |
| `--color-accent` | `#ffcc00` | Highlights, badges |
| `--color-text` | `#1a1a1a` | Body text |
| `--color-muted` | `#6b7280` | Secondary text |
| `--color-border` | `#e5e7eb` | Dividers, card borders |
| `--color-danger` | `#dc2626` | Errors |
| `--color-success` | `#16a34a` | Confirmations |

## Typography

- **Font family**: `'Inter', -apple-system, sans-serif`
- **Base size**: 16px
- **Line height**: 1.6
- **Headings**: `font-weight: 700`

| Scale | Size | Use |
|-------|------|-----|
| `h1` | 2rem | Page titles |
| `h2` | 1.5rem | Section headings |
| `h3` | 1.25rem | Card headings |
| `body` | 1rem | Default text |
| `small` | 0.875rem | Captions, metadata |

## Spacing

Uses an 8px base grid: `4px, 8px, 16px, 24px, 32px, 48px, 64px`

## Components

### Button
- Primary: solid `--color-primary` background, white text
- Secondary: outlined, `--color-primary` border and text
- Sizes: `sm` (32px height), `md` (40px), `lg` (48px)

### Card
- White background, `1px solid --color-border`, `border-radius: 8px`
- Padding: `24px`
- Hover: subtle box-shadow

### Badge
- Pill shape, `border-radius: 999px`
- Background: `--color-accent` for category tags

## Iconography

Use [Heroicons](https://heroicons.com/) (outline style, 24px default).

## Accessibility

- Minimum contrast ratio: 4.5:1 for body text
- All interactive elements must have visible focus rings
- Form inputs must have associated `<label>` elements
