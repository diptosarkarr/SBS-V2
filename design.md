# Sites by Sara (SBS) — Design System & Page Construction Guide

> **Single Source of Truth for all SBS landing pages and sub-pages.**  
> Whenever instructed to **"follow the design file"**, use this document as the strict blueprint for colors, typography, layout, component architecture, spacing, buttons, and visual styling.

---

## 1. Brand Identity & Color Palette

The SBS visual language combines trusted enterprise stability with vibrant, modern energy using a curated palette:

### 1.1 Core Brand Colors
| Token Name | Hex Code | Purpose & Usage |
|---|---|---|
| `--brand-blue` | `#3A539B` | Primary brand identity, secondary buttons, primary checkmarks, borders, key links |
| `--brand-blue-hover` | `#2F437D` | Hover state for blue buttons/links |
| `--brand-blue-tint` | `#EEF2FA` | Soft background fills, highlighted card tags, icon backgrounds |
| `--brand-blue-subtle` | `#F6F8FD` | Extremely soft table/row tints, alternate section fills |
| `--brand-coral` | `#ea4e5f` | High-conversion accent, eyebrow dots, price tags, text links, urgent callouts |
| `--brand-coral-hover` | `#d43d4e` | Hover state for coral elements |
| `--brand-coral-tint` | `#FDEEEE` | Danger/alert tint, coral icon background discs |
| `--brand-peach` | `#FCEFE5` | Warm neutral accent, CTA banner backgrounds, outline button hover fills |
| `--brand-peach-hover` | `#F8E3D4` | Hover fill on peach backgrounds, border accents |
| `--brand-peach-tint` | `#FFF9F5` | Delicate warm card backdrops |

### 1.2 Brand Gradient
```css
--brand-gradient: linear-gradient(135deg, #0250c5 0%, #d43f8d 100%);
--brand-gradient-hover: linear-gradient(135deg, #0243a4 0%, #c0337d 100%);
```
- **Where to use:** Top Page Title Banner, Primary CTA Buttons (`.btn-primary`, `.btn-plan-primary`), "Most Popular / Featured" plan badges.
- **Rule:** Always pair with white text (`#FFFFFF`) and a subtle gradient box-shadow `0 4px 16px rgba(2, 80, 197, 0.28)`.

### 1.3 Neutrals, Backgrounds & Borders
```css
/* Text & Hierarchy */
--navy: #1E2140;          /* Main headings, card titles, high-emphasis body */
--navy-dark: #13152C;     /* Ultra-high contrast text */
--slate: #5F6368;         /* Subtitles, secondary copy, lead paragraphs */
--slate-light: #80868B;   /* Captions, footnotes, breadcrumbs, borders */
--slate-subtle: #9AA0A6;  /* Inactive states, placeholder text */

/* Surface Colors */
--bg-white: #FFFFFF;      /* Clean cards, pure surface */
--bg-light: #F9FAFD;      /* Alternate section backgrounds */
--bg-banner: #FCEFE5;     /* Warm CTA banner boxes */
--bg-callout: #FFFBF7;    /* Warm accent notes */

/* Borders */
--border: #DCE2EE;        /* Default borders on cards, tables, inputs */
--border-light: #ECEFF5;  /* Subtle dividers, feature row separators */
--border-card: #DFE4EE;   /* Outlines for pricing cards */
```

### 1.4 Status & Utility Accents
```css
--green: #1E8E3E;         /* Success checkmarks, verified badges */
--green-tint: #E6F4EA;    /* Background pill for verified status */
--yellow: #FBBC04;        /* Attention alerts, ratings */
--yellow-tint: #FEF7E0;
```

---

## 2. Typography System

### 2.1 Font Family
- **Primary Font:** `'Manrope', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif`
- **Import:**
```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
```

### 2.2 Type Hierarchy & Scale

> **Standardized Title Rule (Font Weight & Size Consistency):**  
> All main titles (`h1`, `h2`, `.page-banner-h1`, `.h1-title`, `.h2-title`, `.story-title`, `.scorecard-callout-title`, `.quote-text`) strictly use **`font-weight: 700`** and the standardized title size **`clamp(1.85rem, 1.5rem + 1.2vw, 2.6rem)`**.  
> Colors may vary depending on context (e.g. `#FFFFFF` on the gradient banner, `var(--navy)` on light sections), but font size, weight, and line-height must be **identical across all main titles on all pages**.  
> **Secondary Bold Elements:** All other bold text (`h3`, `h4`, buttons, prices, eyebrows, badges, status chips, card titles, and `strong`/`b`) must use **`font-weight: 600`**.  
> **Strict No-Emoji Rule:** Never use emojis anywhere on the site. Always use crisp, scalable inline SVG icons styled with SBS palette tokens. This extends to every other text-glyph stand-in for an icon too — a trailing arrow character (`→`) on a link, an `&times;`/`×` close button, a text-only bullet used as a checkmark — none of these render consistently across fonts/platforms and none pick up `currentColor` the way an SVG does. The one exception is an arrow used mid-sentence in actual prose to mean "leads to" (e.g. "migrating from domainA.com → domainB.com") — that's language, not a UI icon standing in for a button/link affordance.

| Style | Font Size | Weight | Line Height | Letter Spacing | Color |
|---|---|---|---|---|---|
| **Page Banner H1** | `clamp(1.85rem, 1.5rem + 1.2vw, 2.6rem)` | `700` | `1.2` | `-0.025em` | `#FFFFFF` |
| **Page Banner Sub** | `clamp(1.15rem, 2.2vw, 1.45rem)` | `500` | `1.3` | `0.01em` | `rgba(255, 255, 255, 0.94)` |
| **H1 (Hero Heading)** | `clamp(1.85rem, 1.5rem + 1.2vw, 2.6rem)` | `700` | `1.2` | `-0.025em` | `var(--navy)` |
| **H2 (Section Titles)** | `clamp(1.85rem, 1.5rem + 1.2vw, 2.6rem)` | `700` | `1.2` | `-0.025em` | `var(--navy)` |
| **H3 (Card Titles / Callouts)** | `1.15rem - 1.35rem` | `600` | `1.35` | `-0.015em` | `var(--navy)` |
| **Eyebrow / Kicker** | `0.82rem` (13px) | `600` | `1.4` | `0.08em` (Uppercase) | `var(--slate)` |
| **Buttons & Interactive** | `0.95rem - 0.98rem` | `600` | `1.4` | `normal` | `#FFFFFF` / `var(--navy)` |
| **Plan Prices & Tags** | `2.1rem / 0.88rem` | `600` | `1` | `normal` | `var(--navy)` / `var(--brand-coral)` |
| **Lead Paragraph** | `clamp(1.05rem, 0.95rem + 0.3vw, 1.2rem)` | `400` | `1.65` | `normal` | `var(--slate)` |
| **Body Copy & Details** | `0.98rem` (15.5px) | `400 / 500` | `1.55` | `normal` | `var(--navy)` |
| **Footnote & Bold Emphasis** | `0.88rem` (14px) / `<strong>` | `600` | `1.5` | `normal` | `var(--slate)` |

---

## 3. Elevation, Shadows & Radii

### 3.1 Border Radii
```css
--radius-sm: 8px;       /* Tags, small pills, code badges */
--radius-md: 16px;      /* Standard cards, addon boxes, visual containers */
--radius-lg: 24px;      /* Main pricing cards, story visual wrappers, CTA banners */
--radius-xl: 32px;      /* Extra-large feature containers */
--radius-pill: 9999px;  /* Buttons, status chips, notification tags */
```

### 3.2 Shadows
```css
--shadow-subtle: 0 1px 3px rgba(30, 33, 64, 0.06), 0 4px 10px rgba(30, 33, 64, 0.04);
--shadow-card: 0 1px 3px rgba(30, 33, 64, 0.08), 0 4px 14px rgba(30, 33, 64, 0.05);
--shadow-card-hover: 0 12px 28px -6px rgba(30, 33, 64, 0.12), 0 4px 12px rgba(30, 33, 64, 0.06);
--shadow-floating: 0 14px 36px -4px rgba(30, 33, 64, 0.12), 0 2px 8px rgba(30, 33, 64, 0.04);
--shadow-featured: 0 16px 40px -8px rgba(58, 83, 155, 0.22), 0 4px 14px rgba(30, 33, 64, 0.06);
```

---

## 4. Spacing, Containers & Layout Rules

### 4.1 Max Widths
- **Main Container:** `max-width: 1200px; padding: 0 24px; margin: 0 auto;`
- **Narrow Content (Headers, FAQs, Centered Copy):** `max-width: 720px; margin: 0 auto;`
- **Banner / Title Inner:** `max-width: 860px; margin: 0 auto;`

> **Anti-Pattern — Shorthand Padding Overriding Side Padding:** Never add vertical-only spacing to an element that also carries `.container` by writing `padding: <top> 0 <bottom>` (3-value) or `padding: <vertical> 0` (2-value). Both forms explicitly set left/right to `0`, which wins over `.container`'s `padding: 0 24px` (same specificity, later in source order) — the 24px side padding silently disappears. It's masked on wide viewports (the `max-width: 1200px` auto-margin still creates visual breathing room) but breaks completely once the container goes full-width on mobile/tablet, leaving content flush against the screen edge. Always set `padding-top` / `padding-bottom` individually instead, and never touch `padding-left`/`padding-right` on a `.container` element.

### 4.2 Section Vertical Rhythm
- **Default Section Padding:** `padding: clamp(70px, 8vw, 110px) 0;`
- **Tight Section Padding:** `padding: clamp(40px, 5vw, 65px) 0;`
- **Hero Section:** `padding: clamp(48px, 6vw, 76px) 0 clamp(40px, 6vw, 70px);`
- **Page Title Banner:** `padding: clamp(52px, 6vw, 76px) 24px;`

> **Anti-Pattern — Stacked Whitespace:** Two consecutive sections that are both plain white with no border/background change will double up their `.section-space` padding (bottom of one + top of the next), producing up to ~220px of dead space. This is especially visible when the first section ends in something visually light (a disclaimer line, a small note). When that happens, override `padding-bottom` on the first section to a smaller explicit value (e.g. `clamp(30px, 4vw, 50px)`) instead of leaving the default `section-space` value on both sides.

---

## 5. Standard Component Specifications

### 5.1 Top Page Title Banner (Full-Width Gradient)
Placed immediately inside `<body>` before any content section.  
**Design Standard:**
- Clean, focused, and high-impact.
- Gradient background with soft layered atmospheric radial meshes (`radial-gradient` + blurred floating ambient pseudo-elements).
- Centered bold H1 title + clear subtitle in parentheses.
- **No pill badge on top** (per brand direction: clean and un-cluttered).

```html
<section class="page-title-banner" aria-label="Page Title">
  <div class="page-title-banner-mesh" aria-hidden="true"></div>
  <div class="container page-title-inner">
    <h1 class="page-banner-h1">Service Name / Page Title</h1>
    <p class="page-banner-sub">(Subcategory / Short Scope)</p>
  </div>
</section>
```

```css
.page-title-banner {
  position: relative;
  overflow: hidden;
  background: var(--brand-gradient);
  padding: clamp(52px, 6vw, 76px) 24px;
  text-align: center;
  color: #FFFFFF;
  box-shadow: 0 6px 28px rgba(2, 80, 197, 0.18);
}
.page-title-banner::before {
  content: "";
  position: absolute;
  inset: 0;
  background-image:
    radial-gradient(circle at 14% 20%, rgba(255, 255, 255, 0.2) 0%, transparent 40%),
    radial-gradient(circle at 86% 80%, rgba(212, 63, 141, 0.32) 0%, transparent 50%),
    linear-gradient(180deg, rgba(255, 255, 255, 0.08) 0%, rgba(0, 0, 0, 0.08) 100%);
  pointer-events: none;
}
.page-title-banner-mesh {
  position: absolute;
  inset: 0;
  pointer-events: none;
  overflow: hidden;
}
.page-title-banner-mesh::before,
.page-title-banner-mesh::after {
  content: "";
  position: absolute;
  border-radius: 50%;
  filter: blur(55px);
  opacity: 0.22;
}
.page-title-banner-mesh::before {
  width: 320px;
  height: 320px;
  background: #FFFFFF;
  top: -120px;
  left: 8%;
}
.page-title-banner-mesh::after {
  width: 280px;
  height: 280px;
  background: var(--brand-coral);
  bottom: -80px;
  right: 10%;
}
.page-title-inner {
  position: relative;
  z-index: 2;
  max-width: 860px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  align-items: center;
}
.page-banner-h1 {
  font-size: clamp(1.85rem, 1.5rem + 1.2vw, 2.6rem);
  font-weight: 700;
  line-height: 1.2;
  color: #FFFFFF;
  letter-spacing: -0.025em;
  margin: 0 0 10px;
  text-shadow: 0 2px 16px rgba(2, 40, 100, 0.3);
}
.page-banner-sub {
  font-size: clamp(1.15rem, 2.2vw, 1.45rem);
  font-weight: 500;
  color: rgba(255, 255, 255, 0.94);
  letter-spacing: 0.01em;
  margin: 0;
  text-shadow: 0 1px 8px rgba(0, 0, 0, 0.18);
}
```

---

### 5.2 Buttons System
All SBS buttons use full pill rounding (`border-radius: 9999px`), bold weight (`700`), and smooth transitions.

```html
<!-- Primary Action Button -->
<a href="/contact/" class="btn btn-primary">Book a Free Consultation</a>

<!-- Secondary / Outline Button -->
<a href="#pricing" class="btn btn-outline">View Pricing & Plans</a>

<!-- Card Action Buttons — every priced card/addon box gets one -->
<a href="https://order.sitesbysara.com/configure?id=<ID>" class="btn-plan btn-plan-primary">Order Now</a>
<a href="https://order.sitesbysara.com/configure?id=<ID>" class="btn-plan btn-plan-outline">Order Now</a>
```

