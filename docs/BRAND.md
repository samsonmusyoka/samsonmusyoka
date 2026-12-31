# SKMusyoka Brand System

## 1. Canonical identity

> **Samson Musyoka** (**SKMusyoka**) is a technology professional based in Nairobi, Kenya,
> focused on **Cloud Engineering**, **Automation Engineering** and **ICT Automation**.

Always render these five associations together — name, brand, three disciplines, place:

```
SAMSON MUSYOKA · SKMUSYOKA · CLOUD ENGINEERING · AUTOMATION ENGINEERING · ICT AUTOMATION · NAIROBI, KENYA
```

Never assert certifications, employers, client names or years of experience that are not visible
in published work. The brief is explicit about this and the integrity rules in
`profile.config.json` encode it.

## 2. Palette

| Token | Hex | Usage |
|:--|:--|:--|
| `midnight` | `#080B14` | Canvas / deepest background |
| `navy` | `#10182A` | Panels, cards, chips |
| `electric_blue` | `#00A7D1` | Primary accent, rules, key lines |
| `cyan` | `#00E5FF` | Active state, data flow, brand name |
| `purple` | `#8B5CF6` | Secondary accent, depth, highlights only |
| `white` | `#F8FAFC` | Primary type |
| `muted` | `#94A3B8` | Secondary type, labels |

Rules of use:
- Cyan and electric blue carry *meaning* (motion, data, hierarchy). Purple is a garnish —
  never body text.
- `muted` on `midnight` is the only permitted low-contrast pairing, and only for metadata.
- Body text is always `#F8FAFC` on `#080B14` or `#10182A` — contrast ratio above 12:1.

## 3. Typography

- **Display** — `Segoe UI, system-ui, -apple-system, Helvetica, Arial, sans-serif`.
  Name at 46px/800 with 3.4px tracking; section titles at 22px/800 with 2.6px tracking.
- **Technical** — `JetBrains Mono, SFMono-Regular, Consolas, Liberation Mono, monospace`.
  Reserved for labels, metrics, uppercase kickers and the location pill. Monospace is the signal
  that a string is *data*, not prose.
- **Hierarchy** — one display size per panel, one mono label size per panel. No third tier.

Web-safe stacks are used deliberately: GitHub rasterises README SVGs without fetching custom web
fonts, so an `@import` would silently fall back and shift the layout.

## 4. Motion language

One vocabulary, reused everywhere:

| Motion | Duration | Easing | Meaning |
|:--|:--|:--|:--|
| `gridMove` | 2.6s | linear | Infrastructure receding toward the horizon |
| `flow` (dash offset) | 2.0–2.4s | linear | Data in transit — the signature motion |
| `pulse` | 2.8s | ease-in-out | Node health / live status |
| `drift` | 7s | ease-in-out | Float, depth, atmosphere |
| `twinkle` | 3.4s | ease-in-out | Ambient starfield |
| `tag` | 12s (6 × 2s) | ease-in-out | Specialization rotation |
| `lift` / `rise` | 0.8–1.0s | ease-out | Panel entrance |

Constraints: no flashing faster than 3 Hz, no full-panel loops, no motion that carries information
unavailable elsewhere (every animated panel has its content in adjacent Markdown text), and every
asset ships `@media (prefers-reduced-motion: reduce)` that disables all animation. A motion-free
`assets/hero-static.svg` exists for clients that strip animation entirely.

## 5. Six flagship selections and rationale

Ranked by engineering merit — scope, architecture, documentation and fit to identity — not by stars.

| # | Repository | Rationale |
|:--|:--|:--|
| 1 | `ScreenAgent` | Broadest technical surface on the account: OCR, UI-Automation, multi-provider LLM planning, speech, scheduling. Best evidence of *automation engineering*. |
| 2 | `skmusyoka-portfolio` | Only project combining interactive WebGL 3D, structured data and deliberate technical SEO. Best brand vehicle. |
| 3 | `verdant-farm-os` | Largest codebase (~35 MB) with a real data model, dashboard and JSON API. Best evidence of *systems* thinking. |
| 4 | `the-big-picture` | Framework-free PHP 8 + MySQL with CMS, PWA and checkout — proves fundamentals rather than framework reliance. |
| 5 | `ScreenAgent-Offline-Copilot` | Offline-first grounded RAG; demonstrates operating without a cloud dependency. |
| 6 | `zara` | Consent-first re-architecture with stealth, auto-send and telemetry explicitly removed. Best ethics signal. |

**Strongest three for the featured panel** (`assets/featured.svg`): `skmusyoka-portfolio`,
`ScreenAgent`, `verdant-farm-os` — one cloud/brand project, one automation project, one platform project.

`PhantomMotion` is deliberately excluded from the six: it is clean, useful and well described, but it
is a single-file utility. It stays linked in the README as a supporting project.

## 6. Voice

- Declarative and specific. "Offline-first RAG copilot", not "cutting-edge AI solution".
- Every claim names its mechanism. "JSON-LD Person schema", not "SEO optimised".
- No emoji as section headings; the only glyphs used are `▸` and `·`.
- British/Kenyan English: *normalise*, *optimise*, *colour*.
