# Service Page Content Guidelines (MUST READ before editing any service page)

> **Read this file in full at the start of every service-page task, and re-read the checklist in §8 before saying the page is done.**
> It exists because these rules were skipped after a few turns. "I forgot" is not acceptable: run the checker (§7) and tick §8 every time.
>
> Scope: the service landing pages (`local-seo-services.html`, `crm-build-setup-management.html`, `web-development.html`, …).
> Relationship to other docs: `design.md` = how a page *looks*, `build-guide.md` = how a page is *built*, **this file = what the page may *say***.
> Where this file conflicts with `design.md` / `build-guide.md` (e.g. price ranges in JSON-LD, "grounded price range"), **this file wins**.

---

## 1. The client directive (2026-10-04)

Page copy must be **generic and stable**. Anything that can change in the order system (prices, packages, tiers, add-ons, radii, frequencies, counts) lives **only in the pricing cards (rendered from the order system)**, never typed into the page text.

Why: the client changed the pricing package (e.g. Local SEO lost "3-Pack Optimization" and the graduated plans) and the page text instantly became wrong. Page copy must not go stale when the order system changes.

Second directive: **light, not empty.** Keep the core meaning and cut repetition and anything specific, but never strip a page bare. The first Local SEO cleanup went too far and the client said it "feels so empty" (2026-10-04); §5 now sets minimums as well as maximums.

---

## 2. Content rules: what the page text must NOT contain

| Never write | Examples of what to avoid |
|---|---|
| **Numbers as claims or highlights** | "4 tiers", "5 or 10 square mile radius", "8-step", "fifth location", "24/7", "99.9% uptime", "within 48 hours", "50+ pages" |
| **Prices / billing / cost** | `$`, "price", "cost", "fee", "monthly", "weekly", "one-time", "retainer", "per month", "minimum term", "billed", "starting at", "free trial" |
| **Package / tier / add-on names and contents** | "Local Domination Package", "Starter / Plus / Growth", "Additional Location Add-On", "3-Pack Optimization", "Local SEO Plans" |
| **What a specific package includes** | bullet lists of package scope (the order-system card owns this) |
| **Frequencies, durations, turnaround, guarantees** | "weekly updates", "ongoing monthly", "results in 30 days", "guaranteed", "#1 ranking" |
| **Comparisons between plans** | "difference between Plans and the Package", "start smaller or scale up" |
| **Platform / tool / integration lists, policies** | anything only the client knows. Do not invent; write the safest generic wording and list it as an assumption for the user |
| **Superlatives you can't prove** | "best", "leading", "top", "dominate", "#1" |

Allowed:
- Plain-language description of the *kind of work* ("keyword research, local listings, Google Business Profile and Maps management, reporting").
- Pointing at pricing without stating it: the button **View Pricing & Plans** (`#pricing`), "see the pricing below" (pricing is at the bottom of the page since 2026-12-08).
- The shared trust strip numbers (managed globally, see §4).
- Numerals used purely as step/list labels (`.scope-num`, `.prep-list-num`) and the FAQ `+` icon.
- Real proper nouns that contain digits only when unavoidable (e.g. a legal name). Prefer not to.

### Generic wording cheat-sheet

| Instead of | Write |
|---|---|
| "Google 3-Pack Optimization at 5 or 10 square miles" | "map and local search visibility" |
| "Local Domination Package" | "our local SEO service" / "the options above" |
| "Additional Location Add-On, billed monthly" | "support for businesses with more than one location" |
| "weekly Google Business Profile updates" | "ongoing Google Business Profile management" |
| "See Local Domination pricing" | "View pricing" |
| "4 graduated tiers" | (delete) |

---

## 2b. Client-mandated disclosures (explicit exceptions)

When the user explicitly asks for a specific term to be stated on a page, that request overrides the rules above for that one statement. Wrap it in `<span class="client-disclosure">…</span>` so the checker ignores it, keep it to a single plain sentence, and list it here so it is never "cleaned up" by mistake.