> **Card button rule:** Every pricing card and every priced addon box uses the label **"Order Now"**, linking to `https://order.sitesbysara.com/configure?id=<ID>` — a deep link into the live `/configure` wizard that pre-selects that exact service/tier. The `<ID>` must be looked up per exact tier (not guessed or reused across tiers) from the "Configure Wizard Links" reference tool; a compound ID like `122-1` or `130-1` is a single token, used exactly as given. If a card's displayed price/copy doesn't correspond to any real entry in that tool (this happens — some live-site copy doesn't match a configurator line item 1:1), leave that button's existing label and destination alone rather than mislabeling it "Order Now" with nowhere real for it to go. This replaced the older "Book Consultation" / "Select Service" / "Select Plan" card-button labels sitewide (2026-09-13) — never reintroduce those on a new page.

```css
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-family: var(--font);
  font-size: 0.98rem;
  font-weight: 700;
  padding: 13px 28px;
  border-radius: var(--radius-pill);
  cursor: pointer;
  transition: all 0.2s ease;
  border: 1.5px solid transparent;
  text-decoration: none;
  white-space: nowrap;
}

/* Primary Button: Gradient Fill + Gradient Hover Glow */
.btn-primary {
  background: var(--brand-gradient);
  color: #FFFFFF;
  box-shadow: 0 4px 16px rgba(2, 80, 197, 0.28);
}
.btn-primary:hover {
  background: var(--brand-gradient-hover);
  transform: translateY(-1px);
  box-shadow: 0 6px 22px rgba(212, 63, 141, 0.35);
}

/* Outline Button: Crisp Blue Border + Warm Peach Hover */
.btn-outline {
  background-color: transparent;
  color: var(--brand-blue);
  border-color: var(--brand-blue);
}
.btn-outline:hover {
  background-color: var(--brand-peach);
  border-color: var(--brand-blue);
  color: var(--brand-blue);
}

/* Pricing Card Buttons (Full Width) */
.btn-plan {
  width: 100%;
  display: block;
  text-align: center;
  padding: 12px 20px;
  border-radius: var(--radius-pill);
  font-weight: 700;
  font-size: 0.95rem;
  transition: all 0.2s ease;
  margin-bottom: 24px;
}
.btn-plan-primary {
  background: var(--brand-gradient);
  color: #FFFFFF;
  border: none;
  box-shadow: 0 4px 12px rgba(2, 80, 197, 0.25);
}
.btn-plan-primary:hover {
  background: var(--brand-gradient-hover);
  transform: translateY(-1px);
  box-shadow: 0 6px 18px rgba(212, 63, 141, 0.32);
}
.btn-plan-outline {
  background-color: transparent;
  border: 1.5px solid var(--border);
  color: var(--navy);
}
.btn-plan-outline:hover {
  border-color: var(--brand-blue);
  color: var(--brand-blue);
  background-color: var(--brand-peach);
}
```

#### 5.2.1 Every Interactive State Must Explicitly Restate Its Own Color (Live-Theme Bleed)
**Real incident, found on the live site (2026-09-16):** once pasted into WordPress, several buttons and links rendered invisible text on hover or on focus — e.g. a white "SUBSCRIBE"-style button losing its white text on hover, a coral "Read less" toggle going white-on-white when focused. Root cause: our own CSS only declared `color` for *some* interaction states (commonly the base state and `:hover`) and never declared it at all for `:focus`/`:focus-visible`/`:active`. Wherever our rule was silent for a given state, the browser fell through to the live theme's own generic `a`/`button` state styling — which uses a completely different color — instead of inheriting anything from us. This is not a specificity fight we lost; it's a rule we never wrote.

**The fix, and the rule going forward:**
- **Any class that sets `color` (or a background a text color depends on for contrast) in its base rule must restate that exact property in `:hover`, `:focus`, `:focus-visible`, AND `:active` — chained into one selector list, one shared declaration block.** Never leave a state to "inherit" styling from a sibling state's rule; write it out every time, even when the value doesn't change between states (e.g. `.testimonial-toggle` only visually changes on `:hover`, but `:focus`/`:active` still need their own explicit `color: var(--brand-coral-hover) !important;` line so the theme has nothing to fill in).
  ```css
  /* WRONG — :focus and :active are silently left to the theme */
  .btn-primary { color: #FFFFFF; background: var(--brand-gradient); }
  .btn-primary:hover { color: #FFFFFF; background: var(--brand-gradient-hover); }

  /* RIGHT — every interactive state is explicit */
  .btn-primary { color: #FFFFFF; background: var(--brand-gradient); }
  .btn-primary:hover,
  .btn-primary:focus,
  .btn-primary:focus-visible,
  .btn-primary:active {
    color: #FFFFFF !important;
    background: var(--brand-gradient-hover);
  }
  ```
- **`!important` on the `color` (and `background-color` where contrast depends on it) declaration is deliberate, not sloppy** — we have direct, repeated evidence the live theme's own state styling wins the cascade otherwise. This matches precedent already in the codebase before this fix (`.cta-button`, `.custom-footer-link-strong`, `.partner-popup-btn` all already used `!important` for exactly this reason). Don't add `!important` anywhere else on these rules — only on the color-contrast-critical properties.
- **Applies to every clickable element with its own text/icon color**: `.btn-primary`/`.btn-outline`/`.btn-plan-primary`/`.btn-plan-outline`, every `.story-link`-style inline text link, icon-only buttons whose SVG uses `stroke="currentColor"` (a close "×" button, a slider nav arrow, a hamburger icon), circular social icons, tab pills, and any custom `<a>`/`<button>` styling anywhere in `header.html`/`footer.html`/every landing page.
- **Does not apply to purely decorative hover changes** on non-interactive elements (a `<div>` card's `transform`/`box-shadow`/`border-color` lift-on-hover) — those aren't focusable and don't carry a theme-bleed risk. Don't blanket-apply `:focus` states to things a user can't focus.
- When auditing a page for this, grep for `:hover {` blocks whose body contains a real `color:` property (not `border-color`/`background-color` as a false-positive substring match) and confirm a `:focus` rule exists for that same selector — that's the fast way to find every remaining gap.

---

### 5.3 Eyebrow / Kicker Badge
Appears above section titles to categorize context:
```html
<div class="eyebrow">
  <span class="eyebrow-dot"></span>
  Zero Data Loss
</div>
```
- Dot is `7px × 7px` circle with `background-color: var(--coral);` (or `var(--brand-blue)`).
- Text is `0.82rem`, uppercase, `font-weight: 600`, letter-spacing `0.08em`.

---

### 5.4 Hero Section Layout
- Two-column grid (`1.05fr 0.95fr`) with `gap: clamp(40px, 6vw, 80px)`.
- Left: Eyebrow + `h2-title` + `lead-text` + `.btn-group` + `.hero-footnote`.
- Right: `.hero-visual-wrap` containing `.hero-image-card` with 4:3 WebP dashboard mockup and subtle border + rounded corners (`border-radius: 20px`).

---

### 5.5 Alternating Storytelling Feature Rows (High Breathing Room)
Used for deep feature breakdowns:
```html
<div class="story-row">
  <div class="story-text-col">
    <div class="eyebrow"><span class="eyebrow-dot"></span>Category</div>
    <h2 class="story-title">Heading</h2>
    <p class="story-desc">Detailed explanation...</p>
    <a href="#pricing" class="story-link">Action link →</a>
  </div>
  <div class="story-visual-col">
    <div class="story-image-card">
      <img src="images/name.webp" alt="..." width="520" height="390" />
    </div>
  </div>
</div>

<!-- Alternating reversed row -->
<div class="story-row is-reversed"> ... </div>
```
- **Spacing:** `gap: clamp(40px, 6vw, 80px); margin-bottom: clamp(60px, 8vw, 100px);`
- **Links (`.story-link`):** `color: var(--brand-coral); font-weight: 600;` transitions to `var(--brand-coral-hover)` with rightward nudge `transform: translateX(4px)`.

---

### 5.6 Pricing Grid & Cards (4-Col or 3-Col)
- Outer container has subtle border and card radius (`--radius-lg: 24px`), typically wrapped in a `.pricing-outer-container` (white surface, `--border-card`, `--shadow-card`, generous internal padding) that also holds the shared top bar, included-inclusions note, dividers, and any secondary offer box for the same pricing section.
- **Featured Card (`.is-featured`):**
  - Relative elevation with gradient top badge (`Most Popular` / `Recommended`).
  - Outline with `var(--brand-blue)` and subtle floating box-shadow.
  - Primary button (`btn-plan-primary`).
  - Feature checkmarks tinted in brand blue (`#3A539B`).
- **Standard Cards:** Clean white surface, gray border, green checkmarks (`#1E8E3E`), outline button.
- **Every card must contain its own `plan-features-label` + `plan-features-list`.** Do not hoist shared inclusions (e.g. "Mobile-responsive", "Training included") into one shared row below the grid — put them inside each card, even when the same 3–4 bullets repeat across every tier. A shared row below the grid reads as incomplete/unfinished on review.
- **Badge honesty rule:** Only give a card a `featured-badge` when you have a literal, factual descriptor for it — either the source data names it that way (e.g. `Services-info.html` literally says `"Standard (Most Popular)"`), or the descriptor is objectively true and derivable from the data itself (e.g. `"Fewest Pages"`, `"Single-Page Store"`). Never invent a popularity/value claim (`"Most Popular"`, `"Best Value"`, `"Most Common Starting Point"`) that isn't stated in the source.
- Standard class names to reuse verbatim across pages: `pricing-grid-4`, `pricing-card-col`, `featured-badge`, `plan-name`, `plan-price-row`, `plan-price`, `plan-period`, `plan-subtext`, `plan-features-label`, `plan-features-list`, `btn-plan` / `btn-plan-primary` / `btn-plan-outline`. Don't rename these per page — consistency across pages matters more than a locally "nicer" name.
- **Checkmark icon (standardized 2026-09-16):** every `plan-features-list li` checkmark — and any other "included/differentiator" checklist bullet sitewide, like `about.html`'s "What Sets Us Apart" cards — uses this exact path, never a smaller/cramped one:
  ```html
  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    <path d="M20 6 9 17l-5-5"></path>
  </svg>
  ```
  The previous path (`M9 12l2 2 4-4`) drew a check confined to the lower-right quadrant of the 24×24 box, so even at 16–18px it read as small and lopsided. This path spans corner-to-corner of the same viewBox, so it reads as a bold, correctly-proportioned check at the same rendered size. Color still comes from `currentColor` + a parent rule (`.pricing-card-col.is-featured` → brand blue, `:not(.is-featured)` → green per the Standard/Featured split above) — only the `<path d>` and `stroke-width` changed, not the color mechanism. Don't confuse this with the unrelated shield-plus-check compound badge icon (`.hero-badge-pill`, `.app-icon-img-wrap`) used for "verified/secure" trust badges elsewhere — that one keeps its own two-path shield shape.

#### 5.6.1 Many-Tier Services — One Card Per Real Tier (Superseded 2026-09-13)
**Deprecated approach — do not use:** this section previously said to group many tiers (e.g. a page-count-scaled WordPress build) into 3–4 representative "starting at $X" cards with the full list hidden behind a `<details class="pricing-breakdown-details">` disclosure. **This was explicitly rejected by the client**: every real tier is individually orderable (each has its own ID in the `order.sitesbysara.com` configure wizard — see §5.2's Order Now rule), and a grouped "starting at" card can only link to one of several real Order Now destinations, which is misleading. `custom-development.html`'s WordPress Website section was rebuilt from this pattern into 11 separate cards as the reference example.

**Current rule:** give **every** real tier its own full `pricing-card-col`, each with its own exact price and its own `Order Now` link — never a range, never "starting at." Keep the class name `pricing-grid-4` regardless of tier count; the grid simply wraps into additional rows (11 tiers in a 4-column grid wraps to 4+4+3). Only the smallest tier may carry an objectively-derivable badge (e.g. `"Fewest Pages"`); do not invent a name for tiers the source only labels by quantity/range (e.g. keep `"21–30 Pages"` as the card title verbatim, not "Growth" or "Enterprise").

### 5.7 Addon Services Grid
- 2x2 or 4-column clean card grid with `--bg-light` or pure white.
- Features prominent price badge `.addon-price-tag` styled with `color: var(--brand-coral)` and bold typography.

### 5.8 8-Step Scope / Process Cards
- Compact 4-column responsive grid.
- Each step features a numeric badge (`.scope-num`):
  ```css
  .scope-num {
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background-color: var(--brand-blue-tint);
    color: var(--brand-blue);
    font-weight: 600;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  ```

### 5.9 FAQ Accordion (`<details>` / `<summary>`)
- No heavy JS dependencies — uses native semantic `<details class="faq-item">`.
- Distinct border divider, smooth cursor hover, custom `+` icon that rotates `45deg` into an `×` when open.

### 5.10 Final CTA Banner Box
```html
<section class="cta-banner-section">
  <div class="container">
    <div class="cta-banner-box">
      <div class="cta-banner-left">
        <h2 class="h2-title">Headline</h2>
        <p class="lead-text">Sub-copy...</p>
        <a href="/contact/" class="btn btn-primary">Primary Action</a>
      </div>
      <div class="cta-banner-checklist">
        <!-- Bullets with checkmarks -->
      </div>
    </div>
  </div>
</section>
```
- Background is `--brand-peach` (`#FCEFE5`).
- Border: `1.5px solid var(--brand-peach-hover)`.

---

### 5.11 Services Directory Grid (All-Services Page)
Used on the top-level `all-services.html` index that lists every landing page as a card. Card content order is fixed: **icon → title → short description → price range → "See More" button.**

```html
<div class="service-directory-card">
  <div class="service-directory-icon">
    <svg><!-- niche-relevant icon, 24-26px --></svg>
  </div>
  <h3 class="service-directory-title">Service Name</h3>
  <p class="service-directory-desc">One or two sentences, pulled from that page's own hero/meta description — never new copy invented for the directory.</p>
  <div class="service-directory-price-row">
    <span class="service-directory-price-label">Price Range</span>
    <span class="service-directory-price-value">$X – $Y</span>
  </div>
  <a href="service-page.html" class="service-directory-btn">See More</a>
</div>
```

- Grid is `repeat(3, 1fr)` on desktop — **3 cards per row, not 2 or 4** — collapsing to `repeat(2, 1fr)` at `≤1024px` and `1fr` at `≤600px`.
- When the card count isn't a multiple of 3, center the remainder row instead of leaving it left-aligned: e.g. for 4 cards, target the last card with `grid-column: 2;` at desktop so it centers under the middle column on its own row. Reset to `grid-column: auto;` inside the ≤1024px breakpoint where the grid drops to 2 columns.
- The description and price range must be pulled from the linked page's own content (hero copy, meta description, pricing section) — the directory is a summary, not a new source of claims.
- Every time a new service landing page is added, add its card here in the same pass — the directory must stay in sync with the set of pages that exist.

---

### 5.12 Site Header
Standalone reusable component, built in its own `header.html` file (same pattern as `title-banner.html` and `footer.html`).

**Design Standard — white, single-row, sticky.** The original build was two-row (see history note below); it was rebuilt single-row once the client supplied a smaller reference menu (`sbs-megamenu-preview.html`) that collapsed 7 top-level items down to 5 (Company, Services, Portfolio, Contact, Blog) — logo + 5 nav items + 2 buttons + hamburger fits `max-width:1200px` comfortably where 7 items didn't.
- **`.custom-header-inner`:** one flex row — logo (left), nav (center, `flex:1` so it centers in the remaining space), action buttons + hamburger (right).
- **Desktop dropdowns are JS-driven, not CSS-only `:hover`.** This changed from the earlier CSS-only approach because the Services item is a 4-column mega-menu that needs a dimming backdrop (`.custom-mega-overlay`) synced to open/close state — a separate overlay element can't react to a pure-CSS `:hover` on a distant sibling without JS. One shared `openDropdown()`/`closeAllDropdowns()` pair drives both the simple one-column dropdowns (Company/Portfolio/Contact) and the mega dropdown (Services): hover-intent on desktop (with a 160ms close delay so moving the mouse from trigger to panel doesn't close it), click-to-toggle (also works on desktop, required on touch/mobile-width-but-not-hamburger cases), Escape key, backdrop click, and outside click all close it.
- **Mega dropdown (`.custom-dropdown-mega`):** `position:fixed; top:88px` (clears the single-row header height), centered via `left:50%; transform:translateX(-50%)`, `width:min(1200px, calc(100% - 32px))`. 4 columns (`.custom-mega-grid`), each with a colored icon + title (`.custom-mega-col-icon.icon-blue/-coral/-peach/-green`) and one or more labeled subgroups (`.custom-mega-sub-label`).
- **"Coming Soon" convention:** every mega-menu / mobile-accordion service link that maps to a page we've actually built gets that page's real href (sourced from `all-services.html`'s own "See More" links — never invented). Every item with no built page gets `href="#"`, class `.custom-mega-link.is-soon` (or `.custom-m-link.is-soon` on mobile), and a trailing `.custom-badge-soon` pill reading "Coming Soon". A delegated click handler on `.is-soon` calls `preventDefault()` so the dead `#` href doesn't jump the page to top. When a reference menu lists several items that we already built as one merged page (e.g. "WooCommerce Stores" + "WooCommerce Design Refresh" + "Add Pages/Posts" all live inside `woocommerce-stores.html`), only the single real page is listed — the other line items are dropped, not duplicated with the same link.
- **Mobile (`≤992px`):** nav + both action buttons hide; only logo + hamburger remain. The hamburger opens a right-side off-canvas panel (`position:fixed`, `translateX(100%)` → `translateX(0)`, dark overlay behind it) containing the same 5 sections rebuilt as JS accordions (`.custom-m-acc-item`, single-open-at-a-time, `max-height` transition) rather than native `<details>` — kept consistent with the desktop mega-menu's JS-driven approach and its Coming Soon badge logic. Both action buttons repeat at the bottom of the panel, full-width.
- **Never change, drop, or rewrite a link when building this component from a client-supplied menu export**, other than the merge/Coming-Soon handling above, which is an explicit, instructed exception — not a silent edit.
- Sticky via `position: sticky; top: 0` (not `fixed` — avoids needing to manually offset page content). A `scroll` listener toggles `.custom-is-scrolled` past `4px` of scroll, adding a soft shadow so the header reads as flush/seamless at the very top of the page and gains definition once content scrolls beneath it.
- *History:* a single-row layout was tried first for the ORIGINAL 7-item menu and rejected — with one item (Marketing) carrying a 10-item mega-menu, everything fighting for one row inside `max-width:1200px` overflowed regardless of viewport width, so it was split into two rows. That two-row build stayed in place until the client-supplied replacement menu (5 items, all under one `Services` mega-menu) made single-row viable again.
- **`position: sticky` breaks silently inside Elementor** if any ancestor between the header and the page (a section/container/column, or `.elementor-widget-wrap`) has `overflow` set to anything but `visible` — Elementor sets this automatically in several cases (any section using a Shape Divider, or manually via Advanced → Overflow). First check Elementor's own Overflow setting on the header section and its parents. As a defensive backstop, the header's script also walks up from itself on load (and once more ~1s later, to catch anything Elementor applies asynchronously) and forces any non-`visible` ancestor back to `visible` — stopping before `<body>`/`<html>` so it doesn't fight the theme's own horizontal-scroll fix or the off-canvas menu's body-scroll-lock.
- **Logo load priority:** the header logo is the page's LCP element and must never wait behind normal image discovery. It carries `loading="eager"`, `fetchpriority="high"`, `decoding="sync"`, and the file opens with a `<link rel="preload" as="image" fetchpriority="high">` pointing at the same URL — without these, a noticeable load delay shows up on every page even though the image is small, because the browser (or an overly-aggressive theme/plugin lazy-load script) doesn't otherwise know it's above-the-fold and urgent.
- **Menu change 2026-11-20 (client request):** the top-level "Contact" item is now **Resources** (desktop dropdown and mobile accordion), and the "Web Presence Assessment" button left the header actions and the off-canvas actions. It is now **Web Presence Assessment** (`/web-presence-assessment/`, second item under Resources, after Contact Us; first named "Pre-Consultation Questions" at `/business-assessment/`, renamed 2026-11-20 because the consultation page now has its own pre-consultation questions step), same tab because it is an own-site link. **Order Online** (`/order-online/`, 5.49) was added right after it the same day, so Resources is now Contact Us, Web Presence Assessment, Order Online, Frequently Asked Questions (`/faq/`, 5.51, added the same day), Client Support, Subscribe to Newsletter, Become a Partner. The desktop header now carries only search and "Book a Free Consultation"; the off-canvas panel keeps the phone and Book buttons. Keep the desktop dropdown and the mobile accordion lists identical. The old target was the subdomain `https://business-assessment.sitesbysara.com/`; `/business-assessment/` returned 404 on 2026-11-19; the page now lives at `/web-presence-assessment/`, which also has to be created on the WordPress side (page name "Web Presence Assessment").

#### 5.12.1 WordPress-Safe Class Naming (applies to every pasteable component)
`header.html` and `footer.html` are pasted directly into a live WordPress site (via an Elementor HTML widget) alongside a theme and other plugins whose CSS we don't control. Generic class names collide:
- **Every class in `header.html` and `footer.html` is prefixed `custom-`** (e.g. `.container` → `.custom-container`, `.btn-primary` → `.custom-btn-primary`, `.header-menu` → `.custom-header-menu`). This was retrofitted after the unprefixed version's `.container`/`.btn`/`.btn-primary` (and the reset's bare `a`/`ul`/`button` selectors) leaked into and altered unrelated elements elsewhere on the live page — a real incident, not a hypothetical.
- IDs (`id="siteHeader"`, `id="hamburgerBtn"`, etc.) were left unprefixed — they're already page-unique by definition and specific enough (camelCase, multi-word) to not collide.
- **When doing a bulk rename like this, watch for two traps:** (1) substring collisions — `.header-top` naively string-replaced will also corrupt `.header-top-inner`; match whole tokens only (not preceded/followed by a word character or hyphen). (2) prose comments that happen to contain the same word for an unrelated reason — e.g. a comment explaining Elementor's own DOM structure said "...a section/container/column..." where "container" refers to Elementor's concept, not our `.container` class; blindly renaming inside comments would have corrupted that sentence into nonsense. Scope the rename to actual CSS selectors and `class="..."` attribute values, not the entire file text.
- This prefixing rule applies to **any future standalone component file** meant to be pasted into the live site outside of our own landing pages (which stay unprefixed, since each landing page is a fully self-contained document with no competing CSS on the same page).

---

### 5.13 Site Footer
Standalone reusable component, built in its own `footer.html` file (same pattern as `title-banner.html`) — not spliced into the individual landing pages by default.

**Design Standard — light, 4-column grid with vertical link lists. Not a dark mega-footer, not a single flattened row either — both were tried and corrected on client review.**
- Light surface (`--bg-light: #F9FAFD`) with a `1px solid var(--border-light)` top border as the only separation from page content above.
- **4-column grid on desktop** (`1.3fr 1fr 1fr 1.1fr`):
  1. **Brand** — real image logo (`<img>`, not styled text), one-sentence description, all 7 of the live site's social links (Facebook, Instagram, Twitter, Pinterest, LinkedIn, YouTube, TikTok) as small circular icons in a `flex-wrap` row — match the live site's actual social link set exactly rather than curating it down; use the link's real destination even if the live site's own CSS class name for it is mislabeled (e.g. its "TikTok" link is classed `social medium` on the live site — go by the href, not the class).
  2. **Services** — vertical link list to every landing page, ending in a bold coral "View All Services →".
  3. **Company** — vertical link list (About Us, Portfolio, Awards, Blog, Contact).
  4. **Get in Touch** — in this exact order: the site's actual `book-free-consultation.jpg` promo image (sized large enough to keep its own baked-in "Book a Free Consultation" text legible — 140px, not a small icon-sized crop), then phone, then email, each on its own line below the image.
- A too-sparse 4-link single row and an over-cropped 56px version of the same image were both tried first and corrected — the working balance is the full column layout above with the promo image large enough to read.
- Below a second hairline divider: a compact bottom bar with the copyright/DBA disclosure line on the left and Terms of Service / Privacy Policy on the right.
- Collapses to 2 columns at `≤992px`, 1 column at `≤600px`.
- Every link must be a real, confirmed URL — verified against the live site's actual nav/footer hrefs, never guessed. Internal links to our own pages use relative filenames (`all-services.html`); everything else points at the confirmed live `sitesbysara.com` path.
- **Logo:** use the real brand logo image, not styled text — pulled from the live site's actual asset URL. If the source PNG has a baked-in light background (not transparent), placing it on an equally light footer background needs no extra framing; only wrap it in a white card if the footer surface is dark enough to clash.
- **Newsletter CTA above the footer (2026-11-11):** the footer has no room for a signup form, so `footer.html` starts with a `<section class="custom-newsletter-cta">` (before the `<footer>`, same paste) that links to `/newsletter/`; the signup form itself stays on that page (§5.21), nothing is submitted from the banner. It is one rounded (28px) brand-gradient card (deep blue at the left, where the text sits, to pink; a fine dot texture fading out to the right) that overlaps the footer's top edge by `--nl-overlap` (`clamp(40px, 5vw, 64px)`): the section has a negative bottom margin and a white background that stops at the overlap, and `.custom-newsletter-cta + .custom-site-footer` adds the same amount of top padding, so keep the two clamps equal and keep the banner directly before the footer. Content: pill eyebrow "Stay Updated", h2 "Get our monthly newsletter", one sentence taken from the newsletter page's own copy (industry news, Sites by Sara updates, exclusive monthly discounts), and a white pill button "Subscribe Now" with an arrow that nudges on hover (all states set the color with `!important`, white focus ring). The right column is a decorative, `aria-hidden` mock-up of a newsletter issue (white card with a gradient masthead, skeleton lines and a gradient chip, tilted -5deg and poking above the card's top edge, over a translucent tilted back card) plus a round envelope badge with a coral "new" dot; the two float gently with transform-only animation, switched off under `prefers-reduced-motion`. At `<=760px` the mock-up is hidden and the card is one column; at `<=480px` the button is full width. Hidden when printing. Classes follow the `custom-` prefix rule (§5.12.1) and the heading is scoped as `.custom-newsletter-cta .custom-newsletter-title` so a theme's `h2` rules cannot win.

---

### 5.14 Homepage
**Single combined component as of 2026-09-21 — `home-body.html` now contains the hero too.** Originally split into two standalone reusable components (`home-hero.html` and `home-body.html`, same pasteable-component pattern as `header.html`/`footer.html`) specifically to make room for a Trustindex testimonial shortcode between them; recombined into one file by explicit instruction once that split was no longer needed ("combine home hero and home body, we don't need to split that anymore"). `home-hero.html` no longer exists — its `:root` tokens (deduped against home-body's own, `--yellow`/`--shadow-floating` were the only ones unique to it), its CSS, its `<section class="home-hero-root">` markup (now the first child of `.home-body-root`), and its JS (now its own `<script>` block, right before the existing testimonials-lightbox script) were merged directly into `home-body.html`. Paste order is now simply: Trustindex testimonial shortcode → `home-body.html` (the combined file's own testimonials section still exists independently below the hero, per the pre-existing dual-marquee section — the Trustindex widget is a separate plugin embed elsewhere on the live page, not a replacement for it).

- **Why it was split in the first place (historical, no longer the reason for two files):** the live homepage's testimonial slider is a Trustindex plugin widget rendered via a WordPress shortcode. Its container carries `data-pid="wp-widget"` and no portable widget-ID — the rendering is tied to the WordPress plugin/account context, not a generic copy-paste embed, so it couldn't be reliably reproduced in static HTML, so the hero and body were kept as separate pastes with the shortcode sandwiched between them. That constraint apparently no longer applies to how this page gets assembled — if it resurfaces, re-split rather than trying to embed a WordPress shortcode inside this static file.
- **`home-body.html` was briefly split a second time** (into `home-body-part-1.html` / `home-body-part-2.html`) to make room for a client-supplied portfolio shortcode in place of the hand-built portfolio section — then un-split once the client instead handed over real markup/CSS for a custom portfolio interaction to integrate directly into the page. **Don't re-split unless a genuine non-reproducible WordPress widget (like Trustindex) requires it** — a client handing over their own HTML/CSS for a section is not that case; reimplement it in our own component vocabulary instead, the same as everything else on this page.
- **First pass copied the live page's flat structure with only new colors — rejected.** The client wanted an actual redesign (new structure, genuinely more modern hero, additional real content pulled from elsewhere on the site), not a reskin of the existing layout. The rule going forward: reproducing the live homepage's section order 1:1 with our palette is not sufficient — pull our own established component vocabulary (two-column hero grids, trust ribbons, alternating story rows) the same way every service landing page does, and add grounded content the live homepage doesn't currently show if it makes the page more complete.
- **Hero is a real two-column layout, not a centered text block:** left side is eyebrow + H1 + subhead + button group + a small real trust line (star icons + "Excellent — 56 Google Reviews", sourced from the Trustindex badge's own real numbers).
- **Right side (redesigned 2026-09-17, refined same day): a 2×2 grid of real website design examples, with 2 small trust facts floating over it, not a stat-cards-only visual.** The original version filled the whole right column with 3 absolutely-positioned `.home-hero-stat-card` cards and no imagery — functional, but visually empty/"old school" once the rest of the site had real photography elsewhere. Fixed by adding `.home-hero-image-grid` (`display:grid; grid-template-columns/rows: 1fr 1fr; aspect-ratio:1/1`), 4 tiles (`.home-hero-image-tile`, `object-fit:cover`, rounded + bordered + shadowed) showing 4 *different* real hero-mockup images already generated for other service pages (`custom-web-dev-hero-1.webp`, `shopify-store-hero.webp`, `woocommerce-store-hero.webp`, `static-html-sites-hero.webp` — all real existing assets, not newly generated, and deliberately not the same 3 client portfolio screenshots already shown further down this same page in `home-body.html`'s portfolio section, to avoid repeating identical images twice on one page).
  - **First cut floated all 3 original stat facts (top-left, center, bottom-right) — client felt it took up too much space.** The center card in particular sat directly over the grid's inner seam, competing with the images for attention. Cut down to 2 floating cards only — top-left ("Since 2007") and bottom-right ("200+ Customer success stories") — and dropped "Award-Winning" from this visual entirely rather than finding it a 3rd spot; that fact isn't otherwise duplicated elsewhere on the page, so it was a deliberate content trim, not an oversight, per explicit client direction.
  - The 2 remaining cards also shrank again in this pass (`188px`→`152px` wide, `36px`→`28px` icon, tighter padding/font) so they read as small accent badges rather than competing visual elements. `z-index:2` keeps them layered above the grid; `aria-hidden="true"` stays on both (they restate facts already said in real text elsewhere on the page); the image grid itself is NOT aria-hidden since its alt text is the only place that content exists.
  - **Three responsive tiers, not two — the tablet range must NOT collapse the 2×2 grid.** The first breakpoint pass collapsed `.home-hero-grid` to one column *and* `.home-hero-image-grid` to `1fr` at the same `900px` threshold, so a tablet-width viewport got the mobile 1×4 stack instead of a properly-sized 2×2. Fixed by splitting the behavior: `@media (max-width: 900px)` only stacks `.home-hero-grid` to one column and re-centers `.home-hero-visual` (`margin: 24px auto 0; max-width: 480px`) below the copy — `.home-hero-image-grid` keeps its `1fr 1fr` columns/rows untouched, so tablet gets the exact same 2×2 composition as desktop, just relocated and capped in width so it doesn't stretch to the full text-column width. The 1×4 single-column collapse (`grid-template-columns: 1fr`, tile `aspect-ratio: 4/3`, stat cards to `position: static`) only happens in the separate `@media (max-width: 600px)` block. When adding a new responsive component, default to checking whether "stack the outer layout" and "reflow this specific grid's own column count" actually need to trigger at the same width — they frequently don't, and conflating them is what caused this bug.
- **Collapses to a `1fr` single column (the requested "1×4 on mobile") below `900px`** — same breakpoint as before. The stat cards revert to `position:static; width:100%` stacked below the grid (matching the original mobile fallback), and the grid's `aspect-ratio` resets to `4/3` per-tile instead of a `1/1` grid-wide ratio, since a single column of tall square tiles wastes far more vertical scroll than a column of 4:3 ones.
- **`home-body.html` adds two sections beyond what the live homepage shows**, both built from real content already on other pages in this project rather than invented copy:
  1. **Trust/stats ribbon** directly under the hero split point — three grounded numbers: `2007` (since, matches the live homepage's own text), `200+` (success stories, matches the live final-CTA headline), `54` (industry recognitions & awards, the exact real `<div class="award-card">` count on `awards-and-recognition.html` across all years — not the smaller 11-image homepage marquee subset, which is just a highlights reel). `.home-trust-grid` is `repeat(3, 1fr)` (not 4) to match, collapsing straight to a single stacked column at `≤820px` rather than an intermediate 2-column state, since 3 items don't divide evenly into 2.
     - **The Google reviews count (`56`, from the Trustindex badge) was removed from this ribbon (2026-09-19)** — it already appears in the hero's own real trust line ("Excellent — 56 Google Reviews"), directly above this section, so repeating it here read as duplicated rather than adding new information.
     - **A live `all-services.html` card-count stat (`20+` "Services & Solutions Offered") was tried as its replacement, then also removed the same day** — the directory isn't finished growing yet, so a live count would need continual upkeep and reads as an unstable claim rather than a settled fact, unlike `2007`/`200+`/`54` which don't change on their own. Left at 3 stats rather than force a 4th filler claim; add a 4th back only if a genuinely stable, distinct real number surfaces.
  2. **"What We Do" services overview** — a 6-card grid linking to `custom-development.html`, `woocommerce-stores.html`, `shopify-ecommerce-store.html`, `cybersecurity-packages.html`, `email-setup-migration.html`, `site-audit-priority-fixes.html`. Each card's icon and description is copied verbatim from that exact page's own `all-services.html` directory card (same "pulled from the linked page's own content" rule as §5.11) — not new copy. Ends in a "View All Services" button to `all-services.html`. This is homepage → directory navigation, which is a different case from the individual-service-page rule in §7.6 — that rule is about not adding a browse-all link *on* a service page, not about the homepage linking to the directory.
- **Portfolio section (`.home-portfolio-*`) — hover-to-scroll full-page preview.** The client supplied reference markup/CSS using a fixed-height frame (`overflow: hidden`) containing a full, un-cropped page screenshot that pans upward on hover to reveal the rest of the page, then pans back down on mouse-leave. Reimplemented in our own tokens/classes rather than using the client's raw CSS verbatim (`.homework`/`.pageh`/`.sitehover-N`):
  - `.home-portfolio-frame` is a fixed `260px` box with `overflow: hidden`; the `<img>` inside is `width: 100%; height: auto` (so it renders at its true, un-cropped tall aspect ratio) with `transition: transform 14s ease` (slowed from an initial `6s` on 2026-09-19 — the shorter duration read as an abrupt jump-scroll rather than a slow, readable pan down the page).
  - Resting state: `transform: translateY(0)` — shows the top of the page.
  - `.home-portfolio-card:hover .home-portfolio-frame img { transform: translateY(calc(-100% + 260px)); }` — `-100%` resolves against the image's own *rendered* height (not the frame's), so this works correctly regardless of each screenshot's actual aspect ratio; adding back `260px` leaves the bottom of the page exactly flush with the frame's bottom edge with zero gap, verified via computed `getBoundingClientRect()` math, not just eyeballed.
  - Kept the existing `.home-portfolio-card`/`.home-portfolio-card-footer`/`.home-portfolio-name`/`.home-portfolio-visit` shell (border, shadow, hover-lift) — only the image-frame internals changed from a static `object-fit: cover` crop to this interactive pan.
  - Real content unchanged: same 3 real sites (Leavity Bread, Girlyish Skincare, Arbor Plus), same real screenshot images and live URLs the client's snippet pointed at, same real intro paragraph.
- **Content is real, pulled live from `sitesbysara.com`** — hero headline/subhead, all 11 award badge images, the 3 real portfolio screenshots with their real live-site URLs, both Press & Publications logos/articles (BizWeekly, USA News), and the closing stats CTA. Award/portfolio/press images point directly at their real existing `sitesbysara.com` media-library URLs — this is real existing content, not a generated mockup, so §6's image-prompt workflow does not apply here.
- **Styling follows our system, not the live site's current button colors** — e.g. the live hero uses plain solid coral/white buttons; we use the established `.btn-primary` gradient for the strongest CTA ("Let's Discuss Your Project") and a new light-on-dark outline variant for the secondary action, matching how every other landing page treats its primary consultation CTA.
- **WordPress-safe class naming applies** (§5.12.1) — both files are pasted into the live homepage alongside the header, footer, and the Trustindex widget, so every class is prefixed `home-` (distinct from header/footer's `custom-` prefix, but same methodology) and every reset rule is scoped under a root class, never bare `*`/`a`/`img`.
- **Awards marquee** is a pure-CSS infinite scroll (the image list duplicated once for a seamless loop via `translateX(-50%)`), not the live site's Owl Carousel JS — avoids adding a JS dependency for a decorative logo strip. Respects `prefers-reduced-motion` by disabling the animation and falling back to manual horizontal scroll.
- **Awards marquee redesign (2026-09-16):** the original version floated the raw badge PNGs directly on the section's flat gray background at a fixed `120px` height — every badge has different baked-in transparent padding, so they visually varied in size/weight next to each other and read as dated. Fixed by wrapping each badge in its own `.home-award-tile` (white card, `var(--border-light)` border, `var(--shadow-card)`, fixed `172×128px` box, `object-fit: contain` on the image) — the same "logo sits in a normalized white slot" treatment as `web-awards.html`'s `.award-card-badge`, just without that page's title/link underneath since this is a compact marquee, not a full showcase grid. Added `.home-awards-track-wrap:hover .home-awards-track { animation-play-state: paused; }` so a visitor can actually stop the scroll to read a badge, plus a per-tile hover lift (`translateY(-3px)` + `shadow-card-hover`) for depth. The "View Our Awards" button also picked up the sitewide trailing-arrow-icon treatment (§2.2) and its `href` was corrected to the real `/awards-recognition/` slug — it had drifted to a stale `/about-us/awards/` guess from an earlier pass.
- **Portfolio cards link out to the real client sites** (`leavitybread.com`, `girlyishskincare.com`, `arborplus.us`) and press cards link to the real articles (`bizweekly.com`, `usanews.com`) — both get `target="_blank" rel="noopener noreferrer"` per §5.15, since they're genuinely external. Hero/Awards/Portfolio/CTA buttons that point at `sitesbysara.com`/`www.sitesbysara.com` stay same-tab.
- **Local testing note:** `resize_window`'s mobile/custom viewport emulation did not reliably apply when previewing these fragment files directly (window.innerWidth stayed at desktop size regardless of the requested preset). Verified responsive behavior instead via a same-origin `<iframe>` with a fixed pixel width injected via `javascript_exec` — a reliable workaround when the viewport tool itself is misbehaving for a given file. Similarly, CSS `:hover` interactions on a `computer` hover action can't always be checked live via `getComputedStyle` (a stale/ambiguous match), so verify hover-triggered transforms by setting `transition: none` and the target `transform` directly via `javascript_exec`, then read `getBoundingClientRect()` — deterministic, not screenshot-dependent. A `.claude/launch.json` (`sbs-static-preview`, Python `http.server` on port 8420) now exists in this project for serving these fragment files over `http://localhost` during testing, since `file://` previews of files handled as static snapshots also block real interaction.
- **Testimonials dual marquee (2026-09-17):** `.home-testimonials-section` inserted directly after the Trust Ribbon, before "What We Do" — pulls all 31 real testimonials straight from `testimonials.html` (not a curated subset) and splits them across two independently-scrolling tracks: top track (16 quotes) scrolls left-to-right, bottom track (15 quotes) scrolls right-to-left. Opposite directions read as more dynamic than two rows scrolling the same way. Same marquee mechanics as the Awards section (§5.14 above): each track's card list is duplicated once in the DOM (`aria-hidden="true"` on the copy) for a seamless loop via `translateX(0 → -50%)`; direction is a `.home-testi-track--ltr`/`--rtl` modifier class pointing at two separate `@keyframes` (the LTR one is just the RTL one's `from`/`to` reversed); hover-pause via `.home-testi-track-wrap:hover .home-testi-track { animation-play-state: paused; }`.
  - **"Read more" opens a lightbox instead of expanding inline.** Unlike `testimonials.html`'s own inline expand/collapse (§5.18), a card inside a moving flex row can't grow taller without breaking the row, so overflowing quotes — detected the same overflow-measurement way as §5.18 (`quote.scrollHeight > quote.clientHeight`, never a character-count guess) — get a "Read more" button that opens a shared lightbox. The lightbox reads its content **directly from the clicked card's own DOM** (avatar `src`/`alt`, name/role text, full quote text) rather than keeping a parallel JS data array — this also means it works identically whether the clicked card is the original or its aria-hidden duplicate, since both share the same DOM shape.
  - **Opening the lightbox pauses both tracks, not just whichever one was hovered.** A JS `pauseAllTracks()` toggles `.is-paused` on every `.home-testi-track-wrap` (independent of the CSS-only `:hover` pause) the moment the lightbox opens, since a reader's mouse is normally sitting over the "Read more" button, not necessarily still over the track, and may leave the section entirely while reading. Closing the lightbox (✕ button, backdrop click, or `Escape`) removes `.is-paused` from all wraps and resumes them.
- **New shared `.home-story-row` component** — a reusable 2-column `[image card | content]` layout (either side can hold the image) built for the two sections below and reused as-is; collapses to a single column at `≤900px`. `.home-story-image-card` reuses the same rounded/bordered/shadowed treatment as `.hero-image-card`/existing story visuals elsewhere on the site.
- **"Why Choose Us" section** — inserted after "What We Do," before Awards: image left, a 4-item differentiator list right (`.home-story-item`, icon + title + description) covering direct team access, published pricing, post-launch support, and the 2007 track record — all facts already established elsewhere on this page/site, not invented marketing claims.
- **"Our Process" section** — inserted after Awards, before Portfolio: mirrors "Why Choose Us" with the image on the right instead of left and a 4-step numbered list (Discovery Call → Design & Strategy → Development & Testing → Launch & Support) in place of icons — same `.home-story-item` shell, just a numeral in the icon slot instead of an SVG, showing the component is icon-agnostic rather than needing a rebuild.
- **Both new sections use generated-image placeholders per §6** (`home-why-choose-us.webp`, `home-our-process.webp`) since no existing real photo on the site fits either topic — the first not-yet-generated images added to `home-body.html`; every other image on this page is real existing content per the "Content is real" bullet above.
- **Final `home-body.html` section order:** Trust Ribbon → Testimonials (new) → What We Do → Why Choose Us (new) → Awards → Our Process (new) → Portfolio → Press & Publications → Final CTA.

---

### 5.15 External Links Open in a New Tab
Applies site-wide, on every page, to every `<a>` whose `href` is an absolute URL:

- **Same tab (no `target`):** any of our own pages/media (see §5.15.1 — as of 2026-09-16 these are root-relative paths, not an absolute hostname at all) — this includes Book a Free Consultation, all header/footer nav, the all-services directory, and every internal cross-link. It also includes same-page anchors (`#pricing`) — those were never in scope for this rule, they just never get a `target` at all.
- **New tab (`target="_blank" rel="noopener noreferrer"`):** every other hostname — `order.sitesbysara.com` (all Order Now buttons), social icons, real portfolio client sites, press/publication links, third-party embeds (Brevo, Google Calendar), and any other genuinely third-party domain.
- **Always pair `target="_blank"` with `rel="noopener noreferrer"`** — never one without the other. Without it, the opened tab can use `window.opener` to redirect the original tab (reverse tabnabbing).
- **Exception — case-study "Visit Website" buttons (2026-10-13, SEO review):** the button on every `portfolio-*.html` page that links to the client's live site uses `target="_blank" rel="noopener nofollow"` (no `noreferrer`, so the client's analytics can see us as a referrer; `nofollow` because most client sites link back to us from their footer). Portfolio/"Details" cards on the homepage, `web-development.html` and `our-portfolio.html` link to our own case-study pages, so they are plain internal links: same tab, no `target`, no `rel`, never nofollow.
- `order.sitesbysara.com` is a different hostname from our own site and always counts as "external" for this rule, even though it shares the same root domain — it's a distinct checkout/configurator tool, not a content page of the site.
- The distinction is the **hostname's role** (own site vs. a separate tool), not "is this technically the same company." A link can be 100% real Sites by Sara content and still open in a new tab (Order Now) if it's on a different subdomain that functions as a separate tool.

#### 5.15.1 Own-Site Links Are Root-Relative Paths, Not Absolute URLs (2026-09-16)
**Problem:** this project is built and previewed against a staging domain (`sbs.sbsdevserver.com`) but ships to the live domain (`sitesbysara.com`/`www.sitesbysara.com`) — two different hostnames for the same content. Every internal link/media reference that was hardcoded to one absolute domain broke (or silently pointed at the wrong environment) the moment the same HTML got pasted somewhere else, since a hardcoded `https://sbs.sbsdevserver.com/...` link doesn't magically become `https://sitesbysara.com/...` just because the page it's embedded in changed domains.

**Fix:** every `href`/`src`/CSS `url(...)` that points at one of *our own* hostnames — `sbs.sbsdevserver.com`, `sitesbysara.com`, or `www.sitesbysara.com` — has the protocol and hostname stripped, leaving only the root-relative path: `https://sbs.sbsdevserver.com/book-a-free-consultation/` → `/book-a-free-consultation/`, `https://sbs.sbsdevserver.com/wp-content/uploads/2026/09/shopify-store-hero.webp` → `/wp-content/uploads/2026/09/shopify-store-hero.webp`. A root-relative path always resolves against whatever domain the page is currently being served from — same HTML, correct link, on either domain, with zero per-environment find-and-replace needed before a deploy. The one bare-root case (`href="https://sitesbysara.com"` with no path at all, on the footer logo) becomes `href="/"`, not an empty string — an empty `href` re-links to the current page, not the site root.
- **Never shorten a hostname that only superficially contains our name.** `i0.wp.com/sitesbysara.com/wp-content/uploads/...` is Jetpack's/WordPress.com's own image CDN mirror — the real host is `i0.wp.com`; "sitesbysara.com" only appears later, inside the *path* it's proxying. Leave every `i0.wp.com` URL fully absolute. Same logic protects `order.sitesbysara.com` and `profile.sitesbysara.com` from being touched — different hostname, different (external-tool) rule per §5.15 above.
- **This doesn't change the new-tab/same-tab rule, it simplifies it** — a root-relative path was already implicitly "same tab" (there's no hostname in it to evaluate), so these links simply never carry a `target` attribute, same as before.
- When auditing for stray absolute self-links later, grep for `https?://(www\.)?sitesbysara\.com|https?://sbs\.sbsdevserver\.com` across `*.html` — zero matches should remain outside of genuinely third-party contexts.
- **The same bug also existed as raw local filenames, not just absolute URLs** (found 2026-09-16, 32 instances across 12 service pages): peer-page cross-links like "Prefer Shopify instead? See our Shopify E-Commerce Stores page" were written as `href="shopify-ecommerce-store.html"` — a relative link to a literal file that doesn't exist once the page is live in WordPress (there is no `/shopify-ecommerce-store.html` at the site root; the real page lives at `/shopify-ecommerce-store/`). Every such link — `.story-link` peer-service links (§7.6), inline `<strong>` FAQ mentions, and any other same-site cross-reference — must use the real slug from `all-services.html`'s own "See More" hrefs (same source of truth as §5.16/header nav), never the local `.html` filename it happens to be saved as in this repo. When auditing for this variant, grep for `href="[a-zA-Z0-9_-]+\.html"` across `*.html` — the only legitimate hit should be design.md's own illustrative markdown snippet, not a live page.

---

### 5.16 Year / Category Tab Showcase (Badge & Card Grid)
Introduced on `web-awards.html` (the Awards & Recognition page) to replicate the live site's year-by-year awards tabs in a cleaner, fully responsive form. Reusable any time content naturally segments into named groups too numerous to show all at once (e.g. a future testimonials-by-industry or portfolio-by-category page).

- **Tablist:** a single horizontal row of pill buttons (`role="tablist"`, each button `role="tab"` with `aria-selected`), `overflow-x: auto` with a hidden scrollbar so it degrades to horizontal scroll on narrow viewports instead of wrapping or squeezing — never switch to a vertical sidebar-of-tabs layout like the live site's original WPBakery widget, which doesn't collapse cleanly on mobile.
- **One active panel at a time:** each `.awards-tabpanel` (`role="tabpanel"`) is plain `display:none` until it carries `.is-active`; a small delegated click handler toggles `.is-active` on the clicked tab + its matching panel and clears it from all others. No routing/URL-hash state — this is presentational, not a page section someone links to directly.
- **Badge cards use `object-fit: contain`, not `cover`.** This is the opposite choice from the photo cards on `web-awards.html`'s sibling pages (`giving-back.html`'s campaign photos, the homepage portfolio screenshots) — those are photographs where cropping to fill the frame looks intentional; these are third-party award logos/seals where cropping would cut off part of the mark. The image sits in a fixed-height (`140px`) light-gray slot and is never allowed to exceed it, so mixed real-world logo aspect ratios (square badges, tall seals, wide wordmarks) all sit centered and fully visible.
- **Text-only fallback card:** a handful of real recognitions (personal honors for the founder, originally embedded as `schema.org` microdata on the live page rather than a visible badge image) have no logo image to show. Rather than inventing a placeholder image, `.award-card-badge.is-text-only` swaps in one shared inline SVG trophy icon (brand-blue, matches the "no emoji, always SVG" rule in §2.2) and the card body carries a description + an `.award-card-meta` line (issuer · date) instead of the usual "View Award →" link.
- **Every card's outbound link is genuinely third-party** (we-awards.com, Clutch, ThreeBestRated, Expertise.com, etc.) — all get `target="_blank" rel="noopener noreferrer"` per §5.15. Items where the live page's own "Read More" link was empty/dead don't get a link at all — never point an award card at a guessed or generic URL just to have something clickable.
- **Grid**: `repeat(4, 1fr)` desktop → `repeat(3,1fr)` at `≤1020px` → `repeat(2,1fr)` at `≤820px` → `1fr` at `≤600px`, same wrapping convention as `pricing-grid-4` — a non-multiple-of-4 year (e.g. 5, 6, 7, 11, 14 items) simply wraps its last row short, left-aligned, no centering trick needed since (unlike §5.11's services directory) there's no fixed 3-column grid to center a remainder under.

---

### 5.17 Full-Width Native Video Embed
Introduced on `testimonials.html` to replace the live site's click-to-open lightbox thumbnail with a real, always-visible embed — used any time a page needs to show a real existing YouTube video prominently rather than behind a click.

- **Responsive 16:9 wrapper, no JS required for the aspect ratio:** `.testimonials-video-wrap` uses the `padding-top: 56.25%` intrinsic-ratio trick (`56.25% = 9/16`) with the `<iframe>` positioned `absolute; inset:0; width:100%; height:100%`. This scales correctly at any container width without a resize listener — prefer it over `aspect-ratio` only when the container's own width is already fluid (it is here, full `.container` width), both work but this project already leans on this pattern's simplicity.
- Wrapped in the same rounded/bordered/shadowed card treatment as `.hero-image-card` (`border-radius:var(--radius-lg)`, `border`, `box-shadow:var(--shadow-floating)`) so a real YouTube frame doesn't look like a bare, un-styled rectangle dropped onto the page.
- `title` on the `<iframe>` must be the video's real on-YouTube title (fetched from the actual video page, e.g. "Sites by Sara Web Design Client Testimonial") — never a generic "video" or "embedded content" label, same specificity rule as image `alt` text (§7.4).
- `loading="lazy"` on the iframe is safe here since the video sits below the page banner, not literally the first paint element.

### 5.18 Variable-Length Quote/Review Card Grid (Auto-Detected "Read More")
Introduced on `testimonials.html` for the 31 real client testimonials (45–825 characters each). Reusable for any future grid of real, unrewritable third-party text (reviews, quotes, case-study pull-quotes) where lengths vary too much to just rewrite for symmetry (§5.6's "bake the content length equal" fix only works when the copy is ours to rewrite — a client's own testimonial text is not).
- **CSS line-clamp caps every card's resting height** (`.testimonial-quote { -webkit-line-clamp: 6; overflow: hidden; }`) so a grid row never stretches to fit one 825-character outlier while its neighbors sit on mostly-empty cards — grid's default `align-items: stretch` already equalizes height *within* a row, but only clamping keeps that shared height visually tight instead of ballooning to the longest quote in the row.
- **The "Read more" button is only inserted where truncation actually happened**, detected on load via `quote.scrollHeight > quote.clientHeight` — not a hand-picked character-count threshold. This is a general technique: character counts are a poor proxy for whether N lines actually overflow (line length varies with card width, word-wrap points, and viewport), so measure the real rendered box instead of guessing. A short quote ("Talented, artistic, timely and experienced.") correctly gets no button at all.
- **Clicking "Read more" opens a lightbox (`.testimonials-lightbox`), not an inline expand (2026-09-18, superseding the original inline `.is-expanded` toggle).** Originally the button toggled `.testimonial-quote.is-expanded` open in place and flipped its own label between "Read more"/"Read less" — that worked fine in this page's static grid (expanding a card just pushes the row taller), but once the homepage's testimonials marquee (§5.14) needed a lightbox instead — a card mid-animation can't grow height without breaking the scrolling row — the lightbox became the better pattern generally, so this page was switched to match for a consistent read-more experience site-wide. Same technique as §5.14: the lightbox reads avatar/name/role/quote straight from the clicked `.testimonial-card`'s own DOM rather than a parallel data array, so it stays correct even if card content changes; closes via ✕ button, backdrop click, or `Escape`. The button's label no longer needs to flip (always reads "Read more" — the action is "open," not "toggle"), and `.testimonial-quote` has no `.is-expanded` state to manage anymore.
- Every card still gets a real per-person avatar photo (`object-fit:cover`, 48px circle) pulled from the live site's own uploads — this content had 1:1 real photos for all 31 entries, so unlike §5.16's text-only award fallback, no icon-fallback case was needed here.

---

### 5.19 Page Title Banner — Real Photo Variant
Introduced on `newsletters.html`. The default banner (§5.1) is a pure gradient; this variant is for when the live page's own title section has a real background photo worth carrying over.

- **Layer the existing `--brand-gradient` as a semi-transparent tint over the real photo**, both in one `background-image` (gradient first, photo second — CSS paints the first `background-image` layer on top): `linear-gradient(135deg, rgba(2,80,197,0.86) 0%, rgba(212,63,141,0.86) 100%), url('<real-photo-url>')`, plus `background-size:cover; background-position:center`. ~0.86 alpha keeps the photo just barely visible as texture while the gradient still fully carries the brand color and keeps white H1 text readable — do not drop below ~0.8 alpha or busier photos will hurt text contrast.
- Pull the photo from the live site's own existing media URL (same "real content, not generated" rule as everywhere else) — never generate a new banner photo for this variant; if a page's title section is plain-gradient-only on the live site, keep it plain-gradient (§5.1's default), don't invent a photo to justify using this variant.
- The floating mesh blobs (`.page-title-banner-mesh`) still work fine layered on top and were kept unchanged — they read as atmospheric glow either way, over a flat gradient or a tinted photo.

### 5.20 Restyling a Third-Party Embeddable Form In Place
> **Update 2026-11-10:** `newsletter.html` no longer has the Brevo form described below. Its signup is now a GHL form in an iframe, so §5.21 (opaque iframe, only the card around it is ours) applies to it; see the "Newsletter signup (GHL)" bullet at the end of §5.21. This section stays as the technique for any provider whose embed puts real HTML into our document. The newsletter archive's previews are still Brevo-hosted share links.

Introduced on `newsletters.html` for a real Brevo/Sendinblue subscription form the client supplied as raw embed code. The general technique, for any future third-party embed (Brevo, GHL, Mailchimp, etc.) that needs to visually match the site but must keep functioning:

- **Never rename or remove the provider's functional attributes**: element `id`s the provider's own JS targets (`#sib-form`, `#sib-container`, `#error-message`, `#success-message`), `name`/`type`/`required`/`data-*` attributes on real form fields, the `action` URL, and the reCAPTCHA `data-sitekey`. These are load-bearing — the form silently stops submitting or validating if any are altered, and there's no visual symptom to catch it in a static preview.
- **Keep the provider's own stylesheet linked** (`sibforms.com/forms/end-form/build/sib-styles.css` here) and its `<script>` blocks (the config globals + `main.js` + the reCAPTCHA script) verbatim, at the bottom of the page — this project's own JS never re-implements what a provider's `main.js` already handles (loading-spinner swap, inline error/success panel toggling).
- **Restyle by editing the provided inline `style="..."` attributes in place, swapping literal hex/px values for this project's own `var(--token)` references** (e.g. the field wrapper's `border-radius:3px; border-color:#C0CCD9` became `border-radius:var(--radius-md); border-color:var(--border)`) — inline styles resolve CSS custom properties from the page's own `:root` normally, so this works without fighting the provider's stylesheet on specificity. Only reach for a supplementary ID-scoped override block with `!important` (e.g. `#sib-form .input { ... !important }`) for the handful of things the provider only styles via an external class with no matching inline attribute to edit directly (input border/radius/font here).
- **Status colors were mapped onto this project's own semantic tokens** — the error panel's given red stayed red but now uses `var(--brand-coral)`/`var(--brand-coral-tint)`, and the success panel's given green now uses `var(--green)`/`var(--green-tint)` (added to this page's `:root` specifically for this — most other pages don't need a success/green token). Never repurpose the brand's decorative blue/coral gradient for a status color; error/success need their own semantic meaning independent of brand color choices.
- **Drop any font-face the provider bundles that this project doesn't use** — the supplied code included three `@font-face` declarations for Roboto; since every visible font-family reference was switched to `var(--font)` (Manrope) during the restyle, those Roboto files would just be dead weight, so they were removed rather than kept "just in case." This follows the sitewide two-font-family cap already in place — never let a pasted embed silently add a third.
- **The newsletter archive below the form reuses §5.16's year-tab pattern outright** (`.newsletter-tablist`/`.newsletter-tab`/`.newsletter-tabpanel`, same JS shape) rather than inventing a new tab component — only 2 years exist today (2026, 2025) versus the Awards page's 7, but the same reusable pattern applies whenever content is naturally year/category-grouped.
- **Emoji were stripped from the real newsletter subject lines** (e.g. "In-House Financing Is Here! 💳" → "In-House Financing Is Here!") to keep the sitewide no-emoji typography rule (§2.2) intact — this is the one case in the project where reproduced real content was edited rather than kept verbatim, and it's limited to removing decorative emoji, never the actual wording/meaning of a subject line.

### 5.21 Opaque Third-Party Iframe (Can't Be Restyled) vs. §5.20's Reachable Form
Introduced on `book-a-free-consultation.html` for the real Google Calendar Appointment Scheduling embed. This is a **different case from §5.20's Brevo form**, worth telling apart before reaching for the same technique:
- Brevo's embed is real HTML/CSS that lands directly in *our* document — its inline `style="..."` attributes and classes live in our DOM, so our page's CSS (and `:root` custom properties) can reach in and restyle it.
- A Google Calendar scheduling embed is a cross-origin `<iframe>` — everything inside it renders in Google's own document, completely inaccessible to our CSS/JS (no styling, no DOM access, by browser design, not a bug to work around). **Don't attempt inline-style edits or an override stylesheet against a cross-origin iframe's internals — there's nothing on our side to target.**
- The only thing we control is the **frame around it**: `.booking-card` (white surface, `var(--radius-lg)`, `var(--shadow-floating)`, matching the same card language as every other embed on the site) plus a header row (icon + title) above the `<iframe>`, so an otherwise plain gray Google widget still reads as "designed," not bolted on.
- Kept the given `src`, `width`, `frameborder` attributes from the provided embed code untouched — only added a descriptive `title` attribute (accessibility, same specificity rule as image `alt` text) and let `height` grow to `900px` under `≤600px` via a media query, since the widget's own day/time-slot grid needs more vertical room once it stacks to a single visible day on a narrow screen.
- Real compliance/legal text that comes bundled with a scheduling or form embed (here, the SMS opt-in disclosure) is kept close to verbatim, not trimmed for "cleaner copy" — unlike marketing copy, disclosure text has a specific legal meaning that paraphrasing can quietly break.
- **Newsletter signup (GHL), `newsletter.html`, 2026-11-10:** the signup form is the GHL form "Newsletter Signup Form" (`profile.sitesbysara.com/widget/form/dlEqL3ZWRcLVwrBBCtfS`, inline layout), embedded exactly as GHL's Integrate tab gave it inside `.newsletter-form-card` (white surface, `var(--border)`, `var(--radius-md)`, `var(--shadow-card-hover)`, `min-height: 530px` on the iframe, the form's measured height with its Cloudflare CAPTCHA widget, because GHL's `form_embed.js` sizes the iframe at load (460px) before the CAPTCHA appears and never resizes it again, which left an inner scrollbar hiding the Submit button; a CAPTCHA error line adds about 36px more, so re-measure after changing the form). Keep that script and keep the iframe's `height:100%` style. The form has its own card inside the iframe (`#_builder-form`: white, 8px radius, shadow), so the Custom CSS pasted into the GHL form (Styles > Advanced > Custom CSS; it lives only in GHL, so the tested copy is kept below) flattens it (transparent, no shadow, no border, no padding) to avoid a card inside a card, and sets Manrope, pill inputs and the brand gradient button. Without that CSS the form still works, it just shows GHL's default look inside our card. The embed's `<script>` carries `data-no-optimize="1" data-no-defer="1"` so LiteSpeed's Delay JS cannot hold the resizing script back (§5.45 lesson). Fields, colors, font, button and the success message live in GHL (Sites > Forms; styling under Styles > Advanced > Custom CSS), not in this file. A submission creates a GHL contact and the workflow "Newsletter Signup - Add Newsletter Tag" (trigger: Form Submitted, filtered to this form) adds the `newsletter` tag that starts the newsletter automation. If the form is rebuilt or its layout options change, copy a fresh embed code from GHL and replace the `<iframe>`. The consent footnote stays in the text column next to the card.

```css
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');
body, .form-control, .field-label, .button-element, .form-builder--item { font-family: 'Manrope', sans-serif !important; }
#_builder-form { background: transparent !important; box-shadow: none !important; border: 0 !important; padding: 0 !important; }
.field-label { font-weight: 600 !important; color: #1E2140 !important; }
.form-control { border: 1px solid #DCE2EE !important; border-radius: 999px !important; padding: 10px 18px !important; font-size: 0.95rem !important; color: #1E2140 !important; box-shadow: none !important; }
input[type="email"].form-control { padding-left: 38px !important; }
.form-control:focus { border-color: #3A539B !important; box-shadow: 0 0 0 3px #EEF2FA !important; outline: none !important; }
.button-element { background: linear-gradient(135deg, #0250c5 0%, #d43f8d 100%) !important; border: 0 !important; border-radius: 999px !important; color: #fff !important; font-weight: 700 !important; font-size: 0.95rem !important; letter-spacing: 0.02em; padding: 12px 20px !important; height: auto !important; box-shadow: 0 4px 16px rgba(2, 80, 197, 0.28) !important; }
.button-element:hover { background: linear-gradient(135deg, #0243a4 0%, #c0337d 100%) !important; }
```

### 5.22 Single Real-Tier Pricing Block (vs. §5.6's Multi-Card Grid)
Introduced on `simple-site-hosting-bundle.html`, whose only ground-truth data point is one price (`Simple Site | Domain Renewal & Hosting`, $25/mo). §5.6's `pricing-grid-4` assumes 2+ real tiers to compare side by side — forcing a single tier into that grid leaves it looking like an unfinished page with empty neighboring slots.
- **`.pricing-single-grid`** (`1.1fr 0.9fr` two-column, collapsing to one column at `≤820px`): left column is plain descriptive copy (a `plan-features-label` + `plan-features-list`, no card chrome) explaining what the one real tier includes; right column is the single real `pricing-card-col.is-featured`, centered and full-width within its column rather than capped to a narrow max-width — this reads as "one clear offer explained, then priced," not a grid with only one card in it.
- Still follows §5.6's core rule: the one real tier gets its own exact price and its own real Order Now link — this pattern only changes the *layout* for a tier count of 1, not the "never a range, never starting-at" pricing-card rule itself.
- Use this pattern only when a service genuinely has one real price point in `Services-info.html`/the order-link artifact — if a second real tier ever appears for the same service, move it back into a standard `pricing-grid-4` (or `pricing-grid-2`, per §5.6's cybersecurity-packages.html precedent) instead of stretching this single-column layout to fit two cards.

### 5.23 Content-Duplication Risk When Extracting a Dedicated Page From an Existing Cross-Sell Blurb
Discovered 2026-09-18 while building three new bundle pages (`wordpress-maintenance-bundle.html`, `simple-site-hosting-bundle.html`, `website-care.html`) from services that were already being sold as small embedded pricing blocks inside other, already-built pages:
- `static-html-sites.html`'s own "Hosting & Ongoing Care" pricing block already sells the exact same WHAM Squeeze Page tier (`id=132-1`) and Domain Renewal & Hosting tier (`id=27`) that `wordpress-maintenance-bundle.html` and `simple-site-hosting-bundle.html` now have full dedicated pages for.
- `hourly-dev-blocks.html`'s pricing section already sells all 4 of the exact same hourly services (`id=109/128/129/29`) that `website-care.html` now has a full dedicated page for.
- **This is a real duplicate-content risk** (two live pages both claiming to be the authoritative page for the same `order.sitesbysara.com` line items), not a hypothetical — it happened here because a service was first added as a small cross-sell blurb inside a *different* page's pricing section, then later "graduated" into its own full landing page, and nothing automatically trims or cross-links the original blurb once that happens.
- **When extracting a dedicated page for a service that already appears as an embedded pricing blurb elsewhere, flag the source page(s) to the user before/alongside the new build** — don't silently leave both live, and don't silently trim the older page's blurb either. Which one becomes the summary-with-a-cross-link and which one stays the full page is a product decision, not a default to assume.
- **Recurred 2026-09-18** while building `seo-plans-site-audit.html` and `google-analytics-search-console-setup.html`: `site-audit-priority-fixes.html`'s own pricing section already sells the exact same SEO Site Audit & Priority Fixes (`id=49`), GA/GTM Setup (`id=51`), and GSC Setup (`id=50`) that these two new pages now also feature as their own primary/addon offers. Same open question as above, not yet resolved — flagged to the user rather than silently trimmed.

---

### 5.24 Gradient-Button Corner Bleed — `background-clip: padding-box` Required on Every `-primary` Button Rule
Discovered 2026-09-21 on the homepage hero's "Book a Free Consultation" button, but the root cause is a sitewide pattern: **every** `.btn-primary` / `.home-btn-primary` / `.custom-btn-primary` / `.btn-plan-primary` class across every page had a faint rasterization seam ("color bleed") right at the rounded corners.
- **Root cause:** the shared base class (`.btn` / `.home-btn` / `.custom-btn` / `.btn-plan`) sets `border: 1.5px solid transparent;` alongside `border-radius: var(--radius-pill);`. By default `background-clip` is `border-box`, so the gradient paints all the way under that (invisible) border — and at a rounded corner, the browser rasterizes the border-box's own radius arc and the background's radius arc as two separate operations that don't perfectly coincide at the sub-pixel level, leaving a hairline fringe of gradient color peeking past the curve.
- **The fix is `background-clip: padding-box;`**, added to the `-primary` variant's rule (not the shared base class) — since the border is invisible anyway, clipping the background to the padding box (just inside the border) looks identical but removes the double-radius rasterization seam.
- **It must be set on BOTH the resting-state rule and the `:hover/:focus/:focus-visible/:active` rule, not just one.** `background: var(--brand-gradient)` and `background: var(--brand-gradient-hover)` are both shorthand `background` declarations — writing the shorthand resets every background sub-property to its initial value, including `background-clip`, even when `background-clip` isn't mentioned in that declaration. Setting it once on the base class doesn't survive into the hover rule; each rule that writes a fresh `background:` shorthand needs its own `background-clip: padding-box;` line right after it, or the bleed comes back the moment the button is hovered/focused.
- **This does not apply to every `background: var(--brand-gradient)` usage on a page** — only to elements that also have a `border: <width> solid transparent` (or any invisible border) at the same rounded corners. Decorative gradient fills with no border (`.page-title-banner`, `.featured-badge`, `.service-icon-wrap`, slider dots, step-number badges, etc.) don't have the border-box/padding-box mismatch and don't need this fix — don't add it reflexively to every gradient background in the codebase.
- **One file (`cybersecurity-packages.html`) has a page-specific `!important` override block** (`button.btn, button.btn-primary, .btn-primary, .btn.btn-primary { ... border: none !important; ... }`) that sets `border: none` instead of `border: transparent` — with a zero-width border there's no border-box/padding-box gap to begin with, so that specific override rule is correctly exempt and doesn't need `background-clip` added, even though its own base `.btn` class still has the usual `border: 1.5px solid transparent`.
- Applied across all 27 affected pasteable-component files in one pass on 2026-09-21; verify any *new* `-primary` button rule follows the same two-rule (resting + hover) pattern going forward.

---

### 5.25 Living Hero — Brand Gradient + Reactive Dot-Grid + Cursor-Parallax Shapes + Masonry Showcase (`home-body.html`, formerly `home-hero.html`)
Added 2026-09-21 at the client's request for "a continuously running animation that reacts with cursor movement." Went through several rejected/corrected passes before landing here — all worth recording so a future revisit doesn't repeat them:
1. **Canvas particle-network** (dots/lines, matching the client's own reference screenshot) — the reference was for the *interaction style* only ("continuous + cursor-reactive"), not a literal spec.
2. **Same loud `--brand-gradient` background, just with motion layered on top** — rejected at the time as reading dated regardless of what animates over it ("old school vibe").
3. **Invented dark-navy/indigo/violet gradient + a violet mesh blob + a cursor-follow spotlight glow** — rejected for introducing colors outside the token set ("why you changed the color theme? it should stay on their color theme").
4. **Flat `var(--navy)` as the base surface** — an existing token, but `--navy` is documented in §1.1 as a *text* color, not the brand's primary identity color; still read as "this dark blue," not their brand color.
5. **Flat `var(--brand-blue)` as the base surface** — correct token family, but ultimately overridden by direct instruction to restore the original `--brand-gradient` treatment instead ("i told you to add their brand gradient in the background as before was"). **Net lesson across passes 2→5: the client's actual objection was never the gradient itself — it was a flat, static, undecorated gradient with nothing moving. Once the dot-grid/mesh/shape animation layers existed on top, the original brand gradient was the right call after all.**

**Current background** (`.home-hero-root`): `background: var(--brand-gradient)` (`linear-gradient(135deg, #0250c5 0%, #d43f8d 100%)`) — the same token used for title banners sitewide, restored as the hero base per explicit instruction, now with the animation layers below layered on top of it rather than under a flat color. `min-height: 100vh` (with `100dvh` fallback for mobile browser chrome) + `display:flex; align-items:center;` makes the section genuinely full viewport height with vertically-centered content, instead of height driven by content length.
- **Reactive canvas dot-grid** (`<canvas class="home-hero-dots" id="homeHeroDots">`) replaces both the old static CSS dot-texture and the removed spotlight as the single interactive background layer. JS lays out a fixed 30px-spaced grid of dot positions once per resize, then on every `requestAnimationFrame` tick redraws all dots with alpha/radius boosted for any dot within a 160px falloff radius of the live cursor position — so the reactivity lives in the grid itself, not in a separate glow layer. Paused via `IntersectionObserver` when the hero scrolls out of view (no wasted RAF ticks off-screen); draws exactly one static frame (no loop, no mousemove listener attached) when `prefers-reduced-motion: reduce`.
- **Two soft mesh-gradient color blobs** layered on top of the brand gradient for extra depth/motion: `.home-hero-mesh::before` = `var(--navy)` (a dark accent patch, kept from the brand-blue pass since it still reads clearly against the gradient), 420px, `home-hero-drift-a` 22s ; `::after` = `var(--brand-coral)`, 380px, `home-hero-drift-b` 26s — `filter: blur(80px); opacity:0.35;`, independent durations so they never sync. (The earlier violet blob was deleted outright, not just hidden.)
- **Four thin-outline geometric shapes** (`.home-hero-shapes`: circle, triangle, plus, hexagon SVGs, stroke-only) are now the cursor-*parallax* layer instead of passive texture: each is wrapped in a `.home-hero-shape-wrap` div that holds the shape's fixed position (top/right/etc., unchanged from pass 3) and receives a JS-driven `transform: translate3d(dx, dy, 0)` pulled toward the cursor (max 22px, `distance * 0.06`, eased back via `transition: transform 0.6s cubic-bezier(0.22,1,0.36,1)` on `mouseleave`). The shape's own slow independent CSS rotation/pulse `animation` stays on the **inner** `<svg>`, never the wrap — see the transform-conflict note below for why the split is required.
- **`.home-hero-spotlight` removed entirely** — markup, CSS, and its JS `mousemove` handler all deleted, not just hidden. Its job (visible cursor reactivity) is now carried by the dot-grid + shape-parallax instead, per the client's explicit direction.
- **Property-conflict trap, same class of bug as the stat-card one below, solved by splitting elements this time**: a continuous CSS `animation` and a JS-driven `transform` can't safely coexist on the *same* element (the animation silently overwrites the JS value every frame). Rather than moving one of the two effects to a different CSS property (as done for stat-card hover), each shape was split across two nested elements — outer wrap owns the JS parallax `transform`, inner svg owns the CSS `animation` — so neither ever touches the other's `transform`.

**Showcase image grid — true masonry, not CSS Grid:**
- `.home-hero-grid { grid-template-columns: 1fr 1fr; }` — an even 50%/50% split between the copy column and the image column (verified via computed pixel widths: `544px`/`544px` at a 1366px-wide test viewport). Started as a 2fr/3fr (40%/60%) split per an earlier "images take 60% width" instruction; changed to 50/50 by explicit correction ("this content section became too much thin in width... make both side 50:50"). The narrower 40% copy column had been forcing the long subhead to wrap ~7 lines and the H1 to 2–3 lines, which was itself the main driver of a separate hero-height overflow (see below) — widening the copy column to 50% fixed both the visual "too thin" complaint and most of that overflow in one change.
- **`min-width: auto` grid-item blowout — the 50/50 split still wasn't landing equal once real images were in play.** The screenshot the client sent back showed the copy column rendering at roughly 300px against a ~760px image column — nowhere near 50/50 — even though `grid-template-columns: 1fr 1fr` was correctly in place. Root cause: `.home-hero-left` and `.home-hero-visual` are grid items with no explicit `min-width`, so each defaults to `min-width: auto`, which resolves to that item's content **min-content size** — and for `.home-hero-visual`, that min-content size is computed through its nested flex layers all the way down to the `<img>` tags' real intrinsic dimensions (these are large `-scaled` WordPress uploads, easily 1500px+ on a side; a synthetic 1600×2400/1600×3200 test reproduced the same shape of problem). When that min-content floor exceeds the track's naive 1fr share, the grid track sizing algorithm grows the track to fit it — cleanly, with no visible overflow — stealing width from the sibling track, which is exactly the clean-but-unbalanced layout in the screenshot (not a rendering glitch, a real track-sizing outcome). **Fix:** `min-width: 0` on both `.home-hero-left` and `.home-hero-visual` overrides the `auto` default, so the grid track sizing algorithm uses `0` instead of the deep descendant min-content size as each item's floor — the columns then split strictly 50/50 as specified, and the now-fixed-544px `.home-hero-visual` box simply lets its still-oversized descendants resolve down to `width:100%`/`object-fit:cover` as normal, no overflow. **General lesson: any grid item containing images, flex layouts, or other content with a large intrinsic/min-content size needs an explicit `min-width: 0` (or `overflow: hidden`) to make `fr`-based column splits actually hold — the "auto" default is the trap, and it's a per-level default, so it must be set on the grid item itself, not just somewhere deeper in the nesting.**
- `.home-hero-image-grid { display:flex; gap:14px; }` contains two independent `.home-hero-image-col { display:flex; flex-direction:column; gap:14px; flex:1; }` columns — column 1 holds tiles 1 & 3, column 2 holds tiles 2 & 4. Two flex columns stacking independently (rather than one CSS Grid with row/column placement, which can't gap-fill and would leave forced empty space when adjacent row heights differ) is what produces genuine masonry stagger at the seam between tiles while both columns still end flush at the bottom — confirmed by comparing each column's internal seam height against the other and the two columns' total rendered heights.
- **Tiles are portrait, not square** on tablet/mobile (`≤900px`), matching "as it's showing a website screenshot, that would be more practical": tile 1 and 4 keep `aspect-ratio: 2/3`, tiles 2 and 3 keep `aspect-ratio: 2/4`. `<img>` `width`/`height` attributes match proportionally so there's no layout-shift on image load.
- **Desktop (`≥901px`) height cap — width-driven `aspect-ratio` first shipped a real 100vh-overflow bug:** with the image column at (then-)60% width, two stacked `aspect-ratio: 2/3` + `2/4` tiles computed their height purely from that width, running the masonry column to 900px+ tall on ordinary desktop widths and pushing `.home-hero-root` well past `100vh` — exactly the "image section too long, hero taller than 100vh" bug the client caught. Fixed by decoupling height from width at this breakpoint: `.home-hero-image-grid` gets an explicit `height: min(70vh, 560px)`, `.home-hero-image-col` gets `height: 100%`, and each tile drops `aspect-ratio` in favor of `flex: 3 1 0%` (tiles 1 & 4) / `flex: 4 1 0%` (tiles 2 & 3) — the same 3:4 proportion as before, but now dividing a fixed, viewport-bounded height instead of being derived from width. `object-fit: cover` (already in place) absorbs the resulting crop. This also fixed a related complaint ("1st/4th too short/flat") for free — the old width-driven aspect-ratio was independently producing a very flat box at that column width regardless of the 100vh bug.
- **Verified fit after both the 50/50 split and the height cap landed together:** `.home-hero-root`'s rendered height matches `window.innerHeight` exactly at 1280×720, 1366×768, 1440×900, and 1920×1080 (all checked via `getBoundingClientRect()`) — including the 1280×720 case, which previously overflowed by ~18–20px purely from the copy column's text wrap before the 50/50 change (copy column height dropped from ~594px to ~465px once it gained the extra width). Tile ratios at these sizes land ~0.9–1.0:1 for tiles 1/4 and ~1.1–1.3:1 for tiles 2/3 — both noticeably closer to square than the pre-fix ~0.6:1.
- **Mobile (`≤600px`) gotcha — `display:contents` does not interleave DOM order:** the mobile rule flattens both `.home-hero-image-col` wrappers with `display:contents` so the 4 tiles stack in one column, but `display:contents` only removes the wrapper visually — it does **not** merge/interleave the children's document order. Because column 1 contains tiles 1 & 3 and column 2 contains tiles 2 & 4 in source order, flattening naively produces stacking order `1, 3, 2, 4`, not the intended `1, 2, 3, 4`. Fixed with explicit `order: 1;` / `order: 2;` / `order: 3;` / `order: 4;` on the four `.home-hero-image-tile--N` classes inside the same media query — `order` still applies correctly to the actual flex items even once their wrapper has been flattened away. **General lesson for future masonry-via-flex-columns layouts that later collapse to a single mobile column: always re-check visual order explicitly (e.g. via `getBoundingClientRect().top`), never assume `display:contents` preserves reading order.**
- Each tile keeps its own portrait `aspect-ratio` on mobile too (the old forced `aspect-ratio:4/3` override at this breakpoint was removed).

**Carried over unchanged from pass 3** (never the problem, kept as-is): ambient mesh drift being pure CSS/zero-JS-cost; magnetic tilt on the 4 showcase tiles (`perspective(900px) rotateX() rotateY() translateY(-6px) scale(1.03)`, JS per-tile `mousemove`, reset on `mouseleave`); independently-floating stat cards (`home-hero-float-a`/`-b`, out-of-phase via negative `animation-delay`) with their hover feedback on `box-shadow` rather than `transform` (avoids the same animation/hover conflict class as above); full `prefers-reduced-motion: reduce` support (disables all mesh/shape/stat-card animation, skips attaching the dots-canvas and shape-parallax `mousemove` listeners entirely rather than just hiding the visual result, resets image-tile transition to box-shadow-only); mobile stat cards using `animation:none !important` alongside `transform:none !important` once collapsed to static stacked blocks.
- **Verification note:** none of this is visible in a single static screenshot (motion, by definition) and this session's screenshot tool has documented staleness issues besides — verified deterministically instead: `getComputedStyle(...).transform`/`.gridTemplateColumns`/`.aspectRatio` diffed against exact expected values; `canvas.toDataURL()` diffed before/after a wait and after a synthetic `mousemove` to confirm the dot-grid actually redraws; scripted `mousemove`/`mouseleave` `MouseEvent`s dispatched at real coordinates (via `getBoundingClientRect()`) confirm shape-wrap parallax `transform` and tile tilt, and their clean reset back to `''` on `mouseleave`; mobile tile stacking order re-verified via each tile's `getBoundingClientRect().top` after the `order` fix; a hex-color-inventory check confirmed zero non-token colors remain in the file.

---

### 5.26 Body Scroll-Motion System (`home-body.html`)
Added 2026-09-21 at the client's request — the hero already had continuous motion (§5.25) and the testimonials/awards marquees (§5.14, §5.17-ish) already scrolled continuously, but every other body section (services, why-choose-us, our-process, portfolio, press, final CTA) was completely static. Rather than forcing the marquee treatment onto sections that don't suit it (a services grid or a numbered process list scrolling sideways would read as gimmicky, not polished), each section got a **scroll-triggered entrance** instead, plus two section-specific motion touches.

- **`.home-reveal` — the shared entrance primitive.** `opacity:0; transform:translateY(28px)` at rest, `.is-visible` (added by JS) animates both to their resting values over `0.7s cubic-bezier(0.22,1,0.36,1)`. Six `.home-reveal-delay-1` through `-6` modifier classes (0.08s increments) stagger multi-item grids so cards/items animate in sequence rather than all at once. One shared `IntersectionObserver` (`threshold:0.15`, `rootMargin:'0px 0px -60px 0px'`) drives every instance — it adds `.is-visible` and immediately `unobserve()`s that element, so this is a **one-time** reveal (scrolling back up and down again does not re-hide/re-show it), which reads as intentional rather than distracting on repeat scroll. Applied to: all 5 section headers (services/awards/portfolio/press/testimonials), all 6 service cards (staggered), the why-choose-us image card + its 4 story items (staggered), the our-process image card + its 4 story items (staggered), all 3 portfolio cards (staggered), both press cards (staggered), and the final-CTA inner content block.
- **Trust ribbon count-up.** Each `.home-trust-stat-number` gets `data-count-to` (`2007`/`200`/`54`) and an optional `data-count-suffix` (`+` on the `200`). A separate, dedicated `IntersectionObserver` (`threshold:0.4`, observing `.home-trust-grid` itself) triggers a `requestAnimationFrame` count from `0` to the target over `1400ms` with a cubic ease-out, on top of the grid's own `.home-reveal` fade-up — two independent effects (CSS opacity/transform vs. JS `textContent`), no property conflict, same "split concerns across mechanisms" pattern used throughout this project.
- **Our Process gets an animated connecting line, Why Choose Us doesn't** — a deliberate distinction, not an oversight. Our Process's 4 items are literally numbered steps (`1`–`4`); its `.home-story-list` gets an extra `.home-story-list--numbered` modifier whose `::before` is a `2px`-wide vertical bar (`height:0` at rest) positioned behind the step circles (`left:19px`, matching the circle's center), growing to `calc(100% - 40px)` over `1.1s` once `.is-visible` is added by the same shared observer (the list itself, not the individual items, is what's observed for this one). Why Choose Us's 4 items use SVG icons, not sequence numbers — a connecting line there would visually claim an ordering ("step 1 → step 2") that doesn't exist, so it intentionally only gets the plain per-item `.home-reveal` stagger.
- **Service card icon hover** — `.home-service-icon` gets `transform: scale(1.08) rotate(-4deg)` plus an inverted `background`/`color` swap (tint → solid `--brand-blue`, `--brand-blue` text → white) on `.home-service-card:hover`, a small stateful motion detail layered on top of the card's pre-existing lift-and-shadow hover.
- **Final CTA background drift** — the section's existing decorative `::before` (two static radial gradients) now runs `home-cta-drift` (`16s ease-in-out infinite alternate`, `translate + scale`), the same "ambient, always-on, low-cost" motion language as the hero's mesh blobs, so the CTA doesn't read as the one static block on an otherwise-alive page.
- **`prefers-reduced-motion: reduce` respected throughout:** the reveal JS checks the media query up front and, if it matches (or `IntersectionObserver` isn't available), immediately adds `.is-visible` to every reveal element with no animation rather than leaving content invisible; count-up skips the `requestAnimationFrame` loop and jumps straight to the final number; the connecting-line and CTA-drift `@keyframes`/transitions are disabled via matching CSS media blocks as a backstop.
- **Verification:** confirmed `.home-reveal` elements sit at `opacity:0` before their section scrolls into view and `opacity:1`/`is-visible` after, via `getComputedStyle` before/after a scripted `scrollIntoView`; count-up confirmed to land exactly on `2007`/`200+`/`54` after the animation window; connecting-line confirmed via computed `::before` height reaching `calc(100% - 40px)`; CTA drift confirmed via computed `animationName`. No console errors after the merge (below) or these additions.

---

### 5.27 Sitewide Content-Accuracy Audit (2026-09-21)
The client flagged that content pulled from the live site during earlier research (per §0's research workflow) can itself be stale or wrong — the live site is not infallible ground truth, just a starting point to verify against real facts, not copy blindly. Three categories were audited across every page (3 parallel research passes, one per page group, read-only):

1. **"Years of experience" math.** Sites by Sara was founded in **2007**; the correct figure is **current year − 2007** (19 as of 2026), not a fixed number that ages every time this project is revisited — recompute it against today's date rather than reusing whatever number was last written. Found and fixed two files still saying "10 years"/"10+" (copied from the live site, which is itself out of date): `about.html` (stat pullout + founder paragraph) and `custom-development.html` (hero prose, hero badge, trust-ribbon stat — 3 separate instances in one file). `support.html`'s "19+ Years Experience" was already correct and used as the reference value. Audited every other page for the same pattern — no other instances found.
2. **Eyebrow/title vs. actual content mismatches.** An eyebrow+title makes an implicit promise about what the section body delivers; the audit checks whether the copy underneath actually delivers it. Two confirmed:
   - `about.html`'s "Meet The Founder" section had a paragraph that mentioned Sara's name once and then pivoted to generic company-mission copy — never actually introduced her. Rewritten using only facts already established elsewhere on the site (founded 2007, boutique agency, "you work directly with Sara and our core team" — the same real claim already used in home-body.html's Why Choose Us section) — no invented biographical details.
   - `giving-back.html`'s "Total Contributions" section showed exactly one $2,000 donation, not an aggregate total (most other listed campaigns are in-kind/volunteer work with no disclosed dollar figure, so a real total isn't computable from what's on the page) — retitled to **"A Recent Contribution"** to match what's actually shown, rather than inventing a total.
   - `home-body.html`'s "What We Do" section title ("...Development & Marketing") and lead text ("digital marketing solutions") but the 6 service cards were 100% Build/Maintain-group services — zero Grow-group (marketing) services. Swapped the most redundant Build-group card (Shopify — WooCommerce already covers "e-commerce platform") for **Local SEO & Google Business Profile** (icon/title/description copied verbatim from its `all-services.html` directory card, per the existing verbatim-copy rule in §5.14). Also fixed the hero subcopy, which listed "Google Ads" as a current offering — `header.html`'s own mega-menu marks Google Ads Management `is-soon` ("Coming Soon"), so the page was overstating its own live capability; swapped for "Local SEO" (real, live, and now also represented in the services grid below it).
3. **Related/cross-sell service link relevance.** Audited every inline "pricing-inline-link" / FAQ cross-sell across all service pages against the real site taxonomy (Build / Maintain & Protect / Grow, per `header.html`'s mega-menu columns). Almost every existing cross-sell turned out to be genuinely justified (verified case-by-case, not assumed) — the client's general worry about "random service links" corresponded to two real, narrower bugs rather than a widespread problem:
   - `hourly-dev-blocks.html`: a link's anchor text promised "full WordPress hosting & maintenance" but the `href` pointed to Custom WordPress Development (a new-build service, Build group) instead of the WordPress Maintenance & Hosting Bundle (Maintain & Protect group) — a genuine text/destination mismatch, not just a taxonomy quibble. Fixed to point to `/wordpress-maintenance-hosting-bundle/`.
   - `amazon-listing-store-setup.html`: "Also selling on Walmart?" led into a link to Walmart **Ads Management**, implying Walmart store/listing setup (the direct parallel to "Amazon listing and store setup," this page's own service) when the linked page is actually ads management for a store you'd already own. No Walmart listing/store-setup page exists yet, so the link itself was the only option available — the fix was reframing the lead-in text ("Want to advertise your listings on Walmart too?") to accurately describe the destination rather than removing the only available cross-sell.
   - `giving-back.html`'s "Contact Us" CTA linked `/contact/`, which doesn't match the site's actual, consistently-used contact URL (`/contact-us/`, confirmed via `header.html`'s own nav links) — fixed.
   - Two items were investigated and confirmed to be **non-issues**, not fixed: `cybersecurity-packages.html`'s `[sg_popup id="14928" event="click"]...[/sg_popup]` wrapping several CTA buttons looks like a stray artifact at a glance but is a legitimate WordPress popup-plugin shortcode meant to survive as literal text in the static file until WordPress renders it (same pattern as the Trustindex shortcode noted in §5.14) — left untouched. `go-high-level-services.html`'s Order Now button `href="#"` looks like a placeholder but is intentional per explicit earlier instruction (no real `order.sitesbysara.com` ID exists yet for GHL) — left untouched.
- **Process note:** given the scale (30+ pages), the audit itself was delegated to 3 parallel read-only research agents (one per page group) with the taxonomy and "19 = correct" math given as fixed criteria up front, specifically to avoid rediscovering the same taxonomy/math independently 30 times; all fixes were then applied and re-verified directly, not delegated, to keep judgment calls (what to retitle something to, which replacement card to pick, exact link-text rewording) consistent across the whole site rather than fragmented across 3 independent agents' individual style choices.

---

### 5.28 Multi-Sub-Service Pricing Pattern — "Paid Advertising" (`paid-advertising.html`)
First of a batch of new combined pages (2026-09-21), merging several `is-soon` mega-menu placeholders — and, in this case, one already-live page — into one landing page. Introduces a new pricing-section pattern for pages where the combined services don't share one pricing shape.

**The problem this solves:** existing multi-tier pages (`walmart-ads-management.html`, now merged in) all used a single `.pricing-grid-4` Starter/Growth/Bloom/Harvest block, because the underlying `Services-info.html` data was already one clean 4-tier dropdown. "Paid Advertising" combines four platforms with three *different* pricing shapes: Google Ads and Meta Ads are flat one-time-setup-plus-flat-or-spend-based-ongoing items (3 and 4 separate cards respectively, no tiers), while Amazon Ads Management and Walmart Ads Management are each a clean 4-tier dropdown. Forcing the flat items into 4-column tier cards would fabricate tiers that don't exist in the source data — a `§2` violation.

**Pattern:** inside one shared `.pricing-outer-container` (unchanged), each platform gets its own labeled block in document order:
- `.pricing-divider` — a small uppercase label (`"Google Ads"`, `"Meta Ads (Facebook & Instagram)"`, `"Amazon Ads Management"`, `"Walmart Ads Management"`) that also doubles as a visual section break (`border-top`, extra `margin-top`) between platforms. First divider in the container has that border/margin suppressed (`.pricing-outer-container > .pricing-divider:first-of-type`) so it doesn't add a stray line right under the top bar.
- **Flat/non-tiered items** (Google, Meta) use a new lightweight card — `.pricing-addons-grid` (a 4-column, `.pricing-grid-4`-sized grid) of `.addon-item-box` cards: price tag, title, one-line description, optional `.addon-item-note` for a spend-based pricing caveat (e.g. Google Ads Ongoing's "$500/mo under $2,000 ad spend; 20% of spend above"), and its own real `order.sitesbysara.com` Order Now button. This is the same `.addon-item-box` pattern already used for `amazon-listing-store-setup.html`'s "Listing Enhancement Add-Ons" — reused here as a second, independent instance of the same component rather than inventing a new one, per the "reuse existing patterns" rule in `build-guide.md` §1.
- **Tiered items** (Amazon Ads Management, Walmart Ads Management) keep the existing `.pricing-grid-4` Starter/Growth/Bloom/Harvest block, one per platform, each followed by its own `.pricing-tier-note` (new, small print directly under that platform's grid) for a per-platform disclaimer that doesn't apply to the other platform's tiers (Amazon's $500 onboarding + 20% of spend vs. Walmart's flat $350 onboarding) — deliberately *not* folded into the single shared `.pricing-disclaimer` below the whole container, since that text is common to the page and a platform-specific fee doesn't belong there.
- Top bar's `.pricing-platform-pills` lists all platforms covered (`Google Ads` / `Meta Ads` / `Amazon Ads` / `Walmart Ads`) as plain `.platform-tag` pills — same component as the single-platform pages, just with more than one tag now that the container spans multiple platforms.
- **When to reach for this pattern vs. a single `.pricing-grid-4`:** only when the source data genuinely doesn't give the combined services one shared tier structure. A page combining two services that *do* share the same tier shape should stay as one grid — don't split into per-service dividers just because there are two names in the page title.

**Grounding note (per `build-guide.md` §2):** Amazon Ads Management's Growth/Bloom/Harvest tiers only had a price in `Services-info.html` (no separate feature list beyond the Starter/default option's "Up to $5k ad spend" / "1 strategy call") — per the existing "shared feature list across scaled tiers" rule, the higher tiers use a deliberately generic, still-true pair of bullets ("Scaled ad spend management" / "Ongoing strategy support") rather than inventing specific spend caps or deliverables for those tiers that aren't in the source data.

**Sitewide merge-and-relink, since this absorbed a real live page:** `walmart-ads-management.html` is deleted outright, not left as a redirect stub or orphaned file — its exact pricing/copy was folded into this page's Walmart section first (verified against the old file before deleting it), then every real reference to it was found (`Grep` for the filename across all `.html`, not just the obvious nav spots) and repointed: `header.html`'s desktop mega-menu and mobile menu both collapsed a 4-link "Paid Advertising" subgroup (3 `is-soon` placeholders + 1 real Walmart link) down to one real link now that the whole subgroup is live; `all-services.html`'s directory card was replaced (new icon, combined description, combined price range) rather than just re-pointing its href; `amazon-listing-store-setup.html`'s 3 Walmart cross-sell mentions (FAQ JSON-LD, inline pricing link, visible FAQ answer) were reworded, not just re-linked, since "See our Walmart Ads Management page" no longer describes what's at the new URL. `sbs-megamenu-preview.html` (client reference file) and `Services-info.html` (pricing source-of-truth export) were deliberately left untouched — neither is our output.

---

### 5.29 Primary-Grid + Secondary-Single-Offer Pricing — "CRM Build, Setup & Management" (`crm-build-setup-management.html`)
Second of the new combined-service pages (2026-09-21). Combines two `is-soon` mega-menu placeholders (CRM Build & Setup, CRM Management) into one page — no existing live page absorbed this time, so no delete/relink sweep, just two new real links replacing two `is-soon` ones in `header.html`'s existing "CRM" subgroup (which also keeps its pre-existing real `Go High Level (GHL)` link untouched, since GHL is a separate live product, not part of this merge).

**Pricing shape is different again from both prior pages** — not a multi-platform combine (§5.28) and not a single 4-tier dropdown. `Services-info.html` gives **CRM Build** as one 3-option dropdown (Automation Build $350, Starter Setup $750, Full Build & Training $3,000 — one-time) and **CRM Management & Optimization** as a single flat non-tiered $500/mo card. Per `build-guide.md` §4's "decide which flow is primary vs. secondary" guidance: CRM Build (3 real tiers, the thing a new client orders first) is the **primary** flow and gets a proper tier grid; CRM Management (one flat ongoing add-on, the thing an *already-built* CRM needs) is **secondary** and gets a single centered highlighted offer box instead of being forced into a fake tier grid.
- New `.pricing-grid-3` (a straightforward 3-equal-column sibling of the existing `.pricing-grid-4`) for the CRM Build tier cards — same `.pricing-card-col` component as every other tiered page, just three of them instead of four.
- New `.single-offer-wrap` (`max-width: 380px; margin: 0 auto;`) wrapping a single `.pricing-card-col.is-featured` for CRM Management — reuses the exact same card component as the tier grid (no new visual language), just presented alone and centered instead of in a grid, so it doesn't look like a 4th tier of the build grid it's describing.
- Both blocks sit under their own `.pricing-divider` inside the same `.pricing-outer-container`, same pattern as §5.28's per-platform dividers.

**A source-data inconsistency was caught and deliberately not reproduced, per this round's "no misleading content" directive:** `Services-info.html`'s `CRM Build` dropdown's shown feature list (for the default "Starter Setup" option) is `Workflow tweaks / Data cleanup / Monthly review / Ongoing optimization` — but "Monthly review" and "Ongoing optimization" are recurring-sounding deliverables listed under a **one-time** price, and that exact same 4-item list is *separately, independently* given as `CRM Management & Optimization`'s own feature list (the actual $500/mo ongoing service), where it's internally coherent. This reads as a copy-paste duplication in the source configurator, not a real claim that a one-time build includes ongoing monthly reviews forever. Rather than either blindly reproducing a self-contradictory claim (misleading) or silently inventing different build-tier features (fabricating), the CRM Build tiers show only the two items that plausibly describe one-time build work (`Workflow tweaks`, `Data cleanup`; Full Build & Training additionally shows `Team training`, since that tier's name explicitly promises it) — the full, unedited 4-item list stays on CRM Management, where `Services-info.html` gives it a second time and it's actually accurate. **General lesson: "ground truth" data can itself contain internal contradictions (a duplicated feature list pasted under the wrong price shape) — when two data points from the same source directly contradict each other, that's a real defect to flag/route around via judgment, not something to launder onto the page as fact just because it's technically "in the data."**

**Reciprocal cross-link added, not just a one-way link from the new page:** `crm-build-setup-management.html` links out to `/go-high-level-service/` (pricing-inline-link, a story row, and an FAQ item — "want it all in one platform instead?"), and since GHL's own existing FAQ ("Can you migrate my existing CRM into GHL?") answers the migrate-in direction but never addressed "I don't want GHL's funnel/marketing bundle, just a CRM," a new FAQ item (visible + JSON-LD) was added to `go-high-level-services.html` itself pointing the other way, rather than leaving the relationship one-directional.

---

### 5.30 Merging a New Service *Into* an Existing Live Page — "Marketing Visibility Package" → `local-seo-google-business-services.html`
Third of the new-page batch (2026-09-22), and a genuinely different case from §5.28/§5.29: no new URL was requested. The client's instruction was to combine `is-soon` "Marketing Visibility Packages" directly into the *already-live* Local SEO & Google Business Profile page — same page, same URL, expanded scope. This is the pattern to reuse for any future "merge into an existing page" request (distinct from "combine several `is-soon` items into a brand-new page," §5.28/§5.29's pattern).

**Scoped, non-destructive CSS addition — new grid, new card class, zero changes to the existing card's styling.** The page's pre-existing `.pricing-card-col` (used for the single Local Domination Package offer) is unconditionally centered/always-blue-bordered — it has no "plain vs. featured" tier concept, because until now it only ever rendered one card. Rather than retrofitting that shared class to support both the old single-offer look and a new 4-tier grid (risking a visual regression on the untouched Local Domination card), the new tier grid uses its own parallel class, `.mvp-tier-card` (+ `.pricing-grid-4`, + `.mvp-featured-badge`), modeled on the `.pricing-card-col`/`.featured-badge` convention from §5.28/§5.29 but fully self-contained. **General lesson: when adding a new pricing shape to a page whose existing single-offer card was never designed to have variants, give the new shape its own class rather than overloading the old one "since it looks similar" — a shared class two different call sites depend on is exactly what turns a scoped addition into an unintended regression.**

**Same source-data "shared feature list across tiers" rule as §5.28/§5.29, applied a third time:** `Services-info.html`'s `Marketing Visibility Package` dropdown only gives full feature detail for the default "Basic" option (GBP optimization / 12-15 keywords / 2 content pieces/mo / 6 social posts/mo) — the same list is shown on all 4 tiers (Basic $1,500/mo through Elite $7,500/mo) per the established rule, with an honest `.pricing-tier-note` disclaimer ("scope scales with tier — Basic tier's scope shown above") rather than inventing specific per-tier scope numbers that aren't in the source data.

**Page-level framing updated everywhere the added scope shows through, not just the pricing section** — this is the operational meaning of "eyebrow/title must match content" (§5.27) applied proactively during a merge, instead of reactively during an audit: meta description, `og:description`, the `Service` JSON-LD `description` and `offers.highPrice` (149→7500), the page banner's `<h1>` subtitle, the hero lead paragraph and footnote, a new alternating story row, 2 new FAQ items (visible + `FAQPage` JSON-LD), and the pricing section's own header copy ("One core package, plus focused add-ons" → "One core package, focused add-ons, or an all-in-one visibility package") all changed. Leaving any one of these stale after a scope-expanding merge would recreate exactly the "eyebrow promises X, content only delivers Y" class of bug documented in §5.27 — a merge into an existing page needs the same full-page consistency pass as building a new one, not just a pricing-block insertion.
- **What was deliberately left alone:** the trust ribbon's 3 existing stats (`$750/mo` Local Domination, `5` Local & GBP Services, `5 or 10 sq mi` 3-Pack radius) are still individually true after the merge — none became wrong, they're just no longer the *complete* picture. Per the established "don't force a 4th filler stat just to be exhaustive" precedent (`home-body.html`'s trust ribbon, §5.14), and since the Marketing Visibility Package is already prominent in the hero, pricing grid, story row, and FAQ, the ribbon was left at 3 stats rather than padded to fit the addition.

**Nav cleanup removed a whole placeholder subgroup, not just relabeled it:** `header.html` had a standalone "Marketing Packages" mega-menu subgroup (in the "Market & Brand" column) whose only entry was the `is-soon` "Marketing Visibility Packages" link. Since that service now lives inside the existing "Local SEO" subgroup's real link, the entire "Marketing Packages" subgroup (both desktop mega-menu and mobile menu) was deleted outright rather than pointed at the Local SEO URL — a second nav entry for content that's one click away inside another page would be a confusing duplicate link, not a helpful shortcut. `all-services.html`'s existing Local SEO card was updated in place (description + price range widened to `$149 – $7,500 / mo`) rather than a second directory card being added, since this is still fundamentally one service page, not two.

---

### 5.31 "Social Media Setup & Management" (`social-media-setup-and-management.html`)
Fourth of the new-page batch (2026-09-22). Straightforward instance of the §5.29 primary-grid + secondary-single-offer pattern (same shape as CRM Build/Management) — `Services-info.html`'s `Social Media` category has exactly two services: **Social Media Management** (a 3-option dropdown by posting volume — 5/mo $450, 12/mo $900, 20/mo $1,250, each covering up to 3 networks) as the primary `.pricing-grid-3`, and **Social Account Setup** ($325 one-time, per profile — handle reservation + branded profile image) as the secondary `.single-offer-wrap` offer, reusing both component classes verbatim from `crm-build-setup-management.html` rather than re-deriving them.
- **Ordering follows the real dependency, not just "biggest service first":** Account Setup is a prerequisite for a client with no existing profiles, so the copy (hero footnote, story row 2, FAQ) explicitly frames it as "only if you don't already have social profiles" / "so your accounts are ready before Social Media Management starts posting" — the two services are ordered Management-first in the pricing section (it's the bigger, more central offering) but the *narrative* makes the actual real-world sequencing (setup before management, for new accounts) explicit rather than leaving the reader to guess which comes first.
- **Deliberately excluded, not overlooked:** `Services-info.html`'s "Google & Meta Ads" category includes `Meta Boost Posts | Setup` and `Meta Boost Posts | Ongoing` — these sound social-media-adjacent by name, but they're **paid** promotion of existing posts (an ads-spend product, already scoped into `paid-advertising.html`'s Meta Ads section in §5.28), not organic content management. Including them here would have double-listed the same two `Services-info.html` cards under two different pages with two different order links. A pricing-inline-link, a story row, and an FAQ item all point from this page to Paid Advertising for exactly this "organic vs. paid" distinction, so a reader looking for boosted-post pricing isn't left without a path — but the actual pricing card only appears once, on the page that owns it.

---

### 5.32 URL Collision Caught Before Building — "Newsletter" (`newsletter-services.html`, not `/newsletter/`)
Fifth of the new-page batch (2026-09-22), and the first one where the client's literal requested URL was already taken by something unrelated. The client asked for a combined newsletter *service* page at `/newsletter` — but `newsletter.html` already exists and is live: a "Subscribe to Our Newsletter" page (a Brevo email-capture form) for *readers* to subscribe to Sites by Sara's own company newsletter, linked from the header's utility nav and footer as "Newsletter Archive" / "Subscribe to Newsletter". Building the new client-facing service page at that same URL would have silently overwritten a different, unrelated, already-functioning page.
- **Caught by checking for the literal file before writing it, not assumed away.** The instinct to "just use the URL the client gave" would have been wrong here — the client's naming request and the existing site's own information architecture collided, and the existing page wasn't something to guess about overwriting.
- **Escalated instead of silently picking a resolution.** Given the destructive potential (a live, linked, functioning subscribe form is not a placeholder — overwriting it isn't reversible via this project's normal "just re-edit the file" workflow, since the form's Brevo integration details would be gone), this was a genuine call for the client to make, not a judgment call to make alone. Presented with the conflict and 3 concrete resolutions (two alternate-URL options, one "move the existing page" option); client picked **`/newsletter-services/`**, leaving `newsletter.html`/`/newsletter/` completely untouched.
- **General lesson: before creating a new page at a client-specified URL, check whether that exact path already resolves to something live** — a quick `Grep` for the target filename/URL across the project, the same reflex already used for the "is this an existing real page vs. an `is-soon` placeholder" check in `build-guide.md`'s research step, just applied to the *destination* URL instead of the *service name*.

**Otherwise a standard primary-grid + addons-grid page** (same pricing shape as §5.28's Google/Meta Ads blocks, not the primary+single-offer shape of §5.29/§5.31): `Services-info.html`'s "Email Marketing" category has one 3-tier dropdown (**Newsletter Management** — Monthly $150/mo, Bi-Weekly $275/mo, Weekly $450/mo, `.pricing-grid-3`) plus 5 genuinely separate one-time services (Template Design $500, Deliverability & Domain Verification $180, Email List Import $65, Subsequent Campaign Send $250/send, Email Metrics Reporting $35/report — all in one `.pricing-addons-grid`, 4-per-row with the 5th wrapping naturally). A planned cross-link to a "Copywriting" page (for newsletter content writing) was written into the first draft, then removed before shipping — `/copywriting/` doesn't exist yet (it's a later page in this same batch), and this project's own rule is to never link to a page that isn't real; the cross-link is a candidate to add back once that page exists, not before.

---

### 5.33 "Graphic Design & Branding" (`design.html`) — Presenting Genuinely Different Products as an Ascending Tier Grid
Sixth of the new-page batch (2026-09-22). `Services-info.html`'s "Graphic Design" category is the largest single-category merge in this batch — 10 services, none of them dropdown/tiered on their own, ranging from a $15 business-card edit to an $8,500 brand-development engagement. The mega-menu's `is-soon` placeholder for this whole category was just one item, "Branding Package" — a reminder that a placeholder's name in the nav isn't necessarily the full scope of what it stands for; `Services-info.html`, not the nav label, is what actually defines the category (per `build-guide.md` §1's research order).
- **Verified the URL had no real conflict before reusing the client's exact requested slug.** Page 5 (§5.32) needed a substitute URL because `/newsletter` was already live; this page's requested `/design` had no existing `design.html` — confirmed by checking, not assumed — so unlike §5.32, the client's exact requested URL was used as-is. (`design.md`, this very file, is a different filename entirely — no collision.) The file was briefly drafted as `design-services.html` out of the same over-caution that page 5's real conflict justified, then renamed back to `design.html` once the "no such file" check came back clean — a reminder not to let one genuine collision (§5.32) generalize into avoiding every literal requested URL by default.
- **Four genuinely distinct products presented as an ascending 4-tier grid, not a "tier" in the dropdown sense.** Basic Logo ($500) → Logo Design Package ($1,000) → Branding Package ($2,200) → Brand Development ($8,500) are four separate `Services-info.html` cards with their own independent feature lists (not one dropdown card with shared/scaled features, unlike every prior tier grid in this batch) — but they form a natural scope progression, so they're grouped into one `.pricing-grid-4` for presentation, each card keeping its own real, distinct feature list (no shared-list rule needed here, since each tier's list is separately grounded in the source data). This is a different flavor of "primary grid" from §5.28's platform-divided grids or §5.29/§5.31's dropdown-tier grids — worth remembering as a third valid shape: same visual component, different underlying data relationship (independent products vs. one scaled service).
- **The remaining 6 services are a flat `.pricing-addons-grid`** (Business Card Design $300, Business Card Edit $15/card, Envelope Design $75, Poster Design $250, Postcard Design $450, Mailer/EDDM Design & Printing — custom quote), 3-per-row.
- **Custom-quote item handled the same way as every other page's custom-quote items:** Mailer/EDDM Design & Printing has no fixed price in `Services-info.html` (shown as "TBD" in the Configure Wizard Links tool) — the addon card shows `"Custom Quote"` as its price tag instead of a dollar figure, and its `Order Now` link still points at its real order ID (`#42`) since a custom-quote item still has a real, live configurator entry, it just doesn't have a fixed number to display. Excluded from the page's own JSON-LD `AggregateOffer` price range (`lowPrice`/`highPrice` are both drawn only from the 9 fixed-price items) rather than guessing a number for it.

---

### 5.34 "Copywriting & Content Writing" (`copywriting.html`) — Final Page of the Batch, and a Real Non-Monotonic Price Left As-Is
Seventh and last of the new-page batch (2026-09-22). `Services-info.html`'s "Content & Copywriting" category: one 6-option dropdown (**Content Writing**, priced by word count — 150/250/500/750/1000/1500 words) as the primary `.pricing-grid-3` (6 cards, wraps to 2 rows of 3 — the same grid class reused a third time, now proving out at a 4th, 5th, and 6th item count after 3-item and 4-item uses elsewhere in this batch, confirming it as a genuinely reusable "N small tier cards" component rather than a one-off), plus 3 one-time/per-word services (Blog Post Add-On $437/post, Human Content Writing $0.25/word, AI-Human Hybrid Content Writing $0.20/word, min. 250 words) in one `.pricing-addons-grid`.
- **A real internal inconsistency in the source data was left exactly as-is, not "fixed."** The Content Writing dropdown's prices are *not* monotonically increasing with word count: 150w=$45, 250w=$75, 500w=**$1,000**, 750w=$225, 1000w=$250, 1500w=$375 — the 500-word tier costs 4-13x more than every neighboring tier despite being priced by the same per-word logic as the rest. Verified via the Configure Wizard Links tool independently (not just `Services-info.html`'s own display) that `$1,000` is the real, live order price at ID `#68`, not a copy-paste or OCR-style error on this project's side. Unlike the CRM Build duplicate-feature-list case in §5.29 (where two *different* cards contradicted each other, making one demonstrably wrong), this is a single card with an internally-plausible-if-unusual price and no contradicting second data point to weigh it against — there's nothing to reconcile, just an unusual number. Per `build-guide.md` §2's "state plainly from the data, don't invent" rule, the tier displays $1,000 for 500 words exactly as given, in its natural word-count position in the grid (not reordered by price, which would scatter the tiers out of intuitive reading order) — a real example of the "no misleading content" standard meaning *report the real number accurately*, not *make the real number look more sensible*.
- **Two per-word (not per-piece) services get a price-tag format not used elsewhere in this batch:** Human Content Writing and AI-Human Hybrid Content Writing both have `price-empty` entries in `Services-info.html` (no flat card price, only a `svc-card-note` rate) — same shape as the Mailer/EDDM "Custom Quote" case in §5.33, but with a real, displayable number this time (a rate, not "TBD"). The `.addon-price-tag` shows `"$0.25 / Word"` / `"$0.20 / Word"` instead of a dollar amount, which is more informative than "Custom Quote" would have been here since these genuinely do have a fixed, known price — it's just denominated per-word instead of per-piece.
- **Reciprocal cross-links completed on both sides, closing out two links deferred earlier in the batch:** `newsletter-services.html` (§5.32) had a Copywriting cross-link written and then deliberately removed because this page didn't exist yet — it's added back now. `design.html` (§5.33) gets a new second `.pricing-inline-link` to this page (previously only linked to Newsletter), alongside this page's own outbound links to both Design and Newsletter — every page introduced in this batch that has a natural content/design pairing now links to its pair in both directions, not just forward to whichever page happened to be built first.
- **Batch-closing nav check:** after this page's `header.html` update, a `Grep` for `is-soon" href` across the whole file returned zero real matches — every mega-menu/mobile-menu link that was `is-soon` at the start of this batch (Paid Advertising's 3 sub-items, CRM's 2, Social Media's 2, Email Newsletter's 2, Design & Copy's 2 — 11 placeholder links total across §5.28-§5.34) is now a real link to a real page. The `.is-soon` CSS rules and the JS `querySelectorAll('.is-soon')` wiring were left in place (dead but harmless) rather than removed, since a future new service will need the same placeholder pattern again.

### 5.35 Corrected Audit Principle — Eyebrows Flex To Match Real Content, Never The Reverse (2026-09-22)
The §5.27 audit made one real mistake: on `about.html`, a section's eyebrow ("Meet The Founder") didn't match its body paragraph (real, original live-site copy that only mentioned the founder's name once, not an actual founder bio). The fix applied at the time **rewrote the real paragraph** — adding invented framing ("led it ever since," "Nearly two decades later") — to make it match the eyebrow. This was backwards. **Corrected principle, applied in this full re-audit:** the eyebrow/title is the thing this project added; the body copy underneath is usually the real, original content. When the two don't match, reword the eyebrow to fit the real content — never rewrite real content to fit an eyebrow. Content itself should only change to correct a specific wrong/stale fact (a number), preserving the original sentence's structure and meaning, never to add new claims or framing.
- **about.html fix:** reverted the "Meet The Founder" paragraph to its original wording (only "10 years"→"19 years" corrected numerically) and changed the eyebrow to "About The Agency."
- **Full re-audit dispatched:** 4 parallel read-only agents covering every page on the site (build-category pages, maintain/grow pages, the 7 new combined-service + company pages, and homepage/info pages + header), each given the corrected principle verbatim plus a new image-vs-content mismatch check. Result: the about.html case was the only real eyebrow-vs-content violation found anywhere — every other eyebrow/title on the site already matches its real content.
- **Genuine bugs found and fixed directly** (factual/numeric errors or leaked markup, not eyebrow-vs-content issues): `hourly-dev-blocks.html`'s WHAM Plus Hour Blocks Tier 2/3 cards wrongly reused Tier 1's "3 hours... for the rate of 1" bullet instead of stating their own 6/9-hour counts (also fixed in the visible FAQ + its JSON-LD mirror); `custom-development.html`'s FAQ JSON-LD was missing "24/7" that the visible answer includes; `giving-back.html`'s Aug. 2024 sponsorship card title only named one of the two organizations the real body copy covers (widened the title, left the body untouched) and had a stale `aria-label="Total Contributions"` left over from the §5.27 retitle; `support.html`'s ContactPage JSON-LD listed `addressLocality: "Salt Lake City"` under a ZIP (84107) that is actually Murray, UT — corrected to match the Murray, UT claim used consistently on `contact-us.html`/`book-a-free-consultation.html`; `home-body.html` had three internal-link drifts (a "View Our Portfolio" button pointing to a nonexistent `/our-portfolio` slug instead of the real `/portfolio/` convention, a hero "View Our Services" button pointing to a nonexistent `/services/marketing/` instead of the real `/all-services/` hub, and a "View Our Success Stories" link using `/testimonials/` instead of the real `/what-our-clients-say/` slug used elsewhere on the same page); `cybersecurity-packages.html` had a WordPress popup shortcode (`[sg_popup id="14928" event="click"]...[/sg_popup]`) leaked as literal visible bracket text around 4 separate CTA buttons in this static export — stripped the shortcode text (the button's real click-behavior still needs wiring to a real popup/lead-form destination, left as an open item since no real destination exists in this static export to point to).
- **Re-confirmed as already correct, not new findings:** `giving-back.html`'s earlier "Total Contributions"→"A Recent Contribution" retitle (§5.27) was the right call under this principle — the body was always a single real donation, never a running total. `copywriting.html`'s non-monotonic "500 words = $1,000" price (§5.34) was already independently verified against the real Configure Wizard order link before shipping — not a new/unverified anomaly.
- **Items surfaced for the business owner, not auto-fixed** (each requires a real-world fact or business decision this project has no way to look up, so per the "never guess/invent a number" rule they're reported rather than resolved): a direct contradiction between `seo-plans-site-audit.html`'s FAQ ("GA/Search Console setup is a separate service") and `google-analytics-search-console-setup.html`'s FAQ/hero/trust-ribbon ("included with any SEO plan," stated 3 times) — pick one and align both; 4 email add-on services on `email-setup-migration.html` (Outgoing Assistance, Company Catch-All, Send & Reply As Another Alias, Email Group Setup) with no matching entry in `Services-info.html` or the live order system, kept as real (per a standing project memory noting these are known not to map 1:1 to the configurator) rather than removed; `go-high-level-services.html`'s Order Now button is wired to `href="#"` (no real order ID exists yet) and its $3,000+$500/mo pricing is only inferred from generic CRM catalog entries that never mention "GHL" by name — **explicitly left untouched per the user's instruction** in §5.36; unsourced/inconsistent uptime claims ("99.999%" on `wordpress-maintenance-bundle.html` vs. "99.9%" on `simple-site-hosting-bundle.html`, same underlying hosting); `cybersecurity-packages.html`'s "Certified IT Assessment" claim has no supporting detail on the page; and both `seo-plans-site-audit.html` and the Marketing Visibility Package tiers on `local-seo-google-business-services.html` show identical feature bullets across tiers with a 2-5x price spread (source data only ever exposes detail for the default/cheapest option, same limitation noted in §5.29/§5.33/§5.34).

### 5.36 Full Coverage Cross-Check Against the Live Order System (2026-09-22)
The user asked for a direct check against the "Configure Wizard Links" artifact (the live order-system catalog, 128 services — see the `reference-order-link-generator` memory) rather than just re-checking `Services-info.html` again: does every real, live service have a home somewhere on the site? Read through the artifact's full catalog (all 20 categories, scroll-captured via the Browser pane since it renders in a cross-origin sandboxed iframe with no accessible DOM/network payload) and cross-referenced each category against the page(s) that should cover it.
- **Result: only 2 real gaps, both now fixed.** Every other category (WordPress Website, E-Commerce, Shopify, Simple/Static Site, Hosting, Graphic Design, SEO, Google & Meta Ads, Social Media, Amazon Marketplace, Website Care, CRM, Content & Copywriting, Development: Other, Walmart Ads) was already fully represented on its corresponding page, confirming the 4-agent audit's per-page pricing checks in §5.35 were accurate.
- **Gap 1 — "Press Release Distribution" ($150, card-64) and "Press Release Writing & Distribution" ($275, card-65)** existed in `Services-info.html`'s Marketing category but were not on any built page. Added as a new "Press Release Distribution" addon block on `copywriting.html` (the natural home, since one variant includes writing the release) with real Order Now links.
- **Gap 2 — "Local SEO Plans" (card-52, a `dd-card` with 4 tiers: Starter $350/mo, Growth $500/mo, Bloom $650/mo, Harvest $2,250/mo)** was completely absent from `local-seo-google-business-services.html`, which only covered the separate flat-rate "Local Domination Package" ($750/mo). Added as a new 4-tier `.pricing-grid-4` block (same "same feature list across tiers + scope-scales-with-tier footnote" pattern as the page's existing Marketing Visibility Package block, since the source data only exposes full feature detail for the default/Starter option) plus a new FAQ item (visible + JSON-LD) distinguishing it from Local Domination Package so the two don't read as redundant.
- **Bonus finding — resolved, not just reported:** cross-referencing the order system's "Google Workspace / Microsoft 365 Setup & Migration" category (4 real items: Initial Setup $350 one-time *including* 1 free migration up to 10GB [card-118], Email Migration $225/account for anything beyond that [card-119], Email Account Setup $59 [card-120], Email Alias Setup $29 [card-121]) against `email-setup-migration.html` surfaced the exact contradiction flagged as unresolved in §5.35 — the page's own top pricing card charged **$500** for setup-with-migration and reserved $350 for a "no migration" discount, backwards from the real $350-already-includes-migration structure confirmed independently by both `Services-info.html` and the live order system. Fixed: card price $500→$350, added a real Order Now link (`?id=118`, previously just linked to a "Contact Now"/`/contact/` button with no real destination), reframed the "Full Data Migration" ($225/account) card's copy from looking like a required second cost to being for migrations *beyond* the included 10GB or migration-only engagements, corrected the FAQ answer and JSON-LD to match, and updated the page's stale `/contact/` links (3 of them) to the real `/contact-us/` slug used elsewhere on the site. The page's other 2 cards (Outgoing Assistance $39, Company Catch-All $250) and 2 of its 4 addon items (Send & Reply As Another Alias $129, Email Group Setup $59) still have no matching order-system entry — left as-is, treated as real custom-quote-only services per the standing project memory on this exact page, not removed.
- **GHL exception:** the user explicitly said to leave `go-high-level-services.html` untouched in this pass (its broken Order Now link and unverified CRM-catalog price mapping, both noted in §5.35, remain open).

### 5.37 Terms of Service & Privacy Policy — Verbatim Legal Content, Design-Only (2026-09-23)
The user asked for these two pages with the explicit instruction: exact same content, no changes allowed, except correcting anything date-related that's genuinely stale. Pulled both pages live from `sitesbysara.com/terms-of-service/` and `sitesbysara.com/privacy-policy/` (via the Browser pane, since neither existed anywhere in this project) and transcribed the text verbatim — including the source's own inconsistent capitalization/punctuation quirks (e.g. "site edtior" typo in Terms §12, "this section 7" self-reference inside what's numbered §8, the bracketed `[Brevo] — [purpose...]` placeholder-style entries in Privacy's Third-Party Sharing list) rather than silently correcting them, since the instruction was content-verbatim, not copyediting.
- **Date check: nothing needed updating.** Both pages share "Last updated: April 10, 2026," which predates today (2026-09-23) and is therefore a real, still-valid historical edit date, not a stale figure — left untouched. Privacy's "At this writing (4/2026), we do not currently use AI tools..." parenthetical is internally consistent with that same date. No calendar dates anywhere in either document needed correction.
- **Bonus cross-check:** Privacy Policy's real contact address ("5769 S Sagewood Drive, Murray, UT 84107") independently confirms the `support.html` JSON-LD fix made in §5.36 (which corrected `addressLocality` from "Salt Lake City" to "Murray" based on the ZIP code alone, before this page's content was pulled) was the right call.
- **Design approach:** built `terms-of-service.html` and `privacy-policy.html` as a shared "legal document" template — the standard `page-title-banner` (brand gradient) + a small meta bar (For/Website/Last-Updated pill) + a sticky-on-desktop table-of-contents sidebar with anchor links into each numbered/named section, collapsing to a full-width card above the content on mobile (`@media max-width: 900px`). This is new page-chrome/navigation scaffolding around the real content, not a content change — no sentence, number, or list item was reworded, reordered, or omitted from either source page.
- **Filenames match the real live slugs** (`/terms-of-service/`, `/privacy-policy/`) already referenced in `footer.html` — no other file in the project referenced these pages, so no other links needed updating.
- **Correction (2026-09-23):** the real slugs on the dev server are actually `/terms-of-service/` and `/privacy-policy/` (the plain slugs are occupied by older pages, same "-2" pattern already established for `/contact-us/`). Renamed both files to `terms-of-service.html` / `privacy-policy.html` and updated `footer.html`'s two legal links to match. The one real quoted URL inside `terms-of-service.html` itself (§16(e)'s `https://www.sitesbysara.com/privacy-policy/`, pointing at the live public site, not this dev server) was left as-is — that's real source content referencing production, not an internal nav link.

### 5.38 Services Mega-Menu Rebalance (2026-09-23)
The 4-column Services mega-menu (`header.html`, both the desktop grid and the mobile accordion) had two real problems, not just a subjective "looks off": columns were badly imbalanced (Build had 10 items across 3 subgroups while Market & Brand had only 4 across 3), and 7 of its 13 subgroups contained exactly one link each (Shopify, SEO, Local SEO, Analytics & Tracking, Paid Advertising, Social Media, Email Newsletter) — each got a full bordered subgroup box and label for a single item, which is what actually reads as "ugly": lots of wasted header chrome for no real grouping benefit.
- **Regrouped by actual service relationship, not just to hit even counts** — e.g. Merchant Processing Add-On moved from a generic "Other Services" catch-all into "WordPress & E-Commerce" (it's a checkout add-on for those builds); Site Audit & Priority Fixes moved from Build into Grow's "SEO & Visibility" (its own page already bundles optional GA/GTM + GSC add-ons, so it's a technical-SEO service, not a one-time dev project); Hourly Dev Blocks moved from Build into Maintain & Protect's new "Ongoing Support" subgroup (it's a recurring retainer, not a one-time build, paired naturally with Website Care); Go High Level + CRM Build/Setup/Management moved from Grow into Market & Brand's new "CRM & Automation" subgroup (customer-relationship/communication tooling reads closer to email/social nurture than to traffic-acquisition SEO/Ads).
- **Result:** Build 8 (WordPress & E-Commerce ×4, Simple & Static Sites ×2, Apps & Marketplaces ×2), Maintain & Protect 6 (Hosting & Maintenance ×2, Ongoing Support ×2, Security & Email ×2), Grow 5 (SEO & Visibility ×4, plus a single bare Paid Advertising link with no wasted label since there's no natural sibling for it), Market & Brand 6 (Content & Design ×2, Social & Email Marketing ×2, CRM & Automation ×2) — 25 links total, same as before (verified via `grep` that every real href survived the move with none dropped or duplicated). Column-height variance dropped from a 10-vs-4 spread to 8-vs-5.
- **Mobile accordion brought in sync and improved beyond parity:** the mobile Services panel previously had *no* top-level grouping at all — its 13 subgroup labels just ran together in one flat list with zero indication of Build/Maintain/Grow/Market structure. Added a new `.custom-m-top-title` style (bold, navy, larger than the existing `.custom-m-group-title`, with a small color-coded dot matching each column's desktop icon color) as a section divider between the 4 top-level groups, so mobile now shows the same structure as desktop instead of a flatter, less legible version of it.
- Verified in the Browser pane at both desktop (1440px, forced `.custom-is-open` via `javascript_exec` since click/hover doesn't fire on a standalone `file://` snapshot) and mobile (375px) — both render correctly, and a `grep` diff confirmed the mobile and desktop link sets are identical (25 hrefs each, same set).

### 5.39 Tabbed Portfolio Gallery With Lightbox (`design.html`, 2026-10-08)
Brought over from the live `/marketing/branding-and-graphic-design` page (Logo Design, Print Designs, Branding tabs; the live "Websites" tab was left out because those projects live on `/our-portfolio/`). Built on §5.16 (horizontal pill tablist, one `.is-active` panel at a time), with these differences for artwork that must never be cropped:

- **Natural proportions, no crop.** Every `<img>` is `width:100%; height:auto` with its real `width`/`height` attributes. Logos and print pieces are 1024x824, the Branding boards are 16:9, and a 4-column row only ever holds one proportion (Branding is exactly 4 + 4). Cards in a row stretch to equal height (`align-items: stretch`) so a two-line caption does not leave a ragged bottom edge. A short last row stays left-aligned (§5.16).
- **Grid:** `repeat(4, 1fr)` desktop, `repeat(2, 1fr)` at `<=900px`, `1fr` at `<=600px`. The tablist scrolls horizontally on narrow screens instead of wrapping.
- **Card = `<figure class="portfolio-card">`** holding a `<button class="portfolio-thumb">` (zoom icon bottom-right, always visible on touch via `@media (hover: none)`) and a `<figcaption>` with the client or piece name. `.portfolio-card` is a checker-skipped class, so client names containing digits are allowed there.
- **Lightbox** (`#portfolioLightbox`, `role="dialog"`, `aria-modal`): click or Enter on a thumbnail opens it; it browses only the images of the open tab (previous/next buttons and Left/Right arrow keys, wrapping); Escape, the close button or a backdrop click closes it; focus moves to the close button, is trapped among the three buttons, and returns to the thumbnail that opened it. Page scrolling is locked while open.
- **Tabs are accessible:** `role="tablist"/"tab"/"tabpanel"`, `aria-selected`, `aria-controls`, roving `tabindex`, Left/Right/Home/End keys.
- **Images come from the existing Media Library through the image CDN** (`https://i0.wp.com/sitesbysara.com/wp-content/uploads/...?fit=W%2CH&ssl=1`). Oversized originals (a 4608x2592 PNG weighs 4.2 MB) are never loaded as-is: thumbnails use `fit=800%2C450` and the lightbox `fit=1600%2C900`. All images are `loading="lazy"`, so the hidden tabs cost nothing until opened.
- **Buttons need explicit `:hover/:focus/:active` resets** (background and `color ... !important`) because Hello Elementor styles bare `button` elements pink on hover.

---

### 5.40 Local Presence Section + Colorado Location Page (2026-10-14)

- **Local presence section** (`.local-section`): white band (`padding: var(--section-gap) 0`) between the FAQ and the CTA banner on four service pages (removed from `local-seo-services.html` on 2026-11-09 at the client's request: she wants national clients, not a geographic focus; list and copy rules in `SERVICE-PAGE-GUIDELINES.md` section 4). Section header + a 2-column `.local-grid` of `.local-card` links (tinted `--bg-light` card, 44px blue-tint pin icon, title, one sentence, "link →" line, lifts 3px with `--shadow-floating` on hover; one column under 640px) + one `.section-note` line of case-study and review links.
- **Location page `colorado.html`** (`/colorado/`, replaces the live `/colorado/` and `/seo-company-colorado-utah/`): built from the standard service-page components without pricing: banner, hero with an `.office-card` instead of an image (gradient pin tile, "Our Colorado office", city, one sentence, Google Business Profile + call buttons), shared trust strip, 8 linked `.scope-card` service cards (white section, cards tinted `--bg-light`), 2 story rows (Local SEO, the Cornerstone Exteriors case study), 5-question FAQ, CTA with a 4-item checklist. JSON-LD is a `ProfessionalService` (Colorado Springs, CO, `areaServed` Colorado) plus `FAQPage` from the same list. The checker reports exactly three expected errors on it (no pricing iframe, no resize listener, no `#pricing` button); that is correct for a location page.
- Linked from the Book a Free Consultation page (trust pill) and the header search index. The Contact page's "Connect with Google My Business" box (Murray UT, Colorado Springs CO, Colorado web design & SEO) and the footer Company column link were removed on 2026-11-09 at the client's request (national, not geographic, positioning). Left in place pending her answer: the Contact page's "Two Office Locations" tile, the same Google My Business box on `become-a-partner.html` and `book-a-free-consultation.html`, and the same local presence section on the four pages above.

### 5.41 Payment Page Components (`merchant-processing-addon.html`, 2026-10-17)

- **Platform cards** `.pp-grid` > `.pp-card` (3 columns, 1 under 1024px; `.is-featured` = 2px blue border + gradient `.pp-card-flag` badge), **rule callout** `.pp-callout` (blue-tint panel), **compatibility table** `.pp-table` inside `.pp-table-wrap` (blue header row, green "Yes" / red "No", scrolls sideways under 640px, `<caption>` is screen-reader only), **processing rates** `.pp-rates` > `.pp-rate-card` (label / value rows, note, official-pricing link that opens in a new tab), **steps** `.pp-steps` (numbered list in one rounded card), disclaimer `.pp-disclaimer`.
- Section backgrounds alternate white / `.pp-section.is-tint` (`--bg-light` with borders). All new classes are in the page's own stylesheet; the client mockup's own palette and serif font were not used.
- **Pricing cards are 2 columns on every page** (1 on phones): the `sbs-pricing-cards` plugin prints `.pc-wrap .pc-grid{grid-template-columns:repeat(2,...)}` after the order system's own 4-column CSS (`sbs_pricing_cards_columns` filter changes it).

### 5.42 HTML Sitemap (`sitemap.html`, `/sitemap/`, 2026-10-21)

- Standard banner (H1 "Sitemap") + one intro line + the `[sbs_sitemap]` shortcode, which prints every published page and blog post (`wp-snippets/sbs-sitemap.php`, installed like the other snippets). The page's own stylesheet carries all the CSS (`.sbs-sitemap-*`).
- **Pages** are grouped like the header menu (Main Pages, Build, Maintain & Protect, Grow, Market & Brand, Our Work, About Us, Locations, Support & Updates, Legal) in 3 masonry columns (`columns: 3 300px`, 1 on phones). The "Our Work" card also lists every published `portfolio` post-type item. A page that is in no group prints under "More Pages", so a new page is never missing; add its slug to `sbs_sitemap_page_groups()` (or the `sbs_sitemap_page_groups` filter) to place it. **Blog posts** are one full-width card per category (Yoast primary category), the posts flowing into 3 columns, each post listed once.
- Skipped: drafts, private/password-protected items and anything Yoast marks noindex. Output is cached 12 hours and cleared on every save/trash/delete.
- Linked as "Sitemap" in the footer bottom bar, after Terms of Service and Privacy Policy.

### 5.43 Portfolio From the Post Type (2026-10-22)

- Case studies are items of the `portfolio` post type (`/portfolio/<slug>/`). `our-portfolio.html` prints its cards with `[sbs_portfolio_grid]` and every `portfolio-*.html` prints its previous / next block with `[sbs_portfolio_nav]` (both in `wp-snippets/sbs-portfolio.php`). The markup and classes are exactly the old hand-written ones (`.portfolio-card`, `.project-nav-*`), so the CSS already in those pages is unchanged.
- Order = the item's "Order" number (lowest first), then oldest first. The first item's previous and the last item's next are the "Browse All Projects" card. Card picture = the item's **featured image** (the tall full-page screenshot that scrolls on hover; `large` size). The small thumbnail in prev / next is the same image (`object-position: top`).
- New or re-ordered projects need no page edits; the snippet purges LiteSpeed for the portfolio page and every item on save.

### 5.44 Booking and Thank-You Pages (2026-10-23)

- `book-with-sara.html` (`/book-with-sara/`) and `book-with-jocelyn.html` (`/book-with-jocelyn/`): standard banner (H1 only, no subtitle) + one `.booking-card` holding that person's Google Calendar appointment iframe (700px tall, 900px under 600px wide) and the same SMS opt-in disclaimer as `book-a-free-consultation.html`. Sara's iframe is the one from the consultation page.
- `30-minute-initial-consultation.html` (`/30-minute-initial-consultation/`, 2026-12-11): a copy of the `book-with-sara.html` page for another Google Calendar appointment schedule (the newer `calendar/u/0/appointments/schedules/...` embed URL, kept exactly as supplied). Standard H1-only banner "30 Minute Initial Consultation" + one `.booking-card` with the iframe (`title="Book a 30 minute initial consultation"`; 860px tall, 1050px under 600px wide like the other two, the client's snippet said 600 which would make the widget scroll inside itself) and the same SMS opt-in disclaimer. Like the two pages above it is unlisted: not in the header, search index, sitemap snippet or all-services; it is meant to be shared by direct link. No JSON-LD (same as the other booking pages).
- `thank-you.html` (`/thank-you/`): banner "Thank You" + a centered `.thanks-card` (gradient top edge, gradient check badge that pops in and draws its tick, one heading, one sentence, "Back to Home" button). The animation is off under `prefers-reduced-motion`. Set this page to noindex in Yoast.

### 5.45 Quote Calculator Page (`wordpress-to-html-conversion.html`, 2026-10-28)

- Built from the standard banner, hero, shared trust strip and closing banner; the middle is client-supplied (see `SERVICE-PAGE-GUIDELINES.md` 2b). The hero's right column holds the two "short answer" cards (`.answer-card`, tag dots coral for yes and green for no) instead of an image, so the page needs no image prompts.
- Sections alternate white / `.wc-section.is-tint`: reason cards (`.reason-card`, coral-tint icon tile), comparison table (`.compare-table`: blue header row, wraps and fits the phone width instead of scrolling), cost cards (`.cost-card`, the highlighted one has the 2px blue border), stat cards (`.stat-card`), a split section (check list left, `.how-card` right) and a peach single-column closing banner.
- Calculator (rebuilt 2026-11-15, see the page-count bullet below): `.quote-card` holds the two fields (`.inputs`: number of pages, WHAM per year), a prompt line (`.status`) and `.quote-result`, which stays `hidden` until a valid page count is typed (the page defines `[hidden] { display: none !important; }` so component display rules cannot reveal it early). The headline price sits in a blue-tint `.price-box`; the stats and the 3-row table reuse the case-study components. The script keeps its prices in the `BASE`, `PER_PAGE`, `HTML_HOSTING_YEAR` settings; the quote is `BASE + PER_PAGE x pages` ($350 + $35 x pages).
- **Two copies (2026-11-06):** the calculator sits directly under the banner (`#quote`, `.wc-section.is-tint` so it separates from the white hero) and again before the closing banner (`#quote-bottom`, white). Same markup, section id / `aria-label` / tint aside. The script collects every `[data-quote]` section and finds its fields by `data-q` (`site`, `pages`, `wham`, `status`, `result`, `price`, ...), never by id, so ids stay unique (only the three input ids carry a `-top` / `-bottom` suffix for their labels) and the copies stay in step: input in one is mirrored to the other and the quote and the page-count hint under "Request this quote" update in both. Only the copy the visitor is typing in gets `aria-live="polite"` on its `.price-box` (`data-q="live"`), so a screen reader announces the new price once, not twice.
- **"Request this quote" (2026-11-09):** a plain `<a>` in each copy (`target="_blank" rel="noopener noreferrer"`, like every other `order.sitesbysara.com` link) to `https://order.sitesbysara.com/configure?services=27.1,27.2`. The order page reads `?services=id1,id2` (also `?id=` and `?service=`) and preselects each item; since 2026-11-14 it also reads `id:quantity`, so the script rewrites the link as `?services=27.1,27.2:<pages>` from the typed page count (2026-11-15) and `.quote-hint` under the button just says "Opens our order page with your N pages already entered." Item ids come from the order page itself (each card is `data-id` / `id="card-27.1"`), not from guesswork.
- **Number of pages instead of a website address (client request, 2026-11-15):** Sara asked for the website-address box and the automatic count to go. The page field is the first control; its helper line is "Count your blog posts too. Not sure how many pages are in your website, check for free here." (the last words link to `https://www.xml-sitemaps.com/` in a new tab, with a screen-reader-only "opens in a new tab" note). That tool is free up to 500 pages and counts every address it finds, so its number can run higher than the real page count; the fine print already says the final quote is confirmed after review. Her price sentence ("Our fee: $350 + $35/page, then we will renew your domain, set up SSL, and host your website for just $25/mo or $285/year.") is the lead text of both calculators. Until the field holds a whole number of 1 or more, the result stays hidden and `.status` shows "Enter your number of pages to see your quote." (empty field) or "Please enter a whole number of 1 or more."; a blank or 0 must never be priced as 1 page. The order page's "Number of Pages" quantity stops at 9,999 (it was 99 until 2026-11-14), so above that the link sends 9,999 and the hint says to put the real page count in "Anything else we should know?". QA values: 1 page $385, 6 pages $560, 10 pages $700, 41 pages $1,785, 100 pages $3,850. The savings figures still use `HTML_HOSTING_YEAR` = $300 ($25 x 12); the $285/year yearly option from Sara's line is not used in the maths.
- Check marks use the standard stroke-2 path in green; the car-analogy icons are inline SVG (no text glyphs, no emoji).
- **Scripts and LiteSpeed "Delay JS" (found 2026-10-29):** on the live site LiteSpeed Cache rewrites every inline script to `type="litespeed/javascript"` and runs it only after the visitor's first interaction (plus a delay), so a click that needs its own script can arrive first, and a form with no handler yet reloads the page (`?#quote`) and does nothing. A script that a click depends on therefore carries `data-no-optimize="1" data-no-defer="1"` (the plugin skips it, confirmed in its source). While this page still had a URL form, that form also had an inline `onsubmit` (inline handlers are not delayed) that stopped the reload, showed "Getting ready" and queued the click; the calculator now has no form, so only the attributes remain (and `calc()` runs once at load, so anything typed before the script arrived is priced as soon as it does). Reuse both on any future page whose button or form depends on its own script.

### 5.46 AI Website Help Landing Page (`built-an-ai-website-now-get-it-working.html`, 2026-11-16)

- Client-supplied copy and layout notes (see `SERVICE-PAGE-GUIDELINES.md` 2b). Built from the standard banner, hero, shared trust strip and FAQ; the shared CSS (tokens, banner, hero, buttons, trust strip) is copied from `wordpress-to-html-conversion.html` and the FAQ CSS from `local-seo-services.html`. Section order: banner, hero, trust strip, problems (white), how it works (`.ai-section.is-tint`), why Sites by Sara (white), smart-choice band (tint), costs (white), FAQ, peach closing banner (the standard CTA box). White and tint alternate; `.ai-section` is the page's `padding: var(--section-gap) 0` section.
- Hero: copy left (eyebrow, H2, lead, two buttons, then `.review-note`, a peach-tint note with a coral search icon tile). Right column is `.ready-panel`: a white card with a pale header bar (three small status dots + the title) and a five-row check list (green check discs), layered over a soft brand-gradient plate offset 16px down and right (`::before`, 16% opacity) for depth. The panel now overlaps a stock photo (see the 2026-11-18 revision at the end of this section).
- Problems: `.problem-grid` 2 columns (1 on phones), `.problem-card` (white, `--radius-lg`, lifts and turns the border blue on hover) with a 52px `.card-icon` tile, a large hook title (`.problem-title`, 1.2 to 1.35rem, weight 600) and one short paragraph. The main button repeats under the grid (`.btn-group.is-center`).
- Steps: `<ol class="steps-grid">` of three `.step-card`s with a large gradient numeral (`.step-num-badge`: `display: block; width: fit-content` so the brand gradient spans the digit, `background-clip: text`, a `forced-colors` fallback) and a short gradient connector line between cards (horizontal on desktop, vertical under 820px). The checker skips `.step-num-badge`.
- Why Sites by Sara: `.proof-grid` 3 columns (2 under 1024px, 1 under 600px), `.proof-card` with a 44px icon tile that alternates coral and blue, bold lead-in as the title. The "smart choice" argument is its own full-width tinted section (`.smart-grid`: headline left under a short gradient bar, text right, last paragraph in navy); it has its own H2 so the heading outline stays clean.
- Costs: two `.cost-part` cards (a 4px blue and a 4px coral top edge) and the ownership line as a larger-type `.ownership` callout (peach border, coral left edge, key icon). No amounts anywhere. The related-services `.section-note` sits under it.
- Closing banner: the standard peach CTA box (`.cta-banner-box`, eyebrow "Next Steps", blue H2, copy and the two buttons on the left, the "Helpful to have ready:" `.prep-card-right` card on the right; one column under 820px). A dark navy band with brand-colour glows was built first (the document asked for a dark band) and dropped on 2026-11-16 because it clashed with the live site's footer. The phone button is a plain `.btn-outline` (in `client-content`, it carries digits). The three checklist items are ours but come from the client's own text (the contact paragraph and the "My AI website is not working" answer).
- Motion is hover lift only and is switched off under `prefers-reduced-motion`. The page has one script, the shared trust-strip count-up.
- Header menu (2026-11-16): linked as "Built an AI Website? Now Get it Working" (the page name) in the Services mega-menu, both the desktop grid and the mobile accordion, under Maintain & Protect > Ongoing Support below Website Care. Maintain & Protect was the shortest column, so it now matches Grow and Market & Brand at 6 links (Build stays 8); the desktop and mobile Services link sets are still identical.
- Revision 2026-11-18 (client review, see 5.47): hero photo stack (a Pexels people photo with the `.ready-panel` overlapping its lower edge), the first proof card now links to `/html-sites/` (`/static-html-sites/` until 2026-12-10; "See sites we have built"), a `.samples-block` under the proof grid with two `.sample-card`s (Sirs Barbershop, Eco Moving Utah), and a `.section-photo` in the smart-choice band.
- Revision 2026-12-10 (Sara's Claude artifact, copy and platform detail; full list in `SERVICE-PAGE-GUIDELINES.md` 2b): section order is now banner, hero, trust strip, problems, how it works, why Sites by Sara, smart-choice band (tint), `#stack` (white), `#own-your-site` (tint), costs (white), FAQ, `#platforms` (white), closing banner. New components, all in the page's own CSS: `.tag-list` (centered row of white pill chips, `--shadow-subtle`, wraps on phones) under the `#stack` and `#platforms` headers with a `.section-note` line below; `#own-your-site` reuses `.smart-grid` / `.smart-head` / `.smart-text` (headline left, one paragraph right); `.hero-call` is a blue underlined text link for the phone number that sits after the two hero buttons and wraps under them when the row is full. The FAQ has 11 items; the visible list and the FAQPage JSON-LD match exactly (checked in the browser).

### 5.47 Client Site Sample Cards, Hero Photo Stack and Photo Frames (2026-11-18)
Client direction (ClickUp thread, 2026-11-16/17): show people sitewide, show actual client websites instead of placeholder wireframes, link "Sites We've Built" to real sites, and put sample sites on the Static HTML page. Used on `static-sites.html` (`#sites-we-have-built`, between the story rows and the FAQ) and `built-an-ai-website-now-get-it-working.html` (`.samples-block` inside `#why-sara`). The CSS block is identical on both pages (search for "CLIENT SITE SAMPLES").

- **Renamed 2026-12-10 (QA: find and replace sitewide, "static HTML sites" to "HTML sites").** The page title, banner H1 ("HTML Websites"), FAQ, scope text, nav labels ("HTML Sites", group "Simple & HTML Sites"), directory card, pricing accordion, hosting-bundle and conversion-page links all use the new name and the live slug `/html-sites/`. The file name, `page-sync` marker, `pp-static-sites` id and the order-system category are unchanged. Details in `SERVICE-PAGE-GUIDELINES.md` section 2b.
- **Sample card** (`<article class="sample-card portfolio-card">`, the `portfolio-card` class is what makes the checker skip client names): `.sample-grid` is `repeat(auto-fit, minmax(min(100%, 340px), 1fr))`, max 960px, so two cards sit side by side and a third or fourth wraps cleanly. Inside: `.sample-frame` (a browser frame: three grey dots and a white URL pill in `.sample-chrome`), `.sample-viewport` (16:10, `overflow: hidden`, `container-type: size`) holding one tall `<img class="sample-scroll">` (the full-page screenshot, 720px wide, real `width`/`height`), then `.sample-meta` with the client name (`h3.sample-name`), the type line ("One-page HTML website", only for sites that really are static HTML), and a `.sample-visit` link ("Visit site" with an arrow).
- **Scroll on hover:** the screenshot slides up by `calc(-100% + 100cqh)` over 11 seconds while the card is hovered or has focus inside (`.sample-card:hover` / `:focus-within`), and eases back in 1.2 seconds. It is wrapped in `@supports (height: 1cqh)`, so older browsers just show the top of the page. Under `(hover: none)` and `prefers-reduced-motion: reduce` nothing moves.
- **Links:** the screenshot link is a decorative duplicate (`aria-hidden="true" tabindex="-1"`); the only focusable link is "Visit site", with `aria-label="Visit <name> (opens in a new tab)"`. Both open in a new tab with `rel="noopener nofollow"` (same as the portfolio pages). The link colour restates hover/focus/active with `!important` like every other link here.
- **Only approved sites.** The client decides which sites appear. On 2026-11-17 she approved only `sirsbarbershop.com` and `ecomovingutah.com` (real one-page HTML sites). Sites that are WordPress (Paradigm, Anthro-spective, Maddox) are not "HTML" sites, and `maddoxsolarshieldpro.com` currently shows "Account Suspended". `mywaterwalkers.com` is "soon". Her third URL resolved to the sitesbysara.com homepage and is still unconfirmed. Re-check that a site loads and is not an error page before adding it.
- **Adding a site:** run `python scripts/make_client_site_images.py <slug> <url>` (headless Chrome via Playwright; writes `images/client-<slug>-home.webp` and `images/site-preview-<slug>.webp`), look at both images, upload them to the media library, then copy one `.sample-card` block and change the name, URLs, file names and alt text.
- **Hero photo stack (AI page):** `.hero-photo-stack` (max 520px) holds a 4:3 `figure.hero-photo` and the existing `.ready-panel`, pulled up over the photo's lower edge (`margin: -88px 0 0 -26px`, 86% wide; `-60px 0 0 0`, 94% wide under 600px).
- **`.section-photo`:** a 4:3 framed photo (`--radius-lg`, `--border-light`, `--shadow-subtle`, max 520px) for story or band columns; the AI page uses it under the "Why Sites by Sara is a smart choice" headline.
- **Snapshots:** the screenshots and full-page previews are snapshots (2026-11-18). Time-dependent badges such as the barbershop's "Open now until 6 PM today" are painted out of the image, so nothing stale shows; re-run the script when a client changes their site, because the hover preview scrolls through the client's current prices and hours.
- **Image kinds and sizes:** `people-*.webp` (Pexels, cropped 4:3, 1200x900, 40-140 KB), `client-*.webp` (real site screenshot in the same browser frame on the soft blue-to-peach background, 1200x900), `site-preview-*.webp` (full page, 720px wide). Source, photographer and alt text for each file are listed in `IMAGE-UPLOAD-LIST-2026-11.md`.

### 5.48 Web Presence Assessment Page (`web-presence-assessment.html`, `/web-presence-assessment/`, 2026-11-20)
WordPress page name "Web Presence Assessment", slug `web-presence-assessment` (it was `business-assessment` for a day; the tool itself stays on the `business-assessment` subdomain). It is the landing screen of the assessment tool that lives on `https://business-assessment.sitesbysara.com/`, rebuilt as a normal site page (site header and footer, standard title banner) so it can sit under Resources > Web Presence Assessment. Not a service page, so `SERVICE-PAGE-GUIDELINES.md` and the checker do not apply; the copy is the live tool page's own copy, kept word for word.

- **Structure (redesigned 2026-11-20 to match the Order Online page, 5.49):** the standard title banner (H1 "Web Presence Assessment", about 212px) with ONE white card pulled up over its lower edge (`.wpa-section` `margin-top: calc(var(--overlap) * -1)`, 30-52px, 28px radius, deep soft shadow). `.wpa-page` is a flex column whose `min-height` is the window height minus whatever sits above it (a small inline script sets it on load and resize; `calc(100vh - 88px)` is the no-script fallback), background `--bg-light`; the card is capped at 700px tall and shares spare height out with `justify-content: space-evenly`. A `(max-height: 780px) and (min-width: 821px)` block tightens type, padding and tile gaps on short desktop windows (the headline drops to one line). No pill (the banner says it already). Three groups: `.wpa-intro` (headline H2 `.wpa-title` with "Free" as `.wpa-free`, brand-gradient text with a pink underline and a `forced-colors` fallback; blue sub line `.wpa-sub`; paragraph `.wpa-lead`), `.wpa-panel`, and `.wpa-start` (button and note). No trust strip, FAQ or closing banner.
- **Fit (measured with a simulated 88px site header):** no scroll at 1920x1080, 1440x900, 1536x730, 1024x768 and 768x1024; about 50px at 1366x650 and 100px at 1280x600; a phone scrolls (about 1285px tall, tiles stack).
- **Removed from the tool's own page on the client's instruction (screenshot with scribbles, 2026-11-20):** the green "Truly free. No sign-up..." note, the left-hand radar-chart preview, and the "Actionable recommendations..." line under the panel. The six-row "Where to focus first" list stays. The tool page's small "Sample report · Example data" label was kept (on the panel's head row) because the rows are invented example results and must say so.
- **Example panel (`.wpa-panel`):** dashed pale-blue box with a head row (`h3.wpa-panel-title` "Where to focus first" left, the white pill `.wpa-panel-label` "Sample report · Example data" right), then `ul.wpa-grid`, a 12-column grid of six `.wpa-tile`s: the two "Needs attention" tiles are featured (`.is-feature`, span 6, pink-tinted `#FFF7F7` with a `#F3CBCB` border, name and status on one row, the "Next step" line, then the bar) and the other four are compact (span 3, white, name, status, bar; "Strong" is green). Under 820px the compact tiles go two per row and the featured ones full width. Status is always text plus an inline-SVG icon (red triangle "Needs attention", half-filled orange circle "On track", green check circle "Strong"), never colour alone; the bar is decorative (`aria-hidden`, a three-zone pale track with a red 1/3, orange 2/3 or green full `.wpa-fill`). The row order and wording are the live tool page's.
- **Button:** "Let's Do This →" (`.btn.btn-primary`, full width under 600px) links to `https://business-assessment.sitesbysara.com/` in a new tab (`rel="noopener noreferrer"`, `aria-label` adds "(opens in a new tab)").
- **SEO (set in the SEO plugin):** title `Web Presence Assessment | Sites by Sara`; meta description `A free, few-minute check on your website, hosting, SEO, marketing, branding, and systems, with clear next steps for your business. No sign-up required.` (151 characters). `WebPage` JSON-LD in the file (same pattern as the partner page).
- Linked from the header as Resources > "Web Presence Assessment" (section 5.12, 2026-11-20).

---

### 5.49 Order Online Landing Page (`order-online.html`, `/order-online/`, 2026-11-20)
A short landing page in front of the order form at `https://order.sitesbysara.com/` (a proposal configurator in three steps: Services, Timing & Review, Your Info; its own title is "Configure a Proposal"). The client asked for the page and the button link but gave no name, slug or copy, so the name "Order Online" and slug `order-online` are a default (`/order/`, `/order-now/` and `/place-an-order/` were 404 on 2026-11-20 and could be used instead; rename the file, the `page-sync` line and this section together). All copy is taken from what the order form itself says, with nothing added: no prices, no timing or turnaround claims, no list of services.

- **Shell (redesigned 2026-11-20 after the client said the first version "does not look so nice" and asked for it to stay inside the first display):** the standard title banner (H1 "Order Online", about 212px), with ONE white card pulled up over the banner's lower edge (`.order-section` has `margin-top: calc(var(--overlap) * -1)`, `--overlap` = 30-52px, `z-index: 2`; the card has a 28px radius and a deep soft shadow so the overlap reads as intentional). `.order-page` is the flex column whose `min-height` is the window height minus whatever sits above it (a small inline script sets it on load and resize, `calc(100vh - 88px)` is the no-script fallback) and the page background is `--bg-light`. The card is capped at 680px tall, takes the height left and shares it out with `justify-content: space-evenly`; padding and tile padding scale with window height (`vh` clamps) so short laptop windows get a tighter card.
- **Groups:** no pill any more (the banner already says what the page is). `.order-intro`: H2 "Tell us what you need, and we'll scope it out together." with the second half in brand-gradient text (`.order-accent`, `forced-colors` fallback) and the sub line "Websites, hosting, marketing, design and more, all in one place." Then `ol.order-steps`: three `.order-step` tiles in a row joined by chevron connectors (`::after`, a rotated border), each with a 44px gradient icon tile (inline-SVG: grid with a check for Services, calendar with a check for Timing & Review, person for Your Info), an uppercase "Step n" label and the title on one line, then one line of copy taken from the order form (Services "Select everything you're interested in. Choose as many as you like.", Timing & Review "Share your timing and review what you picked.", Your Info "Tell us about you, and we'll scope it out together."); tiles lift 3px on hover (off under `prefers-reduced-motion` and on touch widths). Under 820px the tiles stack and the chevrons go. Last, `.order-start`: the button "Start Your Order →" (`target="_blank"`, `rel="noopener noreferrer"`, `aria-label` adds "(opens in a new tab)") and the note "The order form opens in a new tab."
- **Fit (measured with a simulated 88px site header):** no scroll at 1920x1080, 1440x900, 1536x730, 1366x650, 1024x768 and 768x1024; about 35px of scroll at 1280x600; a phone scrolls about 120px (tiles stack).
- **SEO (set in the SEO plugin):** title `Order Online | Sites by Sara`; meta description `Choose the websites, hosting, marketing and design services you need, share your timing and details, and we'll scope it out together. Start your order online.` (158 characters). `WebPage` JSON-LD in the file. Linked from the header as Resources > "Order Online" (third item, after Pre-Consultation Questions); not in the footer.

---

### 5.50 Book a Free Consultation Landing Page (`book-a-free-consultation.html`, 2026-11-20)
The page used to be a Google Calendar booking widget under a banner. It is now a step-by-step landing page; the contact pills and trust ribbon below it were kept as they were.

- **Removed:** the Google Calendar Appointment Scheduling iframe, its card, and the SMS opt-in disclaimer that sat under it (that text was about the calendar's phone field; bring it back, or put it in the questions app, if a form that collects phone numbers returns). The banner is the standard H1-only banner "Book a Free Consultation" (it said "15-Minute" and carried a 15-minute subtitle). The trust pill now reads "Free 3-Minute Consultation" and the step 2 chip and paragraph say 3 minutes (the client's 2026-11-23 revision changed "30 minutes" to "3 minutes" on this page only; it said 30 before, and `faq.html` still says 30); `contact-us.html` still says 15-Minute and was not touched.
- **Shell:** the same fill-the-window pattern as 5.48 and 5.49, but only the top of the page fills the screen: `.consult-page` (banner plus `.consult-hero`, `min-height` = window height minus what sits above it, set by a small inline script; `calc(100vh - 88px)` fallback) and then the contact pills and trust ribbon follow below the fold. `.consult-card` (white, max 880px wide and 740px tall) shares spare height between its two groups.
- **Content (client copy, verbatim apart from where it is split):** card headline H2 "Thank you for reaching out to Sites by Sara." (the opening sentence of the client's last paragraph), then `ol.consult-steps`, a numbered path with a connecting gradient line (`.consult-step`, gradient numeral `.consult-step-num`, tile `.consult-step-body`). Step 1 "Quick questions?" (tinted tile): the client's FAQ-or-call paragraph, buttons "Visit Our FAQ" (`/faq/`) and "All Services" (`/all-services/`; it was a "Call (385) 355-5351" button until 2026-11-20), both `.btn-outline`. The client copy still says "or to call us directly"; the phone number stays in the contact box below the hero. Step 2 (`.is-main`: white tile with a brand-gradient edge and floating shadow, so it reads as the main path) titled "If you're ready to really do this ..." with the chip "3 Min." (`.consult-chip`), the client's pre-consultation discovery assessment paragraph, and the primary button "Start the Pre-Consultation Questions →" which opens the pre-consultation questions app at `https://pre-consultation-assessment.sitesbysara.com/` in a new tab (`rel="noopener noreferrer"`, `aria-label` adds "(opens in a new tab)"; it was `#` until the app existed).
- **Open items:** no FAQ page exists on the live site yet (`/faq/`, `/faqs/` and `/frequently-asked-questions/` were 404 on 2026-11-20), so the FAQ button needs the real URL; the questions-app button points at `pre-consultation-assessment.sitesbysara.com`, which has to be live before this page is.
- **Height:** banner plus card is about 740px on desktop: it fills a 900px window (with the site header) exactly, scrolls about 90px on a 768px laptop and about 370px on a phone (steps stack, buttons go full width).
- **Contact pills (2026-11-23):** the two links under "Connect With Google My Business" (Murray, UT and Colorado Springs, CO, both Google Maps short links) were removed at the client's request, along with their CSS. The pill's sentence "Serving clients across two states — read reviews or get directions to either office." was reworded to "Serving clients across two states. Search for Sites by Sara on Google to read reviews or get directions to either office." so it no longer promises links on the page (the pill's title still reads "Connect With Google My Business").

---

### 5.51 FAQ Page (`faq.html`, `/faq/`, 2026-11-20)
A site-wide FAQ, linked from step 1 of the consultation page (5.50). Not a service page, so the service-page checker does not apply. Slug `faq`, page name "Frequently Asked Questions".

- **Content rule:** every answer that already existed on a service page is reused word for word (of the 49 questions, 41 are reused unchanged, 1 is reused with a reworded question (the Simple Site Hosting domain answer), and 7 are new, all in "Getting Started"). The new answers only restate facts that are already on the site (Utah agency since 2007, offices in Murray UT and Colorado Springs CO, clients nationwide, free 30-minute consultation after the pre-consultation questions, Order Online scopes services together, set plans are shown on service pages and in the order form). No prices, turnaround times, guarantees or legal statements were added; the two long or legal-sounding answers (merchant fee pass-through, GoHighLevel billing blocks) were left out on purpose. Before adding or changing an answer, check it against the service page it came from (`faq_all.json` was built from each page's FAQPage JSON-LD); when a service page's FAQ changes, update the same answer here.
- **Groups (9, in this order):** Getting Started, Websites, Online Stores & Payments, Hosting Care & Security, Marketing & Visibility, Design Content & Email, Business Systems & Apps, AI-Built Websites, Support. Each has an inline-SVG icon, a one-line description and 3-7 questions.
- **Layout:** standard banner (H1 "Frequently Asked Questions"), a centred header (eyebrow, H2 "Find your answer fast.", lead), then `.faq-layout`: a vertical tablist `.faq-tabs` on the left (sticky, white card, the selected tab is a brand-gradient pill) and `.faq-panels` on the right, one panel at a time (`role="tabpanel"`, inactive ones `hidden`), each with an `h3`, a description and the standard `.faq-wrap` / `<details class="faq-item">` accordion copied from `local-seo-services.html`. Under 900px the tab list becomes a horizontally scrolling pill row above the panel. Last, `.faq-help` (peach card): "Did not find your answer?" with Call (385) 355-5351 and Book a Free Consultation.
- **Behaviour:** the tabs use roving tabindex with Arrow keys, Home and End; `/faq/#hosting` (a topic slug) opens that topic. Progressive enhancement: without JavaScript all nine topics are listed one under the other (the `.is-ready` class is added by the script).
- **SEO:** `FAQPage` JSON-LD built from the same list as the visible questions (HTML in answers stripped to text) plus `WebPage`. Title `Frequently Asked Questions | Sites by Sara`; meta description `Answers to common questions about our websites, online stores, hosting and care, marketing, design, email, and support. Find what you need fast.` (144 characters, a little under the 150-160 target; extend it in the SEO plugin if you like).
- **Linked from:** the consultation page (5.50) and the header, Resources > "Frequently Asked Questions" (fourth item, after Order Online; desktop and mobile). **Not done:** the footer, the HTML sitemap and the header search index (`PAGES` in `header.html`) have no entry for it yet.

---

### 5.52 Responsive Buttons and Single-Column Grids (2026-11-20)
Fixed after a screenshot showed "Start the Pre-Consultation Questions" running out of its card on a very narrow screen. Applies to every page file.

- **`.btn` (and `.home-btn` on the home page) wraps.** The old rule had `white-space: nowrap`, so a long label could never shrink. Every page's `.btn` rule now has `white-space: normal; max-width: 100%; text-align: center;`. Wide screens look the same, because a button is still as wide as its text and only wraps when its container is narrower.
- **`border-radius: 28px` instead of the 9999px pill** on `.btn` / `.home-btn`. A single-line button is about 52px tall, so 28px is still a full pill, but a button that wraps onto several lines now stays a rounded rectangle instead of turning into an oval.
- **Header:** `.custom-btn` keeps `nowrap` (it has to stay on one line in the desktop header row); the buttons in the mobile menu panel (`.custom-offcanvas-actions .custom-btn`) wrap and use a 24px radius.
- **Single-column grids use `minmax(0, 1fr)`**, never plain `1fr`. A plain `1fr` track cannot get narrower than its content's minimum width, so one long unbreakable string in a hero column made the whole column (and its buttons) wider than the phone (WooCommerce, Shopify and Email Setup pages at 320px). Every `grid-template-columns: 1fr;` in the pages was changed; use the `minmax` form in new CSS.
- **`single-post.html`:** a `flex-wrap: wrap` column sidebar sized itself to its widest widget; the 640px rule now sets `flex-wrap: nowrap`.
- **Check:** at 240px and 320px wide no `.btn` text overflows its box or leaves the window on any page, and only `single-post.html` had page-level horizontal overflow at 320px (fixed). The consultation page puts each step's number above its tile under 420px so the text keeps the full width.

---

### 5.53 404 Page Template (`404.html`, 2026-11-20)
The page WordPress shows when a URL does not exist. It is a template, not a page with a slug: the site already has an Elementor "Error 404" template (#18664) with the "404 Page" condition, so open that one in Theme Builder and paste `404.html` into an HTML widget in it; leave its conditions alone (a second template with the same condition is refused: "you already applied Elementor Error 404 #18664 with the same condition"). The file itself contains no condition of any kind: it is plain HTML, CSS and one small script. WordPress still answers with a real 404 status, and the SEO plugin keeps 404s out of the index, so do not add a `noindex` tag or `WebPage` JSON-LD to the file. Browser title (SEO plugin): `Page Not Found | Sites by Sara`; no meta description is needed.

- **Shell:** the same fill-the-window pattern as 5.48 and 5.49: the standard banner (H1 "Page Not Found") with ONE white card pulled up over its lower edge (`.nf-page`, `.nf-section`, `.nf-card`, max 900px wide and 700px tall, `space-evenly` between groups), and the inline script that sets the page's `min-height` to the window height minus whatever sits above it (`calc(100vh - 88px)` is the no-script fallback).
- **Groups, top to bottom:** (1) `.nf-art` "4 [compass] 4", decorative (`aria-hidden`): the middle zero is an inline-SVG compass whose needle slowly swings (`nf-swing`, off under `prefers-reduced-motion`, where it rests at an angle); each digit shows one half of the brand gradient (`background-size: 200%`, positions 0% and 100%) so the two fours read as one sweep, with a `forced-colors` fallback. (2) `.nf-intro`: H2 "Looks like this page took a wrong turn." (second half in gradient text), one sentence ("The link may be old, or the address may have a typo. Try a search, or head to one of these pages."), and `.nf-url` "You tried /the-address", filled in by the script from `location.pathname + search` with `textContent` only (nothing in the URL is ever parsed as markup; long addresses ellipsize; it stays hidden if the path is just `/`, and on anything that is not an http(s) address, so a preview opened from a file or a `data:` URL does not print the whole page source there). (3) `.nf-search`: a native WordPress search form (`role="search"`, `GET /` with `name="s"`, the same `/?s=` results page the header search uses), one pill with a round gradient submit button inside it, a screen-reader label, focus ring on the pill. (4) `nav.nf-links`: four tiles (All Services `/all-services/`, Our Portfolio `/our-portfolio/`, FAQ `/faq/`, Contact Us `/contact-us/`) with a gradient icon, title and one short line; they lift 3px on hover. (5) `.nf-cta`: "Back to Home" (primary, `/`) and "Book a Free Consultation" (outline, `/book-a-free-consultation/`).
- **Copy rule:** nothing about what moved or why (nobody knows), no prices, no promises. The links are the five pages visitors most often want; if one of those URLs changes, change it here too.
- **Fit (measured with a simulated 88px site header):** no scroll at 1920x1080, 1440x900, 1536x730, 1366x650, 1024x768 and 768x1024; about 18px at 1280x600 (short windows hide the tile captions and the "You tried" line, and shrink the 404); a phone scrolls about 220px (tiles stack to one column under 420px, buttons go full width). No horizontal overflow at 320px, including with a very long address in the "You tried" line.

### 5.54 Apps and Cybersecurity Split (2026-11-24)
Client request: "Custom Apps & Cybersecurity" was one page, so cybersecurity and email backup had no page of its own. It is now two.

- **`custom-web-mobile-apps.html`** (live `/custom-web-mobile-apps/`, renamed from `custom-apps-cybersecurity.html`): apps only. One pricing card (`ids="73"`, no `popular`), 2 story rows (web app, mobile app), FAQ of 5 (two new answers, on connecting tools and on support after launch, taken from the page's own "Integrations" and "Handoff & Support" steps). The H1 is unchanged ("Custom Web & Mobile App Development"); the menu, search and pricing labels now say "Custom Web & Mobile Apps".
- **`cybersecurity-email-backup.html`** (live `/cybersecurity-email-backup/`, new): standard service-page order. Three cards (`ids="21,130-1,131" variants="dropdown"`, `popular="21"` removed 2026-12-08: "Up to 3 Accounts", "1 Account Only", "Additional Account"; they share the `dev_other` category with other items, so `ids=` stays). Scope grid "What It Covers" with 4 cards (email monitoring, backup and recovery, extra accounts, free Cyber Score Card), 2 story rows (the Cyber Score Card with the Advantage IT line and the `[sg_popup id="14928"]` button, both moved over from the apps page (rebuilt on 2026-12-07, see 5.57: the SG Popup is gone from the page); protected and recoverable email), FAQ of 5, related links to Email Setup & Migration and Website Care. The copy uses only what the live cards and the old cybersecurity band said (monitoring for email accounts, backup and recovery, the free Cyber Score Card, the Advantage IT partnership); nothing else was added.
- **Images:** the hero is `people-woman-coding-monitors.webp` (also on the WordPress Maintenance Bundle page; swap it when the client picks a photo of its own). The story rows use `cyber-score-card-1.webp` (new on a page, check that it is in the media library under 2026/09) and `cyber-security-hero-1.webp` (moved from the apps page).
- **Links changed:** the header (desktop and mobile menu: "Custom Web & Mobile Apps"; "Cybersecurity & Email Backup" now points to the new page instead of `/custom-web-mobile-apps/#pricing`; the search entry too), the home page "Cybersecurity Services" card, the related link on `email-setup-migration.html`, `all-services.html` (apps card reworded, new Cybersecurity & Email Backup card), `pricing.html` (the combined accordion is now two, and the Security & Email cross-reference card is gone), `wp-snippets/sbs-sitemap.php`, and `redirection-import-merged.csv` (`/cybersecurity-packages/` now points at the new page; the live Redirection plugin entry has to be changed by hand).
- **Checker:** `scripts/check_service_page.py` accepted only plain `1fr` for the phone scope grid, which 5.52 had replaced with `minmax(0, 1fr)`, so it reported an error on several service pages. It now accepts both.

### 5.55 Black Friday - Cyber Monday Promo (2026-11-25, removed 2026-12-08)
**Status: removed.** The sale ran Fri Nov 27, 12:00 AM to Mon Nov 30, 11:59 PM Mountain Standard Time. On 2026-12-07 the header announcement bar and the home hero slide were taken out (`header.html` went back to its pre-promo state) and on 2026-12-08 `black-friday.html` was deleted. A repo-wide search (every file type, for "black friday", "cyber monday", `black-friday`, `black_friday`, the `bf-` and `home-bf` prefixes and the bar's class and storage key) finds nothing in `header.html`, `home-body.html`, `footer.html`, any page or any script. The only leftover is `emails/black-friday-2026.html`, the sent campaign email, which still links to the old address. The live `/black-friday/` page has to be unpublished or redirected in WordPress by hand. The old page, bar and slide are in git history (commits `cdb8228` to `f1cb2d1`). Four pieces were reusable and the December promo (5.56) is built on them, so they are kept here:

- **Countdown (page hero and home slide; the December promo dropped it on 2026-12-08, so this is the recipe and the code is in git history if one is wanted again):** three phases off two dates, `data-start` and `data-end` (on the page root and on the home slide; edit them there only). Before the start the label reads "Sale starts in" and counts to the start; from then it reads "Sale ends in" and counts to the end (`data-end` is 23:59:59, the last second of 11:59 PM); after that it reads "Sale ended" and the tiles show 00 00 00 00, dimmed (`.is-before`, `.is-live`, `.is-over` on the countdown). Four glass tiles (days, hours, minutes, seconds) with a flip-clock hinge line and a small tick animation each time a number changes. The tiles stay `visibility: hidden` until the script has filled them (no `00:00:00:00` flash, no layout shift). In the last 24 hours they get a coral border and glow (`.is-urgent`). The ticks are `setTimeout`s aligned to the next whole second and recomputed from `Date.now()` each time, so they do not drift; they are recomputed straight away when a hidden tab comes back. Screen readers get a `role="timer"` with one sentence that the script swaps per phase; the tiles are `aria-hidden`. Under 600px the tiles become a 4-column grid with no colons. `prefers-reduced-motion` stops the pulse and the tick animation. Test it with a controlled clock (Playwright `page.clock.install` with a timezone-aware datetime, not a number: a number is read as seconds): the day before, the start boundary flipping by itself, the last day, the end boundary, and opening the page afterwards.
- **Home hero slider:** two slides, slide 1 the promo and slide 2 the normal hero; a dark layer fades in behind the dot grid and shapes while slide 1 shows. On screens wider than 900px the slides share one grid cell (the hero never changes height) and cross-fade, auto-rotating every 9 seconds; it pauses on hover, keyboard focus, the pause button, a hidden tab, a hero scrolled out of view and `prefers-reduced-motion`. At 900px and below only one slide exists at a time (`display: none` for the other), with dots, arrows and swipe, no auto-rotation, and a `resize` event after each change so the dot canvas redraws. Inactive slides are `inert` and `aria-hidden`. The H1 stays in slide 2, so it is always in the page. An inline script right after the controls removes the promo slide and the controls before the first paint once the end date has passed. The machinery is generic (`promo` naming) and now carries the December slide (5.56).
- **Order-site cards in a promo panel:** the offer cards were the order system's own category (`black_friday`, ids 46154 to 46158), shown with one pricing shortcode in a white panel. Two columns need a page rule, because the plugin renders the cards inline and the order system's stylesheet is 4 columns above 1024px (the same rule as `.pricing-outer-container .pc-grid` on the service pages). Per-card pictures were matched by service id from the Order Now link (`:has(.pc-btn[href*="service=<id>"])`), never by position, so reordering cards on the order site cannot swap them.
- **Shortcode text only once:** never write the shortcode's text anywhere else in the file, not even in a CSS or HTML comment. WordPress runs shortcodes found inside `<style>` text, so a mention in a CSS comment is replaced by the cards' own `<style>` and breaks the page CSS after it.

### 5.56 December Deals Promo (2026-12-07)
Client request: a December Deals landing page (`december-deals.html`, live `/december-deals/`) and a slide for the home hero, built like the Black Friday ones (5.55; that promo has since been removed and its page deleted). The deals run Thu Dec 10, 12:00 AM to Thu Dec 31, 11:59 PM Mountain Standard Time (`data-end="2026-12-31T23:59:59-07:00"` on `#ddPage` and on `#homeHeroPromoSlide`; edit it there only; `data-start` went away with the countdown on 2026-12-08). There is **no announcement bar** for December (not requested). The only link to the page is the home slide, which removes itself after `data-end`; keep the page out of the header, the sitemap and `all-services.html`.

- **Content source:** two client mockups (the page and the slide, 2026-12-07). The words are the client's: the hero lead, "Deals for Dec 10-31" and its tax-advisor line, the Free Website Health Audit panel, the closing "Nearly 20 years of helping businesses get found" copy, the slide title and sentence. Changes from the mockups: **no emoji** (the mockups used a gift, globe, stethoscope, pin and others; design.md 2.2 forbids emoji, so every one became an inline SVG or was dropped, and the slide button arrow is an SVG, not a character); the mockup's white slide button is the brand-gradient primary plus the light outline button, like the other slides; the terms strip at the bottom ("Every service ordered is subject to...", "Prices are subject to change", the copyright line, which also said 2025) is **not** on the page, because Sara had the same strip removed from the Black Friday page; its Master Service Agreement sentence sits in step 2 of "How the deals work" like on that page. The FAQ, the three steps and the "at a glance" card only restate the client's facts (dates, free audit, 365 days, 100% transferable, tax-advisor line) and mention no price or card count, so they cannot go stale when the cards change.
- **Look:** a winter indigo, not the Black Friday black. `--dd-night: #161B47` (built between `--navy-dark` and `--brand-blue`) with an ice-blue glow top left, brand blue top right and an ember (peach to coral) glow bottom right, the usual masked dot grid, glass lines `rgba(255,255,255,.16)`, and `--dd-accent` (peach to coral) for the gradient words. Buttons stay the brand gradient. No eyebrow pill above the H1 (removed 2026-12-07; the date sits in the first gift chip instead). A drawn gift (brand-gradient box, peach ribbon and bow, four twinkling stars, two chips "December 10-31, 2026" and "$125 value") instead of the price tag; the gift sways, the stars twinkle, both stop under `prefers-reduced-motion`.
- **Structure:** hero (H1 "Give the Gift of Web Wellness" with the last two words in the accent gradient, lead, two buttons, gift stage) -> `#deals` (eyebrow, H2, lead, the **free-gift panel**, the cards) -> dark "How the deals work" band (3 steps) -> FAQ of 5 (also the FAQPage JSON-LD, both written by hand and checked identical by script) -> dark closing banner with the "deals at a glance" card (the page ends there).
- **Free Website Health Audit panel (`.dd-audit`):** ours, not an order-site card. A warm "gift tag": brand peach gradient, a dashed coral edge, a coral-to-pink ribbon stripe on the left, a gradient gift icon, the green "Free gift with every purchase - $125 value" tag and the four checks as icon cards (speed, security, search, NAP). It stays when the real cards arrive, unless the order system gets a card for it.
- **No countdown (removed 2026-12-08, client request):** the page hero and the home slide used to carry the three-phase countdown from 5.55 ("Deals start in", "Deals end in", "Deals ended"). Both are gone: the markup, the `.dd-count-*` and `.home-dec-count-*` CSS (including the pulse and tick keyframes and the `sr-only` helpers), the `data-start` attributes and the home countdown script. What stayed: the **ended state** on `december-deals.html`. After `data-end` (Thu Dec 31, 11:59 PM MST) the small script left at the end of the file adds `.is-ended` to `#ddPage`, which hides the cards and the free-gift panel, and shows the "These deals have ended" notice; it checks again every 30 seconds and when a hidden tab comes back, so a page left open flips by itself. The home slide still removes itself before the first paint once `data-end` has passed (the separate inline script next to the slider controls). Wording is "Deals", not "Sale", because the client's copy says "December deals".
- **Pricing cards (the order system's, since 2026-12-07).** `.dd-pricing` holds the shortcode for category `december_deals` (the pricing plugin renders it inline, like on the service pages; ids 46159 Google Business Profile Launch, 46160 Site Essentials + Search Visibility Bundle, 46161 Social Media Setup, 46162 Follow-Up Without the Fuss). Prices, texts, "x OFF + $125 BONUS VALUE" pills and Order Now links (`configure?service=<id>`) come from the order system, so edit, add or reorder cards there, not on the page. The page's own rules are all scoped to `.dd-pricing` and one step more specific than the plugin's stylesheet: 2 columns (1 under 701px), `.pc-wrap` padding removed, every Order Now gets the brand gradient as a left-aligned pill (the plugin only gives the gradient to a "popular" card, which this page does not use, so the shortcode has no `popular` or `title`), `.pc-card::after` plus `order: 9` and `margin-top: auto` pin the button to the bottom of the stacked cards. **Per-card styling is matched by service id** from the Order Now link (`:has(.pc-btn[href*="service=<id>"])`, the trick first used on the Black Friday page, 5.55): the plugin's cards have no icons, so each of the four gets a 36px blue-tint square with a line icon drawn as a `::before` background (percent-encoded SVG data URI: map pin, briefcase, share, mail), and 46159 and 46160 (the long lists) run the full width, laid out sideways from 901px (promo, title, price, button on the left, the included list on the right, a 2-column grid with the `::after` spacer switched off), stacked normally at 701 to 900px. 46161 and 46162 sit side by side (equal height) and stack on phones. A browser without `:has()` shows plain 2 by 2 cards with no icons. A new card on the order site shows up by itself as a plain card (no icon, half width); to give it an icon or a wide layout add its id to those selectors. The shortcode text must stay in the file exactly once, outside any comment (check with `grep -c sbs_pricing_cards december-deals.html`). `python scripts/audit_pricing_cards.py` reports the page OK. The mockup's card notes ("Google controls verification timing...", "Setup is $1,350 ... Months 2 and 3 are $850", "*Must have Google Search Console (GSC) setup", "Already have these in place?...", "Covers one straightforward automation...") and the longer bullet wording are not on the order system's cards and so are not on the page; if the client wants them back they have to go into the order-site card text.
- **Home hero slide (`home-body.html`):** the slider machinery from 5.55 was kept and made generic (`#homeHeroPromoSlide`, `.home-hero-promo-bg`, `.is-promo`, one inline script that removes the promo slide before the first paint once `data-end` has passed, one slider script). Slide 1 is now December: eyebrow "December 10-31 - Holiday offers", H2 "The gift that keeps on giving" (last words in the accent gradient), the client's sentence, "See December Deals" (to `/december-deals/`, with an SVG arrow) and "Book a Free Consultation", and on the right the same gift drawing with its two chips (ids `hd*`, classes `home-dec-*`; hidden at 900px and below, where only text is shown). The promo background layer is the same winter indigo. The slide is shown from the moment the file is pasted (it does not wait for Dec 10 and removes itself after `data-end`). **Gradient words need room below the baseline (fixed 2026-12-08):** `.home-dec-accent` is `display: inline-block` with `background-clip: text`, and the gradient only paints inside the element's own box, so at the title's `line-height: 1.1` the tails of the g in "giving" were cut off; the span now has `padding-bottom: 0.16em` and `margin-bottom: -0.16em` (room for descenders, layout unchanged). Any new gradient-text span with a tight line-height needs the same pair. To run another promo later, keep the machinery and replace the slide markup, the `.home-dec-*` rules and the countdown script.
- **Festive layer and reel (2026-12-10, client request: a festive look and a vertical video).** The festive parts sit in one CSS block of `december-deals.html` ("FESTIVE LAYER", just before the responsive rules) so the 5.56 base design above stays readable: three tiled falling-snow layers (`.dd-snow` in the hero, the "How the deals work" band and the closing banner; each layer slides exactly one tile, so the loop is seamless at any height), a string of coloured lights along the top of the hero and the closing banner (`.dd-lights`: a wire with unlit bulbs plus two layers that light alternate bulbs and fade against each other), snow hills under the hero (`.dd-drift`, it replaces the rounded bottom corners), a snowflake marker instead of the dot on every eyebrow (CSS mask; coral on light, ice blue on the dark bands), a faint snowflake pattern on the deals surface, a candy-stripe ribbon on the free-gift tag, and gold (`--dd-gold`: the step-number rings, the step top bars and the start of the gradient words). All of it is `aria-hidden`, no emoji, no new copy, and the snow, lights and pulse stop under `prefers-reduced-motion`. Text sits above the snow (`position: relative; z-index: 1` on the hero, band and banner content).
- **Reel (`#reel`, between the hero and `#deals`).** Copy on the left (eyebrow "December Deals Reel", H2 "Watch the December Deals", one line saying the video starts without sound and to click the speaker, a "See the December Deals" button) and the 9:16 video on the right in a gold-ringed phone frame with a glow, a dashed ring and three twinkling stars; it stacks under the copy at 960px and below. Video `https://sitesbysara.com/wp-content/uploads/2026/12/SBS-December-Deals-Reel-9x16-1.mp4`, poster `.../SBS-December-Deals-Thumbnail-9x16-1.jpg` (both in the WordPress media library, 2026/12). **Behaviour (the second script at the end of the file):** `muted loop playsinline preload="none"`; it plays when 35% of it is in view and pauses when it leaves, so the large file only loads when someone gets to it; a round speaker button (aria-label "Turn sound on" / "Turn sound off") with a "Click for sound" hint and a pulsing gold ring while the sound is off, and a play/pause button; a manual pause sticks until the visitor plays again (scrolling does not restart it); clicking the video also pauses and plays; with reduced motion the video does not start by itself (poster and play button); without JavaScript the native controls stay. After `data-end` the reel hides with the cards (`.dd-page.is-ended .dd-reel`), and the video pauses. **File size: the MP4 is about 64 MB**, which is heavy for a phone even with lazy start; compressing it (roughly 5 to 10 MB, H.264, 1080x1920) and swapping the file in the media library would help, and the URL is in two places (the `<source>` and the fallback link). Checked in the preview pane: desktop and 375px (no horizontal overflow, the reel's glow is clipped by `.dd-reel { overflow: hidden }`), muted autoplay in view, pause out of view, speaker toggle, manual pause sticking, the ended state hiding the reel, no console errors, `scripts/audit_pricing_cards.py` reports 0 to fix. Not tested: Safari/Firefox, iOS low-power mode (autoplay can be blocked there; the play button then shows).
- **Festive home slide (2026-12-10, "same event vibe in the hero slide, only the slide").** `home-body.html` got the page's festive look on the December slide only: a `.home-hero-promo-fx` layer (z-index 1, between the dot grid and the slides, `aria-hidden`) holding falling snow (`.home-snow`, three tiled layers that slide one tile), a string of coloured lights along the top (`.home-lights`) and a low snow line along the bottom (`.home-drift`, fill `--bg-light` so it meets the trust ribbon; kept short so the slider controls stay on the dark background). The layer is `opacity: 0; visibility: hidden` and fades in with `.home-hero-root.is-promo`, so slide 2 (the normal hero) is untouched; the promo-over script removes the layer too after `data-end`. The December slide also got the snowflake eyebrow marker (gold, `#homeHeroPromoSlide .home-hero-eyebrow-dot` only) and the gold start of the title gradient (`.home-dec-accent`). Same CSS technique and class names with a `home-` prefix as the page's `.dd-*` rules; stops under `prefers-reduced-motion`. To retire: delete the `.home-hero-promo-fx` markup and its CSS block ("December slide: festive layer") together with the rest of the promo. Checked in the preview pane at desktop and 375px: layer shows on slide 1, hidden on slide 2, no horizontal overflow, no console errors.
- **Retiring it after Dec 31:** the slide removes itself on load; later delete the December slide block and the `.home-dec-*` CSS in `home-body.html` (the section comment "HERO SLIDER + PROMO SLIDE" lists what to remove), and then delete `december-deals.html` too (the Black Friday page was deleted the same way on 2026-12-08), unless the client wants it kept unlinked.
- **Checked in headless Chrome (before the countdown was removed on 2026-12-08; after it, see the "No countdown" bullet):** page and slide countdown with a controlled clock (Dec 7 before, the start boundary flipping by itself, Dec 31 for the urgent style, the end boundary, and opening the page after the deals, where the cards are hidden and the notice shows); no horizontal overflow at 1440, 1280, 1024, 901, 900, 820, 600, 375 and 320; the hero is exactly as tall on the December slide as on the normal slide at 1440x900 (810px), 1280x720 (718px), 1024x768 and 901x800; the four real cards (endpoint markup inlined) at 1440, 1024, 820, 701, 700, 375 and 320: no overflow, every button a gradient pill aligned with the card padding, the two wide cards sideways with the list in the right half from 901px and 279/384px tall at 1440, the last two cards the same height with buttons level, one column under 701px, icons drawn on all four; the FAQ opens and its text equals the JSON-LD; no console errors; no emoji or arrow glyphs in the file. Not tested: Safari/Firefox, WordPress itself (the plugin's inline output was reproduced by inlining the endpoint's style and markup).

### 5.57 Cybersecurity Page Rebuild and Cyber Score Card Popup (2026-12-07)
Client request (ClickUp "FIX Cybersecurity page", Sara's document): the page had lost most of the original cybersecurity copy, and the free Cyber Score Card button opened an SG Popup (`[sg_popup id="14928"]`, a Forminator form) instead of a GHL form. `cybersecurity-email-backup.html` is rebuilt as a sales page from the document, and the popup now lives in the page with the GHL form. The document's second part (the partner payout notes and the Advantage IT reseller agreement) is internal and is not on the page; none of its figures may ever be.

- **Copy:** the document's words, nearly verbatim, fitted to the fixed section order. Banner sub "(Ongoing Protection for Your Brand, Email & Online Reputation)"; hero eyebrow "New Service Offering", H2 "Protect Your Website & Email With Our Cybersecurity Services", the "brand new cybersecurity service" lead, the three hero checks, primary button "Get My Free Cyber Score Card" (opens the popup) next to "View Pricing & Plans". **Left out on purpose (SERVICE-PAGE-GUIDELINES.md 2, Sara agreed 2026-12-07):** the price bullets (the document lists them twice), the "Simple, Flexible Pricing" block and the "No contract. Month-to-month. Cancel anytime." line. Pricing is only the three cards (`ids="21,130-1,131"`, unchanged; the document predates the $57 one-account card, which stays). The pricing H2 is the document's "Cybersecurity Service Pricing" with its sentence "This service layers proactive cybersecurity on top of your existing website and marketing services..." as the lead (the checker warns about "top"; accepted, it is the client's wording).
- **Scope grid "What You'll See in Your Cyber Score Card":** the document's three checks (Dark Web Exposure, Email & Domain Security, Immediate Risk-Reduction Steps) plus a fourth card, "Your Personalized Report" (ours, from "we'll send you a report"), because the grid must be 4 or 8 cards. Under it the **`.score-cta` band** (blue tint, rounded, shadow): "Most business owners are surprised by what these reports uncover." with the document's two sentences and a second Cyber Score Card button; it stacks under 821px.
- **Story rows (3):** "Powered by Our Partnership With Advantage IT Consulting" (the Advantage IT link goes to `advantageitconsulting.com`, image `cyber-score-card-1.webp`); "Why Invest in Cybersecurity for Your Online Presence?" (reversed, `cyber-security-hero-1.webp`, with the three "designed to" checks as `.story-checks` and the closing line); "Lock Your Digital Doors Before There's a Problem" (the three "you'll finally have" checks and the button "Start with a Free Cyber Score Card"; the visual is a **drawn illustration**, an inline SVG padlock inside a shield with email, approval and scan chips, `role="img"` with a description, `.story-image-card.is-art`, so no upload is needed). `.check-badge` (26px blue-tint circle with a check) is the shared bullet for `.hero-checks` and `.story-checks`. `h2` and story titles use `text-wrap: balance` so a heading never ends on one word.
- **FAQ (5):** What is a Cyber Score Card, what do I need to request one, what does the cybersecurity service cover, can I protect more than one email account, what happens to the information I submit. Built from one list in the build script, which also writes the FAQPage JSON-LD (checker: identical). Closing banner keeps "Ready to protect your business email?" with "Book a Free Consultation" and an outline "Get My Free Cyber Score Card" button; its "Helpful to have ready" card now asks for the website address.
- **Popup (`.csc-*`, markup and script at the end of the page file):** every button with `data-score-card-open` opens it (hero, score band, third story row, closing banner), and so does the address ending `#cyber-score-card` (usable from emails and other pages; closing removes the hash). A fixed overlay (navy, blur) with a 940px two-part modal: a brand-gradient side panel (same glow recipe as the page banner, eyebrow, "See how secure your business really is online.", the lead, three icon points, a faint shield) and a white panel holding the GHL form. Under 821px it is one column; under 601px the lead is hidden so the form shows sooner; the modal scrolls inside itself when the window is short. Behaviour: the script moves the overlay to the end of `<body>` (no Elementor wrapper with a transform can trap a fixed element), Escape / the close button / a click outside close it, focus goes to the close button and returns to the opener, Tab is kept between the close button and the form, the page scroll is locked with a compensated scrollbar gap, `prefers-reduced-motion` turns the transitions and the loading shimmer off, and a `<noscript>` line points to the consultation page.
- **GHL form (all of it lives in GHL):** form "Cyber Score Card Request", id `uCqzpOTmnyeKmz7ZOaxA`, inline layout, `profile.sitesbysara.com`. Fields: Full Name, Company/Business Name, Website Address, Email, Phone (all required); the submit button and the line "Your privacy matters to us. We will not sell your information." are inside the form, so the popup does not repeat them. Submissions are saved in GHL (Sites > Forms > Submissions) and the form's own Notifications tab (Email (To) = the cybersecurity@ address) is used instead of a workflow. No test submission was made from this repo (it would create a real contact and email), so confirm the first real one arrives. **Lazy loading:** the iframe in the page has `data-src` instead of `src`; the first time a button is hovered, focused, touched or clicked the script adds GHL's `form_embed.js` (with `data-no-optimize` and `data-no-defer`) and, once it has loaded, sets the iframe's `src`; the iframe fades in on `load` over a shimmer placeholder. The form's embed attributes are kept exactly as GHL gave them (the script resizes the iframe by `id`/`data-layout-iframe-id`; it sets the height itself, 638px at the 940px modal). Checked in the preview: no form script and no `src` before the first interaction; open, close (button, outside click, Escape), hash open, focus return and Tab loop all work; no console errors; no horizontal overflow at 1440, 1280, 1024, 820, 600, 375 and 320.
- **GHL Custom CSS (Sites > Forms > the form > Styles > Advanced > Custom CSS; same recipe as the newsletter form in 5.21):** without it the form still works but shows GHL's default card (white, shadow, padding) and a blue button inside our white panel. With it the form is flat, Manrope, pill inputs and the brand-gradient button, and about 32px shorter. It lives only in GHL, so the copy is kept here:

```css
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');
body, .form-control, .field-label, .button-element, .form-builder--item { font-family: 'Manrope', sans-serif !important; }
#_builder-form { background: transparent !important; box-shadow: none !important; border: 0 !important; padding: 0 !important; }
.field-label { font-weight: 600 !important; color: #1E2140 !important; }
.form-control { border: 1px solid #DCE2EE !important; border-radius: 999px !important; padding: 10px 18px !important; font-size: 0.95rem !important; color: #1E2140 !important; box-shadow: none !important; }
input[type="email"].form-control { padding-left: 38px !important; }
.form-control:focus { border-color: #3A539B !important; box-shadow: 0 0 0 3px #EEF2FA !important; outline: none !important; }
.button-element { background: linear-gradient(135deg, #0250c5 0%, #d43f8d 100%) !important; border: 0 !important; border-radius: 999px !important; color: #fff !important; font-weight: 700 !important; font-size: 0.95rem !important; letter-spacing: 0.02em; padding: 12px 20px !important; height: auto !important; box-shadow: 0 4px 16px rgba(2, 80, 197, 0.28) !important; }
.button-element:hover { background: linear-gradient(135deg, #0243a4 0%, #c0337d 100%) !important; }
```

- **Open items for the client / GHL:** the form label reads "Website Adress" (typo, fix in the GHL form builder); the live SG Popup 14928 and Forminator form 14532 are no longer used by this page (delete or keep, nothing links to them); "brand new" and "New Service Offering" are Sara's words and will go stale; the document's "proprietary offering" wording in the reseller draft versus the page naming Advantage IT is a Sara decision (the page names them, as the document does).

### 5.58 Pricing Moved to the Bottom of Every Service Page (2026-12-08)
Client request (emailed, with a screenshot of `wordpress-maintenance-bundle` showing the FAQ and the closing banner): "move the pricing WAY down, pricing needs to be at or near the bottom of the pages, above the newsletter opt-in, all of them, especially if you have a View Pricing link". All 23 service pages that have a pricing section now end **… FAQ → (Local presence) → Pricing → closing consultation banner**. The old order was banner, hero, trust strip, pricing, scope grid, story rows, FAQ, banner.

- **What moved:** only the whole `<section class="pricing-section" id="pricing">` block with its banner comment (header, the one `[sbs_pricing_cards ...]` shortcode, the related-links `.section-note`, and on the CRM page the `.crm-growth` panel). Nothing inside it changed, so the shortcodes, cards, copy, anchors, JSON-LD and CSS are untouched; the move was scripted with a nesting-aware section finder and checked line for line (the sorted non-blank lines of each file are identical before and after) and the shortcode still appears exactly once per page. `december-deals.html` and `pricing.html` are not service pages and were not touched.
- **Special structures:** `web-development.html` (`section-space#pricing` before `section-space-tight#consultation`), `merchant-processing-addon.html` (`pp-section` blocks, pricing now after its FAQ) and the four pages with a Local presence section (`design`, `google-meta-ads`, `seo-site-audits-analytics-services`, `web-development`: the local section stays after the FAQ and the pricing follows it).
- **Hero button:** "View Pricing & Plans" still points at `#pricing`; it now jumps to the bottom of the page. Left as it was on purpose (the client named the link).
- **Tooling:** `scripts/check_service_page.py` fails a page whose `#pricing` is not after `#faq` or has another `<section>` between it and `#consultation`; `scripts/page_build.py` `apply_standard` writes the new order, so a rebuilt page comes out right.
- **Copy:** no page said "pricing above" or "pricing below" anywhere (searched), so no text had to change. The only pointer is the generic "Compare the options below..." lead inside the pricing section, which is still true. The guideline's allowed-pointer example now reads "see the pricing below", and the checker's allowed phrases include it next to the old "the pricing above".

### 5.59 WooCommerce Hero: Scrollable Store Preview (`WordPress-e-commerce.html`, 2026-12-08)
Client request (emailed with a screenshot of the live page): show the scrolling for DT Cosas in the hero, "or at least show the Shop pages". The DT Cosas full-page screenshot already used on the portfolio (the tall featured image of the "DT Cosas" portfolio item, `/wp-content/uploads/2026/07/DT-Cosas.png`) is reused, so the client sees the same picture she approved there.

- **Markup:** the hero's `.hero-image-card` now carries `.is-browser` (width 100%, max 540px) and holds the browser frame from the sample cards (design.md 5.47): `.sample-chrome` (three grey dots and the URL pill "dtcosas.com", `aria-hidden`), then `.sample-viewport` (4:3, `overflow: hidden`, `container-type: size`) with one tall `<img class="sample-scroll">`. The picture is the portfolio's own file, `/wp-content/uploads/2026/07/DT-Cosas-scaled.png` (836 x 2560, the WordPress "scaled" size of `DT-Cosas.png`, 1.8 MB PNG), used by its live path, so nothing new has to be uploaded. Alt text: "Full-page preview of the DT Cosas online store, a WooCommerce site built by Sites by Sara". `width`/`height` are the real size, `fetchpriority="high"` because it is the hero picture. **Trade-off:** it is a 1.8 MB PNG (a WebP of it at quality 84 was 186 KB). It was kept as the client asked to reuse the portfolio picture; if the hero loads too slowly, convert it to WebP, upload it and change the `src`.
- **Behaviour:** on hover the picture slides up by `calc(-100% + 100cqh)` over 12 seconds (the whole page, home banner to footer) and eases back in 1.2 seconds on mouse-leave. The hero card's own lift (`translateY(-4px)`) is kept. `@supports (height: 1cqh)` guards it, so an old browser just shows the top of the page; under `(hover: none)` (phones, tablets) and `prefers-reduced-motion: reduce` nothing moves and the visitor sees the top of the store. There is no click target, so keyboard users get the static picture (the alt text describes it); the motion is decoration only.
- **CSS:** the five `.sample-*` rules (chrome, dots, URL, viewport, scroll) are copied into this page's own stylesheet under the hero rules, with the hover trigger on `.hero-image-card` instead of `.sample-card`. No JavaScript.
- **Upload:** none. The picture already exists in the media library (the portfolio uses it). `client-dt-cosas-home.webp` (the old static hero) is no longer used anywhere and does not need uploading.
- **Not touched:** the "Shop, cart & checkout pages that just work" story row still shows the static `client-this-is-the-place-products.webp` (the This Is The Place Gift Shop products page, `thisistheplacegiftshop.com/shop/`). The small blue round dots near the right edge of the portfolio screenshot are part of that source image and show in the scroll too (they also show on the portfolio card).

### 5.60 Custom Web & Mobile Apps: Quote-Only Page, No Pricing (`custom-web-mobile-apps.html`, 2026-12-08)
Client request: "Remove the pricing section - just have a Book a Consultation to discuss your web application requirements." The page now ends **... FAQ -> closing "Next Steps" banner** (then the newsletter opt-in); the pricing section and its one `[sbs_pricing_cards ids="73" ...]` shortcode are gone.

- **Changed on the page:** the hero keeps only the primary "Book a Free Consultation" button (the "View Pricing & Plans" outline button pointed at `#pricing`); both story-row links ("View pricing") became "Book a consultation" (to `/book-a-free-consultation/`); the closing banner paragraph now reads "Book a free consultation to discuss your web or mobile app requirements, and we'll help you choose the right platform and next steps" (heading, button and the "Helpful to have ready" card unchanged); the related-services `.section-note` (WordPress Website, Cybersecurity & Email Backup) moved from under the pricing cards to under the banner box, because the checker still requires related links near the bottom. The unused `.pricing-section`, `.pricing-outer-container` and pricing-card grid CSS were deleted (the leftover comment above `.scope-grid` now says "Scope grid").
- **Checker:** `scripts/check_service_page.py` has a `NO_PRICING_PAGES` table. For a page in it the usual pricing checks (one shortcode, hero "View Pricing & Plans" button, `#pricing` position) are skipped and replaced by the opposite: any shortcode, pricing iframe, `id="pricing"`, `href="#pricing"` or `pricing-section` is an error, and `#faq` must come before `#consultation`. `audit_pricing_cards.py` got a `HIDDEN_IDS` table (id 73 = this service's card): the "has cards no page shows" check skips those ids (an INFO line instead of a FIX) and fails if any page starts showing one, and the old `KEEP_IDS` entry for this page was dropped. Nothing else on the site linked to `/custom-web-mobile-apps/#pricing`.
- **`pricing.html` (same day, on the user's yes):** the `pp-custom-web-mobile-apps` accordion (`ids="73"`, with its "View full service page" link) was removed; the group above Amazon is now labelled "Marketplaces" instead of "Apps & Marketplaces", and the Build tile text reads "New websites, stores, static sites & marketplace setup." The order system's card (id 73) is unchanged.

### 5.61 Pricing Plugin Update: Tier Dropdowns and a Backend Popular Card (every pricing shortcode, 2026-12-08)
The user updated the pricing plugin on the site: a card whose service has several tiers can now be one card with a dropdown, and the popular card is set in the order system. Every `[sbs_pricing_cards ...]` in the repo was rewritten in one scripted pass (47 shortcodes in 24 files: 22 service pages, `december-deals.html`, and the 24 shortcodes of `pricing.html`; the quote-only custom apps page has none).

- **Shortcode shape:** `[sbs_pricing_cards category="<slug>" variants="dropdown" title="..."]`, or `ids="..."` instead of `category` on the cybersecurity page and in three `pricing.html` shortcodes. `variants="dropdown"` is added everywhere, `popular="..."` is removed everywhere, attribute order is `category`/`ids`, `variants`, `title`. Titles stay as the pages had them (the client's list shows the plugin's default labels such as "HTML Site"; our page-specific titles are kept), and `december-deals.html` and `pricing.html` still carry no `title`.
- **What changes on the page:** the endpoint (`/configure/pricing-cards?variants=dropdown&category=...`) folds tiers into one card with a `.pc-select` that swaps price, promo, "was" price, the included list and the Order Now link (all options are already in the HTML, so crawlers still read them). Card counts per category now match the client's list: WordPress 10, WooCommerce 3, Shopify 4, E-Commerce add-on 5, Hosting & Maintenance 2, Hosting & Domain 1, HTML 10, Website Care 7, SEO 12, Local SEO 4, Marketing 3, Google & Meta Ads 7, Social 2, Email Marketing 7, GHL 2, Walmart 1, Amazon 8, Design 10, Content 4, CRM 2, Email Setup 5, December Deals 4. The page layout rules did not need changes (the `.dd-pricing` per-id rules on the December Deals page still match: the service ids are unchanged).
- **Popular card = the order system's choice.** Each category now shows one "Most Popular" card without any attribute. It is not always the card the pages used to name: Amazon (page 96, backend 102.1), SEO (44, 43), Google & Meta Ads (75, 79), Graphic Design (34, 33), Marketing (61, 60), Hosting & Maintenance (19, 132-1; may be a variant of the same card). Categories whose shortcode never had `popular=` (Local SEO, E-Commerce add-on, Hosting & Domain, Website Care, December Deals) show the backend's pick too. In `ids=` mode only cards flagged in the order system get a badge: the cybersecurity cards (21, 130-1, 131) have none until one is flagged there. To change a badge, change it in the order system, never in the page (the "badge honesty" rule above still holds: the badge is the client's own data).
- **Tooling:** `check_service_page.py` errors on a shortcode without `variants="dropdown"` or with `popular=` and fetches categories with `variants=dropdown` for `--check-ids`; `audit_pricing_cards.py` enforces the same on every page (pricing.html included); `page_build.py` `pricing_shortcode()` writes the new shape; `dump_page.py` passes `variants` along; `preview_server.py` passes `variants` to the endpoint and now keeps the tier-dropdown `<script>` from the endpoint's output (without it the dropdown shows but does not change the card; the iframe height reporter is still dropped).
- **Checked in the preview:** the 22 service pages, December Deals and `pricing.html` all render their cards with no unexpanded shortcode and no console errors; the WordPress dropdown (10 tiers) swaps price, list and Order Now link, also inside a `pricing.html` accordion.

### 5.62 WordPress Websites Page Edits from the ClickUp Task (`web-development.html`, 2026-12-08)
ClickUp task "Edits: WordPress Websites page". Done in this round (item 4, the single-page mockup, was skipped on purpose; item 7 is the pricing dropdown, already live through the plugin update in 5.61):

- **Live slug is now `/wordpress-development/`** (the user set the redirect). Every link to the old `/custom-web-development/` was renamed in 28 root pages, `wp-snippets/sbs-sitemap.php` (Build group slug; **re-paste that snippet into WordPress**) and the 14 target values of `redirection-import-merged.csv` (the source `/services/web-design-development/custom-web-development/` is kept). Labels were not touched: menus and cards already said "WordPress Website".
- **Subtitle:** "(Tailored WordPress Solutions for Ambitious Brands)" now reads "(... for Your Business)". The task did not give the new wording, so this is an assumption to confirm.
- **Hero picture:** an animated GIF (`/wp-content/uploads/2026/11/client-creations-west-hero.gif`, 800 x 600, about 1.6 MB, 10 s loop) replaces the static homepage mockup. Scene order: the Creations West homepage (the old static image), then real captures of `creationswest.com/stock/` (all plans, Split-Level, Split-Level + Craftsman, then the square-feet range narrowed to 7 plans) in the same browser frame, with a cursor and click ring on each filter, cross-faded. It sits in a `<picture>`: `prefers-reduced-motion: reduce` gets the static `client-creations-west-home.webp`. Alt text describes the tour. `.hero-image-card picture` is `display: block; height: 100%` so the 4:3 card still fills. Built by a throwaway script from Playwright captures (not kept in the repo); upload the GIF with the other 2026-11 images (listed in `IMAGE-UPLOAD-LIST-2026-11.md`).
- **Hero button:** "View Pricing & Plans" (`#pricing`) became "View Our Portfolio" (`#portfolio`, the "Recent WordPress & Web Design Projects" section). Documented exception in the checker (`HERO_BUTTON_EXCEPTIONS`) and the guidelines (section 4, section 8).
- **Testimonials:** the WHAM / Peace of Mind quote (Karen Van Hoesen, Gilmer Arts) was removed from this page (it stays on the maintenance page and on `testimonials.html`). The slider now has 12 slides: Harry Keshet, Francine Platt and Wanis Salem (kept as they were) plus nine website-build quotes copied word for word from `testimonials.html` (Alireza L., Chris Hansen, Claire Groll, Hannah Anderson, Cherise R., Michael Jaffe, Staci Sprout, Adam McLachlan, Jacob Lambros) with the same avatars. Slide `aria-label`s read "n of 12", 12 dots, and a `max-width: 600px` rule shrinks the dots (8px, active 22px, gap 5px) so twelve fit between the arrows on a phone. The slider script counts dots, so it needed no change.
- **Local presence section removed:** the "Web Design for Utah and Colorado Businesses" section, its CSS block and the Utah/Colorado `areaServed` in the Service JSON-LD are gone; per the user it is not moved to the Contact page. The three other pages that have the section (`design`, `google-meta-ads`, `seo-site-audits-analytics-services`) are unchanged. Restoring it is one block of markup + CSS + five JSON-LD lines.
- **Unchanged:** pricing section and shortcode (`wordpress_website`, dropdown), FAQ, schema FAQ, labels.

### 5.63 Case Studies Section: Three SEO PDFs (`seo-site-audits-analytics-services.html` and `local-seo-services.html`, 2026-12-09)
ClickUp task "Add back the 3 SEO case studies to the SEO page": the case studies were dropped when the SEO page was redesigned. The old page (restored by the client at `/old-seo-page/`) had a "Proof That SEO Drives Business Outcomes" block with three picture links; the redesign had none. The Local SEO page (nice to have in the task) gets the same section. Both pages now read **story rows -> Case Studies -> FAQ -> (Local presence on the SEO page) -> Pricing -> closing banner**.

- **Section:** `<section class="case-studies-section" id="case-studies">` (checker-skipped class, guidelines section 2b), a standard `.section-header` (eyebrow "Real Client Results", H2 "SEO Case Studies" on the SEO page and "Local SEO Case Studies" on the Local page, one lead sentence each; the SEO lead is the old page's sentence "Clients report improvements in rankings, organic traffic, and measurable growth after implementing our strategies" plus a pointer to the PDFs) and `.case-grid`. The CSS is the same block on both pages (search "CASE STUDIES"), inserted before the FAQ rules.
- **Card (`article.case-card`):** a `.case-media` stage (soft blue-to-peach gradient, the cover image with `--radius-sm` and `--shadow-floating`, a small white "PDF" pill bottom right) and a `.case-body`: sector and place line (`.case-label`, coral caps), client name (`h3.case-title`), a two-sentence summary (`.case-text`), two `.case-stat` tiles (big blue number + small label), four `.case-tags` pills (Technical SEO, On-page content, Google Business Profile, Link building: the six-step strategy all three PDFs describe) and a `.btn.btn-outline.case-download` "Read the Case Study" with an arrow. The three cards are equal height (`align-items: stretch`; the button sits at the bottom with `margin-top: auto`).
- **One link per card:** the button is the only focusable link (`aria-label="Read the <client> case study (PDF, opens in a new tab)"`, `target="_blank" rel="noopener noreferrer"`); its `::after` stretches over the whole card, so the picture and the card are clickable too. The card lifts 4px, the border turns brand blue, the cover zooms 2.5% and the button turns peach on hover; keyboard focus draws a ring around the whole card (`:has(.case-download:focus-visible)`). `prefers-reduced-motion` removes the lift and zoom.
- **Layout:** 3 columns above 960px; 960px and below: one column (max 760px) with the image on the left (44%) and the text on the right; 640px and below: stacked. Images use `srcset` with the WordPress sizes that already exist for each upload (768, 1024, 1536 and the 2560 "scaled" file the client sent) and real `width="1024" height="724"`, `loading="lazy"`.
- **Facts (all from the PDFs, never rounded):** Atlas Iron & Metal Company, Inc. (metal recycler, Los Angeles): 1155.07% organic traffic growth, from 69 to 866; 400+ calls from Google Business Profile. Maven Mechanics (mobile auto repair, Lehi, Utah): 146.32% organic traffic growth; 205+ calls per month from 3 GBP locations. Arbor Plus (tree care, Salt Lake City, Utah): 145+ monthly leads via organic channels; 40% increase in conversion volume (the results page's "40% increase in conversion volume"). The sector/place lines and summaries are paraphrased from each PDF's overview page and carry no numbers.
- **Links and files:** nothing to upload: the three PDFs and cover images are already in the media library under `/wp-content/uploads/2025/06/`. The old page's picture links (`/case-study-atlasironandmetal`, `/case-study-mavenmechanics`, `/case-study-arborplus`) end on 404 pages today (checked 2026-12-09), so the cards link straight to the PDFs the client named. **Every PDF link carries `nofancybox`** (2026-12-09 fix): the live site runs Easy FancyBox, which wraps any `a[href*=".pdf"]` that lacks that class in a lightbox (`<object type="application/pdf" style="display:none">`, an empty white box); with `nofancybox` the link opens the PDF in a new tab as intended. The Amazon page's two PDF buttons got the same class.
- **Assumptions to confirm:** the client name "Arbor Plus" (the PDF text and the old URL say so; the ClickUp task and the logo say "Arbor+"); the Local page lead and heading are ours (the task only asked for "the same section"); the PDFs mix a 1155.07% rise (69 to 866 visits) with a "1,629/month" chart on page 3, and the cards use the cover headline only.

### 5.64 Master Service Agreement Page (`master-service-agreement.html`, `/master-service-agreement/`, 2026-12-09)
New legal page requested by Sara (ClickUp: link the Terms of Service and Privacy Policy to the MSA; give the MSA its own page; use this version in all DocuSeal contracts). Source: `[BLANK] MSA - Fill Template.docx`, the DocuSeal template. It reuses the Terms/Privacy "legal document" template (5.37): banner, meta bar, sticky table of contents, `.legal-content` column.

- **Text is the template's, word for word.** The page was generated from the docx by script and every paragraph was checked against it afterwards (204 paragraphs; the only differences are listed below). Section headings are Title Case instead of ALL CAPS (presentation only). Numbering (1. to 21., 1.1., 2.4.1.) is kept.
- **What was left out or changed on purpose (the docx is a DocuSeal form, the page is not):** the CLIENT INFORMATION form (name, title, business, address, email, phone) and the client signature, printed name, title and date fields are DocuSeal merge fields, so they are not on the page. A blue `.legal-note` in "Parties" says they are completed on the signed copy; "Signatures" shows Sara's printed name and title (from the docx) next to a client card with the same note; Section 20's notice table shows the Service Provider address and a sentence for the client column. The template's bare `{{EFFECTIVE_DATE}}` placeholder in the opening paragraph is written as "Effective Date" (the defined term Section 3.1 uses).
- **New components (page CSS, same tokens as 5.37):** `.legal-h3` / `.legal-h4` sub-headings, `.legal-table` (payment methods, scrolls sideways inside `.legal-table-wrap` below about 560px), `.legal-note`, `.legal-parties` / `.legal-party` cards (two columns, one column under 600px).
- **Links:** `footer.html` shows Master Service Agreement before Terms of Service (the four links now wrap on small screens); the meta bars of the Terms and Privacy pages carry "Related: Master Service Agreement" and the MSA's meta bar links both back; `header.html` search index has an entry; `wp-snippets/sbs-sitemap.php` lists it first in "Legal" (re-paste that snippet in WordPress). No sentence of the Terms or Privacy text was changed.
- **To confirm:** "Last updated: December 9, 2026" is the publish date (the docx has no date). The template prints the same street address with two cities (Salt Lake City in the header, notices and Section 20; Murray in the payment table); both were kept as written.
- **Keeping it in sync:** the DocuSeal template and this page must carry the same text. When the template changes, regenerate the page text and update the date.

---

## 6. Image Standards & Asset Guidelines

To ensure every page looks cohesive, executive, and custom-built:

1. **Strict Niche Relevance:**
   - **Never use generic stock imagery** (e.g. random handshakes, generic laptops with video call grids, or blank keyboards).
   - Visuals must represent the exact service topic (e.g. Google Workspace/Microsoft 365 admin dashboards, DNS verification tables, custom domain inbox mockups, cloud migration flow diagrams).
2. **Aspect Ratio:**
   - Hero Visual: `4:3` (rendered width `600px`, height `450px`).
   - Story Visuals: `4:3` (rendered width `520px`, height `390px`).
3. **Format & Sizing:**
   - Production format: `.webp` (optimized under 150KB for fast loading).
   - Local fallback: `.jpg` or `.png` in `images/` directory.
4. **Visual Styling:**
   - Clean, bright UI aesthetic with white surfaces and soft studio lighting.
   - Accents in screenshots/mockups should echo SBS colors (`#3A539B` blue, `#ea4e5f` coral).
   - Enclosed inside `.hero-image-card` or `.story-image-card` with `border: 1px solid var(--border-light); border-radius: 20px; box-shadow: var(--shadow-card);`.
5. **No Third-Party Brand Names:** Generated images must never show any other brand, company, or product name/logo — no placeholder store names, no third-party payment-provider logos, no fake competitor branding. If a mockup needs a visible site/brand name at all, it must read **"Sites By Sara"** and nothing else.
6. **We never generate images ourselves** — every image referenced on a page is a **prompt handed to the user** to generate and place. When building a page:
   - Write an explicit prompt per image covering: subject/mockup content, aspect ratio (4:3 per the rules above), the SBS accent colors to echo, lighting/style, and the no-other-brand-names clause from point 5.
   - Point `<img src>` at the placeholder WordPress upload path already used across pages — `https://sbs.sbsdevserver.com/wp-content/uploads/2026/09/{filename}.webp` — so the markup is upload-ready even before the asset exists.
   - Tell the user the exact filename to save a local mirror as under `images/{filename}.jpg`, matching the convention of existing local assets (`custom-web-dev-hero.jpg`, `cyber-security-hero.jpg`, `cyber-score-card.jpg`).
   - Never fabricate a placeholder (no stock photo URLs, no unrelated existing image reused for a different service). A missing/broken image icon in preview is expected and correct until the real asset is generated.
7. **Real photos and real client sites (client direction, 2026-11-18) override points 1, 5 and 6 for hero and website images.** The client asked for people on the site and for actual client websites instead of placeholder wireframes, so:
   - The hero image on every service page is either a people photo (Pexels, free for commercial use) or a real screenshot of a live client site in a browser frame. Do not generate website, store or app wireframes any more. Diagram and dashboard detail images that are not website wireframes stay until the client asks for them to go.
   - People photos: file names `people-<what-it-shows>.webp`, cropped to 4:3, 1200x900. Describe only what is visible in the alt text and never present stock people as Sites by Sara staff, clients or customers. Self-host them (upload to the media library, never hotlink Pexels), and record the Pexels photo ID and photographer in `IMAGE-UPLOAD-LIST-2026-11.md`.
   - Client sites: only sites the client has approved; use `scripts/make_client_site_images.py` (design.md 5.47). A client name or logo in these screenshots is fine because it is the real site.
   - Pick a photo that fits the topic of the section next to it, avoid showing the same photo twice on one page, and put new files at `/wp-content/uploads/<year>/<month>/` for the month they are uploaded.

---

## 7. SEO Best Practices

Every page must be built SEO-ready from the first draft — not patched in afterward. This applies to every page listed in `build-guide.md` §1.4, including the directory page.

### 7.1 Title Tags
- One `<title>` per page, unique across the site, format: `{Service/Page Name} — {Optional Differentiator} — Sites by Sara`.
- Keep to **≤60 characters** where possible so it doesn't truncate in search results.
- Lead with the service name (the keyword a customer would search), not the brand — the brand suffix comes last.

### 7.2 Meta Descriptions
- One unique `<meta name="description">` per page, **150–160 characters**.
- Summarize the concrete offer (what it is, key scope/price signal) rather than generic marketing fluff — it should read like a compressed version of the hero's lead paragraph, grounded in the same facts.

### 7.3 Heading Hierarchy
- **Exactly one `<h1>` per page** — the `.page-banner-h1` inside the title banner. Never add a second `<h1>` anywhere else on the page (hero headings, story titles, etc. are all `<h2>`).
- Don't skip levels (no `<h3>` directly under an `<h2>`-less section). Card/callout titles inside a section use `<h3>`; nothing goes deeper than `<h4>`.
- Heading text should contain the actual service/topic keywords naturally (as all existing hero/section titles already do) rather than generic labels like "Our Services" with no topic word.

### 7.4 Image Alt Text
- Every `<img>` gets a specific, descriptive `alt` — describe what the mockup actually depicts (e.g. `"Shopify Product Catalog Admin Screen Mockup"`), not the filename, not "image", not empty.
- Decorative-only elements (mesh/blob pseudo-elements, icon-only SVGs already labeled by adjacent text) don't need alt text — they're CSS backgrounds or inline SVGs, not `<img>` tags, so this rarely comes up; if it does, use `aria-hidden="true"` instead of a redundant alt.
- Never reuse one generic alt string across multiple different images on the same page.

### 7.5 Structured Data (JSON-LD)
Add machine-readable structured data in `<head>` for every service landing page:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Service",
  "serviceType": "Exact Service Name",
  "provider": { "@type": "Organization", "name": "Sites by Sara" },
  "description": "One-sentence grounded description, same facts as the meta description.",
  "offers": {
    "@type": "AggregateOffer",
    "priceCurrency": "USD",
    "lowPrice": "<true lowest number shown anywhere on the page>",
    "highPrice": "<true highest number shown anywhere on the page>"
  }
}
</script>
```

If the page has a FAQ section, also add `FAQPage` structured data whose `Question`/`acceptedAnswer` text **mirrors the visible FAQ content verbatim or near-verbatim** — schema must never diverge from what a visitor actually sees on the page:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Exact visible question text",
      "acceptedAnswer": { "@type": "Answer", "text": "Exact visible answer text" }
    }
  ]
}
</script>
```

- `lowPrice`/`highPrice` must be real numbers already printed on the page — never invented or estimated.
- Don't add `url`, `@id`, `image`, or Open Graph (`og:url`, `og:image`) properties that would require a production domain path or a generated asset that doesn't exist yet. Add those only once the page is actually published and its final URL/image are known — a placeholder or guessed URL here is a fabricated fact, not a real one. `og:title`/`og:description` are safe to add early since they just mirror the title tag and meta description.

### 7.6 Internal Linking
- **Never add a "← Browse All Services" / `all-services.html` link on individual service pages.** This was tried across every existing page and explicitly rejected by the client — do not re-add it, on any current or future page.
- Cross-link **peer/alternative services** where a visitor would naturally want the option — e.g. the WooCommerce and Shopify pages link to each other ("Prefer a WordPress-based store instead? See our WooCommerce Stores page.") since they're two platform choices for the same underlying need.
- Use descriptive anchor text (the actual service/page name), never "click here" or "learn more" with no context.

### 7.7 Performance Signals That Affect SEO
- Every `<img>` has explicit `width`/`height` attributes (already required by §6) — this prevents layout shift (CLS), a ranking factor.
- Hero image loads eagerly (`loading="eager"` or no `loading` attribute); below-the-fold images (portfolio grids, story rows further down the page) use `loading="lazy"`.
- Font loading already uses `preconnect` + a single Google Fonts request (§2.1) — don't add additional font families or extra font-weight requests without reason.

### 7.8 URLs & Filenames
- Filenames are kebab-case and describe the service (`shopify-ecommerce-store.html`, not `page3.html` or `new-landing.html`).
- If/when a page is published to WordPress, its slug should mirror the filename's naming pattern so the URL itself carries the keyword.

---

## 8. Responsive Breakpoints & Mobile Rules

```css
/* Tablet Landscape & Below */
@media (max-width: 992px) {
  .pricing-grid-4 {
    grid-template-columns: repeat(2, 1fr);
  }
  .scope-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

/* Tablet Portrait & Below */
@media (max-width: 820px) {
  .hero-grid,
  .story-row,
  .cta-banner-box {
    grid-template-columns: 1fr;
    gap: 40px;
  }
  .story-row.is-reversed .story-text-col {
    order: 1;
  }
  .story-row.is-reversed .story-visual-col {
    order: 2;
  }
  .pricing-callouts-row {
    grid-template-columns: 1fr;
  }
}

/* Mobile Devices */
@media (max-width: 600px) {
  .page-title-banner {
    padding: 48px 18px;
  }
  .pricing-grid-4,
  .pricing-addons-grid,
  .scope-grid {
    grid-template-columns: 1fr;
  }
  .btn-group {
    flex-direction: column;
    width: 100%;
  }
  .btn {
    width: 100%;
  }
}
```

---

## 9. Page Construction Checklist for New Pages

When creating any new page for SBS:
- [ ] Has Manrope typography linked and set on `body`.
- [ ] Uses exact CSS variables from `:root`.
- [ ] Starts with `.page-title-banner` using `--brand-gradient` (clean H1 + subtitle, without badge).
- [ ] Uses `.btn-primary` with gradient fill and `.btn-outline` with blue border.
- [ ] Hero's secondary button links to `#pricing` and reads "View Pricing & Plans" — pricing must always be reachable from the hero.
- [ ] Alternating feature rows use `.is-reversed` on even rows.
- [ ] Every price, feature bullet, and requirement note traces back to an exact line in `Services-info.html` — nothing invented. See `build-guide.md` §2 for the full zero-assumption rule.
- [ ] Pricing cards each carry their own `plan-features-list` (§5.6) — no shared "included everywhere" row below the grid.
- [ ] Every real tier gets its own full pricing card with its own exact price and its own Order Now link (§5.6.1) — never grouped into a "starting at $X" range card, regardless of tier count.
- [ ] Every pricing card and priced addon box has an "Order Now" button linking to `https://order.sitesbysara.com/configure?id=<ID>` with the correct per-tier ID looked up from the Configure Wizard Links tool (§5.2) — never left as "Book Consultation"/"Select Service", and never linked when no real matching ID exists.
- [ ] No fabricated "Most Popular"/"Best Value" badges — only labels the source data states or that are objectively derivable.
- [ ] All images are unique, niche-specific, `4:3` ratio, contain no third-party brand names, and are handed off as generation prompts (§6) — not fabricated.
- [ ] No standalone `<header>` or `<footer>` if creating Elementor body templates.
- [ ] **SEO (§7):** unique `<title>` (≤60 chars) and `<meta description>` (150–160 chars); exactly one `<h1>`; every `<img>` has a specific descriptive `alt` plus `width`/`height`; `Service` (and `FAQPage`, if the page has a FAQ) JSON-LD added with real on-page numbers only; cross-link to any natural peer/alternative service page. **No `all-services.html` / "← Browse All Services" link on the page itself.**
- [ ] Page previewed in-browser at desktop width — every section scrolled through, any accordion/`<details>` clicked at least once.
- [ ] `all-services.html` gets a new card for this page in the same pass (§5.11) — title, grounded short description, grounded price range, "See More" button.

> For the full research/process checklist (what to read before starting, how to combine multiple services into one page, the image handoff workflow), see **`build-guide.md`** — that file governs *how a page gets built*; this file governs *how it looks*.