| Page | Statement (client request) | Where it appears |
|---|---|---|
| `go-high-level-services.html` | Page copy supplied by the client as `paste_786fdf2a-….html` (2026-10-07): the 6-month Management block and cancellation-fee wording, the GoHighLevel affiliate disclosure, example rollout sizes and the "$400 to $800" savings line. It replaces the earlier (2026-10-06) "6-month minimum applies to Management only, not Setup" sentence. The client's Essentials / Complete plan copy (compare table, "Complete" step tags, upgrade FAQ) was REMOVED the same day because pricing id 110 is still the CRM page's "Starter Setup $750"; the page runs on ids 133 and 139. Restore it from the client file only when the order system has renamed and repriced the cards | fine print `.section-note` under the pricing cards, management rollout section, FAQ (7 items) and a few CTA/stack-card spans. All wrapped in `client-content` (see below) |
| `merchant-processing-addon.html` | Page copy supplied by the client as the "Payment Processing & E-Commerce Integration" mockup (2026-10-17). **The one page where prices and rates may sit in the page text**: only the three "Platform processing rates" cards (Stripe, PayPal Checkout, PayPal Enterprise Payments, the platforms' own published US rates). Our own integration fees stay in the order-system cards (`[sbs_pricing_cards]`), never typed. Also client-copy: the platform cards, the Venmo / Cash App rule, the compatibility table, the six steps and the 9-question FAQ (budget 4-5, no story rows or scope grid). Every such block is wrapped in `client-content`. The FAQ keeps no typed prices. Before launch the client must confirm the platform facts (which method runs on which platform, the Braintree rename, the monthly-volume note) and supply a "rates verified" date if wanted (the mockup's `[DATE]` was dropped, each card links to the provider's official pricing page instead) | `#platforms`, `#compatibility`, `#rates`, `#process`, `#faq` and the disclaimer under the closing banner |
| `crm-build-setup-management.html` | "Your CRM keeps growing": the monthly feature examples (newsletter, social scheduling, AI receptionist and chat, CRO improvements, billing) supplied in `CRM_Revised_Pricing_Section.pdf` (2026-10-07) | `.crm-growth` panel directly under the pricing cards, wrapped in `client-disclosure` |
| `local-seo-services.html` | "Google Indexing & Search Console Management": copy supplied by Sara in an email (2026-10-27, her short final version; the longer 2026-10-26 draft in the same thread is superseded because it uses "guarantee", "free" and a package name). Kept word for word, only the eyebrow ("Google Indexing") is ours. It follows the generic rules, so it needs no `client-content` wrapper and the checker still covers it. **Structure exception:** one extra section between the scope grid and the story rows, because no existing slot fits (scope grid 4 cards, story rows max 3, FAQ max 5, each with a one or two sentence budget). The Service JSON-LD description names it too. Do not reword, shorten or move it without asking | `#indexing` (`.indexing-section`: section header with the first sentence as its lead, `.indexing-card` with two paragraphs, closing line `.indexing-goal`) |
| `wordpress-to-html-conversion.html` | Page copy and quote calculator supplied by the client as `is-wham-necessary_3.html` (2026-10-28), kept word for word (the client's `count-pages.php` is not used: the visitor types the page count). **The second page after `merchant-processing-addon.html` where prices and numbers sit in the page text**: the hosting comparison, `$350` base + `$35` per page, the case-study figures and the 6-page example. Every section that carries such text is wrapped in `client-content` (hero answer cards, alternative, case study, included, quote, closing banner); the "why WordPress needs WHAM" section and the banner follow the generic rules. There are no pricing cards because the page is a quote tool, so the checker's three structure errors (pricing shortcode, resize listener, hero "View Pricing & Plans" button) and its 0-FAQ warning are expected, exactly like `colorado.html`. Because the figures appear in the text AND in the script settings (`BASE`, `PER_PAGE`, `HTML_HOSTING_YEAR`), change them together when the pricing changes. **The visitor types the number of pages (client request 2026-11-15; the website-address box and the automatic count were removed):** quote = `$350 + $35 x pages`, shown only for a whole number of 1 or more. Sara's price sentence ("Our fee: $350 + $35/page, then we will renew your domain, set up SSL, and host your website for just $25/mo or $285/year.") is the lead of both calculators, and the helper line under the field links "check for free here" to `https://www.xml-sitemaps.com/` (new tab; free up to 500 pages, may count more than the real page total). The savings maths still uses $300 a year for hosting ($25 x 12), not the $285/year option. "Request this quote" (user-requested 2026-11-09) opens the order system in a new tab with both quote items preselected, `https://order.sitesbysara.com/configure?services=27.1,27.2` (27.1 = "WordPress to HTML Conversion" $350 and 27.2 = "WordPress to HTML - Number of Pages" $35, both in the order system's "Development: Other" group); it is a plain link in the markup of both calculators, not an email. The button's link carries the typed page count (`...?services=27.1,27.2:<pages>`; the order page reads `id:quantity` since 2026-11-14, user-requested 2026-11-15), so the order page opens with 27.2 set to that number; the line under the button just says so. The order page's quantity stops at 9,999, above which the link sends 9,999 and the line asks the visitor to put the real count in the "Anything else we should know?" box. If the order system renumbers or reprices these items, change both buttons and the `ORDER_URL` in the script. **The quote calculator is on the page twice (user-requested 2026-11-06):** straight under the banner, before the hero (`#quote`, tinted section), and again before the closing banner (`#quote-bottom`, the original spot). Both are the same markup, differ only in the section id, the `aria-label` and the tint, and are kept in step by the one script (what is typed or counted in one shows in the other). Fields are found by `data-q`, never by id, so a third copy needs no script change; edit the copies together. Ours, not the client's: the eyebrows, the related-service links under the comparison table and the shared trust strip. Do not reword the client text without asking | the whole page (`#quote` at the top, `#overview`, `#why-wham`, `#alternative`, `#case-study`, `#included`, `#quote-bottom`, `#consultation`) |
| `built-an-ai-website-now-get-it-working.html` | Page copy supplied by the client as `AI Website Help Landing Page Full Layout and Copy.docx` (2026-11-16, ClickUp task "NEW PAGE: Built An AI Website? Now Get It Working"), kept word for word. Only three things differ from the document: card titles lose their closing full stop, the section headings are written in Title Case, and the document's placeholder `[Insert your pricing or "from" range here.]` was **left out** (no amount is typed anywhere; ask Sara before adding one). **Fourth page where prices/billing words sit in the page text** (after `merchant-processing-addon.html`, `go-high-level-services.html` and `wordpress-to-html-conversion.html`), and like the conversion page it has **no pricing cards**, because every project is quoted after the free review: the checker's three structure errors (pricing shortcode, resize listener, hero "View Pricing & Plans" button) are expected. Blocks that would trip the checker are wrapped in `client-content`: the free-review note ("price"), the hosting problem card ("subscription"), the "Approve a fixed quote" step, the "written scope and fixed price" card, the "Plain-English communication" card, the steps header, the smart-choice text column, the whole "What It Costs" section (header, two boxes, ownership line), the FAQ list and the phone button. **FAQ: 7 questions** in the client's order (budget 4-5; the same exception as `go-high-level-services.html`; one answer runs 52 words). Ours, not the client's: the eyebrows, the FAQ lead sentence, the related-services line under the cost boxes (Website Care, Simple Site Hosting Bundle), the shared trust strip and the closing banner's "Helpful to have ready" card (three items taken from the client's own contact text and FAQ). The closing banner is the standard peach CTA box with an email button and a phone button; a dark band (the document's layout note) was built first and dropped on 2026-11-16 because it clashed with the live footer. Links (assumptions to confirm): the four "Send us your site link" buttons open `/contact-us/`; "Email us your link" opens `mailto:team@sitesbysara.com` (the address printed in the Privacy Policy and Terms) with the subject "My AI website link"; the phone button uses the site's number, (385) 355-5351, although the document calls the number a placeholder. **Not on the page because the document gives no text:** the "privacy line" under the contact buttons (the layout notes ask for one) and the slim footer (the site footer already follows the page). Images were added on 2026-11-18 at the client's request (a stock photo behind the "Your site, ready to run" checklist, a stock photo in the smart-choice band, and two live-site sample cards); they are all real files, so there are still no image prompts. The page's live link is `https://sitesbysara.com/built-an-ai-website-now-get-it-working/` (the file name, the `page-sync` marker and the directory card in `all-services.html` all use that slug). It is linked from the header Services mega-menu (desktop and mobile) as "Built an AI Website? Now Get it Working" (the page name; the directory card in `all-services.html` uses it too), in Maintain & Protect under Ongoing Support next to Website Care (2026-11-16). Do not reword or genericise the client text without asking | the whole page (`#overview`, `#problems`, `#how-it-works`, `#why-sara`, `#smart-choice`, `#costs`, `#faq`, `#contact`) |
| `cybersecurity-email-backup.html` | Page copy supplied by Sara as the "Cybersecurity Services" document (ClickUp "FIX Cybersecurity page", 2026-12-07), kept nearly word for word: hero, "What You'll See in Your Cyber Score Card", the Advantage IT partnership, "Why Invest in Cybersecurity for Your Online Presence?", "Lock Your Digital Doors Before There's a Problem". **It follows the generic rules, so it needs no `client-content` wrapper and the checker covers all of it** (0 errors; one warning for "on top of" in the client's pricing lead, accepted). What was NOT taken from the document, on purpose: the typed prices (listed twice in the document), the "Simple, Flexible Pricing" block and "No contract. Month-to-month. Cancel anytime." (Sara, 2026-12-07: "don't add price in the page, follow the service page rule"; the three order-system cards stay as they are, including the one-account card the old document does not know), and the document's whole second part (partner payout notes and the Advantage IT reseller agreement: internal, never on a page). The "Free" Cyber Score Card is the page's one conversion goal: four buttons open the in-page popup with the GHL form (design.md 5.57). Ours, not the client's: the fourth scope card ("Your Personalized Report"), the FAQ (5, built from one list), the eyebrows, the "Helpful to have ready" card and the drawn padlock illustration | the whole page; popup `.csc-overlay` at the end of the file |

**Case studies (user-requested 2026-10-06).** Real client results are numbers by nature, so a page may carry a case-study section when the user asks for one. Wrap the whole section in `class="case-studies-section"` (the checker skips it, like the testimonials section), take every figure verbatim from the original source (the original page or its PDF) and never round, extend or invent a result. Link the original PDF if one exists. Current use: `amazon-store-setup-ads-management.html` (two cases: a senior healthcare product launch, and the October 2023 comparison against Flywheel AI). Everything outside that section still follows the generic rules.

**Client-supplied page copy (`client-content`, 2026-10-07).** When the client hands over finished copy for a page (so far only `go-high-level-services.html`), keep it verbatim and wrap each block that contains numbers, prices, tier names or billing terms in `class="client-content"`; the checker skips those blocks exactly like `client-disclosure`. Wrap only what the client wrote: headings, leads, hero, story rows and anything else still follow the generic rules. Never genericise a `client-content` block without asking. Because that copy names plans and prices, it must be edited together with the order-system cards whenever they are renamed or repriced (on 2026-10-07 the live cards for ids 110 and 133 were still called "Starter Setup" and "GHL Setup"). That page is also the documented exception for: 7 FAQ items (budget 4-5), 2 story rows plus an extra section (the management rollout), a fine-print note under the pricing cards, and a phone button next to the consultation button.

**Client site samples and photos (client review, 2026-11-18).** `static-sites.html` and `built-an-ai-website-now-get-it-working.html` carry `.sample-card`s (design.md 5.47) that show real client sites: `sirsbarbershop.com` and `ecomovingutah.com`, the only sites the client approved as one-page HTML sites. The cards carry the `portfolio-card` class, so client names inside them are checker-skipped; everything around them (eyebrow "Our Work", heading, lead) still follows the generic rules, with no counts and no claims. Only list a site the client has approved and that currently loads. On `static-sites.html` the "Our Work" section sits between the story rows and the FAQ (a documented exception to the section order). The previews are snapshots taken on 2026-11-18; re-run `scripts/make_client_site_images.py` when a client site changes. The first proof card on the AI page links to `/static-html-sites/`. `WordPress-e-commerce.html` uses the same frame for its hero picture (2026-12-08): the DT Cosas full-page screenshot from the portfolio, scrolling on hover (design.md 5.59); the URL pill and alt text name the client site, as the other client-store pictures on that page already do. Service pages now use real people photos and real client-site screenshots for their hero images instead of generated wireframes (design.md section 6 point 7); photo alt text describes what is visible and never calls stock people our staff or clients.

**Portfolio galleries (user-requested 2026-10-08).** `design.html` carries a tabbed portfolio section (`id="portfolio"`, between Pricing and How it works; pattern in `design.md` 5.39). Each piece sits inside a `.portfolio-card` (checker-skipped, like the web-development portfolio), so client names and digits in captions and alt text (for example "208 Moving") are allowed there. Everything else in the section (eyebrow, heading, lead sentence, tab labels, the note linking to `/our-portfolio/`) still follows the generic rules: no counts (never put a number on a tab or write "30+ projects"), no claims. Items come only from the live page's Logo Design, Print Designs and Branding tabs; do not add pieces the client has not published. The live Websites tab is deliberately left out.

Disclosures that were removed and have NOT been re-requested: Shopify's own subscription and payment fees, ad spend paid directly to Google/Meta/Walmart, and the Google/Microsoft license note on Email Setup. Do not add them back unless the user asks.

---

## 3. FAQ rules

- **Generic questions only.** Allowed topics: what the service is, who it is for, how it works, how to get started, what to prepare, whether it is ongoing vs. a project **without stating billing**, results/timing **without numbers or promises**, support/communication.
- **Banned topics:** cost, pricing, "how much", "what's included in package X", contract / minimum term, billing frequency, discounts, plan or tier comparisons, refunds.
- **4–5 questions max.** Each answer 1–2 short sentences. No bold key-point lists.
- If a visitor's honest question is about price/scope, the answer belongs to the consultation, not the FAQ.
- The visible FAQ and the `FAQPage` JSON-LD are **generated from ONE data list in a script** and compared as plain text. They must match exactly. (The checker verifies this.)

---

## 4. Fixed page structure and shared components (do not improvise)

Order: Banner → Hero → **Shared trust strip** → Scope grid → Story rows → FAQ → **Pricing** → CTA banner.
(Four pages also carry the optional **Local presence** section between FAQ and Pricing, see below.)

- **Pricing goes at the bottom (client request 2026-12-08, all service pages).** The `#pricing` section sits directly above the closing `#consultation` banner (the "Next Steps" box), which in turn sits above the newsletter opt-in. Nothing else may sit between the two: the Local presence section, when a page has it, goes above the pricing. The hero button **View Pricing & Plans** still points at `#pricing` and now scrolls the visitor down the page; that is intended. `check_service_page.py` fails a page whose `#pricing` is not after `#faq` and directly before `#consultation`. Why it matters for copy: anything earlier on the page that points at the pricing says "see the pricing below" (the checker allows that phrase), never "above".
- **Quote-only page: `custom-web-mobile-apps.html` has NO pricing section (client request 2026-12-08: "remove the pricing section, just have a Book a Consultation to discuss your web application requirements").** No shortcode, no `#pricing`, no "View Pricing & Plans" button: the hero has the one Book a Free Consultation button, the two story links read "Book a consultation" (to `/book-a-free-consultation/`), and the closing `#consultation` banner is the call to action ("Book a free consultation to discuss your web or mobile app requirements"). The related-services line (`.section-note` with the `.related-link` links) moved from under the pricing cards to under the closing banner box. The checker lists such pages in `NO_PRICING_PAGES` and, for them, fails any pricing (shortcode, iframe, `#pricing`, `pricing-section`) instead of requiring it; add a page there only when the client asks for a quote-only page. `pricing.html` no longer lists the page either (its `pp-custom-web-mobile-apps` accordion was removed the same day; the group label "Apps & Marketplaces" became "Marketplaces" and the Build tile no longer says "custom apps").

- **Headless fragment.** No `<html>`, `<head>`, `<body>`, `<meta>`, `<title>`, no `<header>`/`<footer>`. Pages are pasted into Elementor HTML widgets.
- **Trust strip:** the identical homepage strip (`.site-trust-strip`: 2007 / 300+ / awards count, with the count-up script). Never write a page-specific strip. The awards number is global; if it changes, update it sitewide (home-body, about, every service page).
- **Pricing:** exactly **ONE** `[sbs_pricing_cards category="<slug>" popular="<id>" title="..."]` shortcode that calls the page's whole order-system **category** (no groups, no "starting at" summary card). **Call the category, not a list of card ids** (client request 2026-11-16): a card the order system adds or removes in that category then shows up on the page by itself, so nothing is left off or goes stale. The pricing plugin renders it on the server, so plans, prices and inclusions are in the page HTML that crawlers read (the old iframe page was `noindex`). No iframe and no resize script (since 2026-10-15). No extra text around it: no billing notes, no tier notes, no currency/billing bar, no disclaimer.
  - `src="https://order.sitesbysara.com/configure/pricing-cards?ids=a,b,c&title=Short%20Service%20Label"`. **Always set `title`**: it renders the small label above the cards (without it the cards float with no heading; the client flagged this). Use a short generic label such as the service name, URL-encoded. Only one `popular` id; do not add one unless the client asked.
  - **Category = the page's own service.** `<slug>` is the order system's category key, e.g. `hosting_maintenance`, `local_seo`, `design` (list them all with `python scripts/audit_pricing_cards.py --list`; the 22 keys live in the `CATALOG` object on `https://order.sitesbysara.com/`). Current pages: web-development = `wordpress_website`, WordPress-e-commerce = `wordpress_ecommerce`, shopify-ecommerce-store = `shopify_ecommerce`, merchant-processing-addon = `ecommerce_addon`, static-sites = `static_site`, amazon-store-setup-ads-management = `amazon`, wordpress-maintenance-bundle = `hosting_maintenance`, simple-site-hosting-bundle = `hosting_domain`, website-care = `care_maintenance`, email-setup-migration = `email_setup`, seo-site-audits-analytics-services = `seo`, local-seo-services = `local_seo`, marketing-visibility-packages = `full_service_marketing`, google-meta-ads = `paid_advertising`, walmart-ads-management = `walmart_ads`, design = `design`, copywriting = `content`, social-media-setup-and-management = `social_media`, newsletter-services = `email_marketing`, go-high-level-services = `ghl`, crm-build-setup-management = `crm`. cybersecurity-email-backup has no category of its own (`ids=` only, see below); custom-web-mobile-apps has no pricing section at all (see the quote-only bullet above).
  - **A card outside the page's own category** (rare): add `ids="<id>"` to the same shortcode (`category="x" ids="21"`: the id card renders first, then the category; tested on the pricing-cards endpoint, confirm on the live page the first time a page needs it). Never a second shortcode. Pages that have no dedicated category keep `ids=` only: `cybersecurity-email-backup.html` (`ids="21,130-1,131" popular="21"`; `custom-web-mobile-apps.html` used `ids="73"` until it lost its pricing section on 2026-12-08). They were one page, `custom-apps-cybersecurity.html`, until the client asked for a split on 2026-11-24. Their cards sit in the shared `dev_other` "Development: Other" category next to the WordPress to HTML items, so a category call would show those too. Use `|` to join the monthly and yearly variants of one card in `ids=` as before.
  - **The category decides the cards and their order** (the order system's own order), `popular="<id>"` still marks one card and `title="..."` still labels the block. If a card or its position is wrong, fix it in the order system, not in the page.
  - **Read what the live cards say before writing copy** (names, what is included). Card names change (the CRM tiers were renamed and "training" disappeared) and page copy must never promise something the cards no longer show.
  - **Verify before touching copy:** `python scripts/check_service_page.py <page>.html --check-ids` fetches the category (or each id) and lists the cards it really renders (see §7). An id or category that returns no card is stale: fix the shortcode. `python scripts/audit_pricing_cards.py` compares every page with the order system (stale ids, ids that should be a category, cards a page is missing; card 73, Custom Web & Mobile App Development, is listed in the script's `HIDDEN_IDS` because its page is quote-only).
  - Never put prices in page text. Never edit what the cards say (they come from the order system).
  - **Pilot (2026-10-15): server-rendered pricing.** `wordpress-maintenance-bundle.html` has no iframe: the pricing block is the plugin shortcode `[sbs_pricing_cards ids="..." popular="..." title="..."]` (same `ids` syntax as the iframe URL, `|` joins the two billing variants of one card), so the plans, prices and inclusions are in the HTML the server sends (the iframe page is `noindex`, so Google did not count them). The text is rendered from the order system, never typed into the repo, so it cannot go stale and the "no prices in page text" rule still holds for the repo file. The checker accepts either form (one iframe + resize listener, or exactly one shortcode and no iframe). If the pilot is confirmed in Search Console, move the other service pages over the same way. `pricing.html` is the exception on labels: it prints its own group heading above every shortcode, so those shortcodes carry no `title=` (otherwise each group name shows twice). Since 2026-11-16 (client choice) each of its accordions is ONE `category="<slug>"` call too, so the labelled sub-sections inside an accordion are gone (the grid is the category, in the order system's own order). Two exceptions keep `ids=` (a third, `pp-custom-web-mobile-apps`, was removed on 2026-12-08 together with that page's pricing): `pp-cybersecurity-email-backup` (no dedicated category; since the 2026-11-24 split the page has its own accordion, and it keeps its sub-sections and the `#pricing-cybersecurity-email` anchor on its group label) and the new `pp-wordpress-html-conversion` accordion (`ids="27.1,27.2,27.3|27.4"`: its category `dev_other` is shared with the custom apps cards). The `#pricing-amazon-ads-mgmt` anchor that the Walmart cross-reference card links to is now an empty block at the top of the Amazon accordion body. The shortcode must run in a Shortcode widget (or wherever the site processes shortcodes); if the raw text shows on the page, move it out of the HTML widget.
- **Hero:** secondary button `href="#pricing"` reading **View Pricing & Plans**. No hero footnote line.
- **Never** add a "← Browse All Services" / `all-services` link on a service page.
- **Spacing:** every full-width section uses `padding: var(--section-gap) 0` (token defined in `:root` on every page). No custom section paddings.
- **Links:** own-site links are root-relative (`/book-a-free-consultation/`), external links open in a new tab with `rel="noopener noreferrer"`.
- **Local presence section (2026-10-14, SEO review "local relevance"):** only on `seo-site-audits-analytics-services.html`, `web-development.html`, `design.html` and `google-meta-ads.html`. **Removed from `local-seo-services.html` on 2026-11-09 at the client's request (she wants national clients, not a Utah/Colorado focus); that page's `areaServed` was left in place and the four pages above still carry the section until she says otherwise.** Markup: `<section class="local-section">` directly after the FAQ (above the pricing section, which sits directly before the CTA banner), with a section header (eyebrow "Local Expertise", H2 "<Service> for Utah and Colorado Businesses", one lead sentence), two `.local-card` links (Salt Lake City, Utah → `/contact-us/`; Colorado Springs, Colorado → `/colorado/`) and one `.section-note` with `.related-link` links to local case studies (`/portfolio/utah-center-for-psychological-services/`, `/portfolio/jfs-utah/`, `/portfolio/cornerstone-exteriors/`) and to `/what-our-clients-say/`. The copy follows section 2: place names only, no numbers, no claims. The Service JSON-LD of these pages also carries `areaServed` (State Utah, State Colorado). Do not add it to other service pages without asking. Facts used (assumptions to confirm with the client): Utah base = Salt Lake City (footer/About), Colorado office = Colorado Springs (Contact page). The CSS lives in each page's own stylesheet (`.local-section`, `.local-grid`, `.local-card*`).
- **Related services:** link 1-2 natural peer service pages directly under the pricing cards (`class="related-link"`, root-relative, label = the page's nav label). The checker ignores the text of `.related-link` links, so peer page names are allowed there.
- **Alt text:** specific, descriptive, no package names, no numbers.
- **JSON-LD:** `Service` (generic `description`, **no `offers` / `AggregateOffer` / prices**) and `FAQPage` (mirrors the visible FAQ).

---

## 5. Length budget (light, not empty)

Cut specifics and repetition, **not** the supporting sentences that make a page feel finished. Every section keeps a little text above and, for grids, below.

| Element | Budget |
|---|---|
| Banner subtitle | one short parenthesized phrase, generic |
| Hero lead | 2 short sentences (~35-45 words) |
| Section header lead (`.lead-text`) | **required**: one sentence under the H2 of the pricing, scope and FAQ sections |
| Pricing | lead above the iframe, `title=` label inside the iframe, and under the cards only the related-services `.section-note` line (no consultation line: the client removed it). Never billing/tier notes |
| Scope cards | 4 (or 8): title + one short sentence; one `.section-note` sentence under the grid |
| Story rows | 3 (min 2, max 3): eyebrow, title, description ≤ 2 sentences (~30 words), link |
| FAQ | 5 questions (min 4, max 5): answers 1-2 short sentences; one lead sentence under the H2 |
| Related services | one `.section-note` line **directly under the pricing cards** with 1-2 `.related-link` links to peer service pages (nav labels from `header.html`) |
| CTA prep checklist | ≤ 4 items; every item must be something the page actually covers |
| Repetition | the same message may not appear in hero, pricing header, story row *and* FAQ. Say it once |

When cutting or adding rows/cards, keep the layout correct: `.is-reversed` must alternate (row 1 normal, row 2 reversed, …); the scope grid is 4 columns on desktop, so use 4 or 8 cards. A story row needs a real image: if a generated image already exists for the page (check `/wp-content/uploads/2026/09/…` on the dev site and look at it), reuse it with an alt text that describes what it actually shows.

---

## 5b. Tool / platform logos (when a page should show the tools we work with)

- Put them in a story row as a logo grid (`.platform-card` > `.platform-grid` > `.platform-tile`, copy the CSS from `crm-build-setup-management.html`), 5 tools + an "And more" tile. No dedicated section needed.
- Logos are **inline SVG** (Simple Icons, CC0, filled with the brand colour) so nothing has to be uploaded. If Simple Icons lacks a mark, reuse a logo already in the media library (`/wp-content/uploads/2026/10/…`, see `tools-we-love.html`). Never fabricate a logo or hot-link a third-party CDN.
- The existing `highlevel.png` is a wide wordmark with white text: the grid crops it to the icon (`.platform-logo.is-crop`).
- Tile = logo + the plain tool name, and every tool tile is a link to that tool's own website (`<a class="platform-tile" target="_blank" rel="noopener noreferrer" aria-label="Name (opens in a new tab)">`). The "And more" tile links to `/book-a-free-consultation/` in the same tab. SVGs are `aria-hidden`. Brevo uses its official current icon (green circle with a white B, from brevo.com), not the older Simple Icons mark. Current CRM page tools: ClickUp, Go High Level, HubSpot, Brevo, Airtable (Salesforce was replaced by Brevo on request, 2026-10-06).
- Which tools are listed is a business claim: take them from the user, and list any tool the user did not name as an **assumption to confirm**.
- Copy never claims specifics about a tool ("certified partner", integrations counts, etc.).

---

## 6. Don't invent, don't copy blindly

- Never invent a business fact (policy, timeline, platform, guarantee). If an answer needs one, use hedged generic wording and list it as an **assumption to confirm** in the report.
- Don't "fix" an eyebrow by rewriting real content; reword the eyebrow (`design.md` §5.35).
- Do not touch the content of the pricing cards.

---

## 7. Workflow and tooling (do these in order)

1. **Read this file** and note the page's current banned-content hits:
   ```bash
   python scripts/check_service_page.py <page>.html
   ```
2. **Check live cards:** `python scripts/check_service_page.py <page>.html --check-ids` (fetches the page's category, or each pricing id, and lists the card names it really renders, flags unknown categories and dead ids).
3. **Rewrite** the page to §2–§5. Build FAQ + JSON-LD from one list in a script.
4. **Re-run the checker** until it reports `0 errors`. Review warnings by hand.
5. **Preview** in a local wrapper page (headless fragment inside `<body>` of a temp HTML file), check desktop + mobile, open FAQ items, delete temp files.
6. **Report**: what was cut, what was reworded, assumptions, anything that needs the client / order system.

Build helpers (use them, they already encode these rules):
- `scripts/page_build.py`: `Page` (safe read/replace/save that keeps CRLF and retries Windows locks), `set_head` (generic Service + FAQPage JSON-LD from one FAQ list), `apply_standard(page, cfg, ...)` which regenerates a whole standard page (banner, hero, shared trust strip, scope grid, story rows, FAQ, pricing shortcode + related-links line, CTA) from a small config dict. See the finished pages for examples of the config.
- `scripts/prune_css.py`: removes dead/unused CSS by class name (grouped selectors and @media blocks handled). Run `python scripts/prune_css.py <page>.html` to list classes defined but unused, then pass the ones for deleted markup to `apply_standard(..., remove_classes)`. Check the diff of removed selectors before saving.
- Pages with a custom long-form layout (e.g. `web-development.html`: benefits, services, portfolio, testimonials, process) are edited in place with `Page.sub1/between/cut` instead of `apply_standard`. The testimonials section is client words and is exempt from the checker.

Technical notes:
- Many files are **CRLF**. Detect, normalise to LF for edits, write back with the original line endings.
- Windows can briefly lock files that are open in the preview pane: write with retry.
- Write scripts with the Write tool (not heredocs) when they contain quotes/apostrophes.
- The browser tab must be fronted (`tabs_select`) for `IntersectionObserver` / count-up to run.

---

## 8. Done checklist (tick every line before reporting)

- [ ] `check_service_page.py` → **0 errors** (digits / prices / billing words / package names / wrapper tags / FAQ ↔ JSON-LD).
- [ ] No numbers or specifics in prose, headings, alt text, FAQ, JSON-LD, meta.
- [ ] No pricing, cost, billing, tier, plan-comparison, or "what's included" talk anywhere outside the pricing cards.
- [ ] FAQ is generic, 4–5 questions, no bold key points, JSON-LD identical.
- [ ] Quote-only page (`custom-web-mobile-apps.html`): no pricing at all (the checker forbids it). Every other page: one `[sbs_pricing_cards]` shortcode (no iframe, no resize script) that uses the page's `category="<slug>"` (`ids=` only for a card outside that category), a category/ids that really render, `title=` label set, only the related-services `.section-note` line under it. `python scripts/audit_pricing_cards.py` reports nothing for the page.
- [ ] Shared trust strip (identical to homepage), shared awards number.
- [ ] Hero secondary button → `#pricing` "View Pricing & Plans" (not on the quote-only page). No hero footnote.
- [ ] Section order: banner, hero, trust strip, content sections, FAQ, (Local presence), **Pricing**, CTA banner. Pricing is the last section before the closing banner; nothing between them (the checker enforces it).
- [ ] Story rows alternate correctly after any row removal; images/alt still match their row.
- [ ] No `all-services` link, no `<html>/<head>/<body>/<meta>/<title>`.
- [ ] If the page lists tools/platforms: logos shown (§5b), names confirmed with the user.
- [ ] Page is not bare: lead sentence under each section heading, note under pricing and scope, 3 story rows, 5 FAQ, related-service line under the pricing cards (§5).
- [ ] Scope grid shows one even row (or rows) on desktop: the page's own CSS must be `repeat(4, 1fr)` for 4 or 8 cards, 2 columns on tablet, 1 on phones (the checker enforces this; the hosting page once wrapped 3+1).
- [ ] Previewed desktop + mobile; FAQ opened; temp files removed.
- [ ] On the four pages listed in section 4 the Local presence section is still there (after the FAQ, above the pricing section) and `areaServed` is in the Service JSON-LD (`local-seo-services.html` keeps only `areaServed`, its section was removed on 2026-11-09).
- [ ] Report lists assumptions and out-of-scope items (order-system issues, stale pages).
