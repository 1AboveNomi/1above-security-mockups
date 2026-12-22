# Healthcare UI/UX mockups

Static, clickable, high-fidelity mockups for the 1Above Security healthcare access-verification workspace (Strix-class surface, deterministic proof in the centre). The visual language and terms follow `docs/HEALTHCARE-UI-WIREFRAMES.md`, `docs/UX-SYSTEM.md`, `docs/HEALTHCARE-PRODUCT-MAP.md` and `research/strix-app/STRIX-APP-AUDIT.md`.

- Everything is local static HTML, one shared `styles.css` and one small `app.js`. No external fonts, CDNs, images, analytics or network calls.
- All patients, clinicians, vendors, devices, advisories and findings are synthetic. No real PHI, credentials or competitor assets.
- Dark tokens match the brief: background `#0a0a0a`, sidebar/cards `#171717`, muted `#262626`, text `#fafafa`, muted text `#a1a1a1`, borders `rgba(255,255,255,.1)`, 10px radii, Geist with system sans fallback, Geist Mono with system monospace fallback, Lucide-like inline SVG icons, white pill primary actions.

## Open the gallery

Double-click `mockups/index.html`, or serve the folder locally:

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory mockups
# open http://127.0.0.1:8765/index.html
```

`index.html` shows every page with its 1440 × 900 thumbnail and description, extra dialog/tab/mobile screenshots, design notes, and links to each live page.

## Pages

| File | What it covers | Interactive |
|---|---|---|
| `home.html` | “What do you want to verify today?” composer, Start an assessment, Get started 0 of 5 (environment, test identities, first assessment, policies & knowledge, invite team) | Send enables with input; Attach context chip; links to wizard, knowledge and settings |
| `dashboard.html` | Transparent KPIs (Verification coverage, Open findings, Findings, Fix rate, Assessments, Reports), Findings Over Time tabs (All / Deterministic / Continuous / AI leads), Open by Severity, Assessment Activity heatmap, Recent Assessments, Healthcare Watch advisories with source/fetched provenance | Chart tabs switch datasets; AI leads tab shows empty state with action; date select |
| `assessment-wizard.html` | Six assessment-type radio cards (Access Matrix, FHIR & SMART, Source Review, Vendor Assessment, Continuous, Device / Protocol) and four-step right rail: Targets → Environment / Source → Context → Review & Launch; target picker, optional scope/rate-limit, signed authorization card, six test identities, MCP AI-agent prompt pill, Add environment modal | Step rail and Back / Continue switch steps; type cards select; switches, Add environment dialog, Copy MCP prompt; URL `?step=1..4` |
| `live-assessment.html` | Stage run map, three agent cards, approval banner with note + Approve / Deny, transcript with HTTP and matrix tool-call cards, steer input, Stop run / Kill run dialogs, budget paused state, polling chip | Approve / Deny resolve banner; Steer form appends to transcript; Stop / Kill dialogs; Extend budget toast |
| `findings.html` | Severity summary, status tabs (All / Confirmed / Reported / Fixed / Retest passed / False positive), Leads kept separate, search + severity/CWE/environment filters, List / Board views, 12 synthetic findings, bulk selection bar | Status tabs filter rows; selects and search filter; List / Board toggle; row checkboxes drive bulk bar; row links open finding detail |
| `finding-detail.html` | Exact five-step confirmation (`Owner reads record`, `Other identity reads record`, `Policy forbids read`, `Other allowed read`, `Fresh replay`) with outcome `Confirmed`, HTTP request/response evidence with marker legend, policy rule, facts rail, proposed fix diff marked `Unverified`, retest history `Still present` | Retest / Report / PR buttons show toasts; link back to findings |
| `vendor-network.html` | Vendor domains table with approval status, authorization id/expiry and vendor-confidential finding counts; vendor approval view (ClearChart EHR) with confidential finding badge; Request authorization dialog with domains, contact, include-subdomains, confidentiality terms and optional BAA reference | Request authorization opens modal; Send request enables only when terms are accepted; `?dialog=request` |
| `knowledge.html` | Custom / Internal / Skills / Connected sources tabs; six knowledge cards with HIPAA / policy mapping chips; Add knowledge modal with type, scope, title, description, policy mapping and synthetic-data check | Tabs switch views; Add knowledge modal with description-gated submit; `?dialog=add-knowledge` |
| `supply-chain.html` | Metric cards (Open risks, Repositories, Packages, SBOM coverage), dependency risks table with reachable usage + provenance/gap chips, Repositories tab, Devices & firmware advisories tab (CPE + CISA ICS / NVD provenance) | Risks / Repositories / Devices & firmware tabs; `?tab=devices` |
| `api-access.html` | Tokens / Webhooks / MCP tabs; tokens table; webhook endpoints and deliveries; New token modal with 8 scope groups, live `10 of 24 selected`, Defaults / All / None and one-time secret state; New webhook modal with 11-event checklist; MCP server URLs + client cards | Tabs, New token dialog with live scope count and secret reveal, New webhook dialog, Copy buttons; `?tab=webhooks`, `?tab=mcp`, `?dialog=dlg-token`, `?tab=webhooks&dialog=dlg-webhook` |
| `trust-page.html` | Public vendor trust page (no app shell): coverage 86% (4,120 of 4,800 valid checks), 36 checks tested, findings disclosed 0, programs, checks table, exact notice `Not a legal opinion. Not a HIPAA certification.`, no certification claims | Links back to gallery |
| `settings.html` | General / Members / Trust page / Billing / Usage / Audit / Models / Engines / Logs tabs in card-row style; workspace + security settings; danger zone with typed-confirm dialog; members + pending invitations; trust publish switches; usage meters; append-only audit table with export; model keys masked to last 4 with Remove disabled while a run is active; engines switches; logs table | All nine tabs; switches; Invite member dialog; Delete workspace typed-confirm dialog; Copy workspace ID; `?tab=members|trust|billing|usage|audit|models|engines|logs` |
| `mobile.html` | Responsive demo: Home and Findings in 390 × 844 iframes using the same CSS media queries, plus links to full-screen pages and true mobile screenshots | Iframes live; direct 390 × 844 screenshots `screenshots/home-mobile.png` and `screenshots/findings-mobile.png` |
| `index.html` | Gallery: 13 page cards with screenshots and descriptions, 16 extra state screenshots, design notes, swatches, status demo, file guide | Thumbnails and links open pages and states; section anchors |

## Shared interaction

- **Command palette**: click Find in the sidebar or press `⌘K` / `Ctrl+K` on any workspace page; type to filter, arrow keys move, Enter opens a page or dialog, Esc closes. `?palette=1` opens it on load.
- **Tabs**: click or use Left / Right / Home / End. Panels are wired with `role="tabpanel"`, `aria-controls` and `aria-labelledby`.
- **Dialogs**: native modal `<dialog>` elements with title labelling, focus trap, Esc close, backdrop click close and focus return. URL `?dialog=<id>` opens a dialog on load.
- **Mobile navigation**: below 900 px the sidebar becomes an off-canvas drawer opened by the Menu button; the scrim closes it and Esc closes it.
- **Reduced motion**: `prefers-reduced-motion: reduce` stops the running spinner and all transitions/animations.
- **Focus**: 2px `#6ea8fe` focus-visible ring with 2px offset; skip link first in tab order.
- **Unimplemented nav items** show the toast “Not part of this mockup” instead of dead links.

## Screenshots

All PNGs are in `screenshots/`.

- **Primary pages at 1440 × 900**: `home.png`, `dashboard.png`, `assessment-wizard.png`, `live-assessment.png`, `findings.png`, `finding-detail.png`, `vendor-network.png`, `knowledge.png`, `supply-chain.png`, `api-access.png`, `trust-page.png`, `settings.png`, `mobile.png`, `index.png`.
- **Mobile at 390 × 844**: `home-mobile.png`, `findings-mobile.png`.
- **Extra states at 1440 × 900**: `vendor-network-dialog.png`, `knowledge-dialog.png`, `supply-chain-devices.png`, `api-access-webhooks.png`, `api-access-mcp.png`, `api-access-new-token.png`, `api-access-webhook-dialog.png`, `settings-members.png`, `settings-trust-page.png`, `settings-models.png`, `settings-audit.png`, `assessment-wizard-review.png`, `findings-board.png`, `command-palette.png`.

### Regenerate and recapture

```sh
python3 mockups/build.py
python3 -m http.server 8765 --bind 127.0.0.1 --directory mockups &
node mockups/capture.mjs                 # all screenshots; or: node mockups/capture.mjs home dashboard index
```

`capture.mjs` drives headless Google Chrome through the DevTools Protocol so 390 × 844 uses a true mobile viewport (desktop Chrome enforces a minimum window width, which clips a plain `--window-size=390,844` capture). It uses a temporary Chrome profile, localhost URLs only, and fails if a mobile page overflows horizontally. Override the Chrome path with `CHROME_BIN` and the server with `MOCKUP_BASE`.

## Files

| File | Purpose |
|---|---|
| `index.html` + 13 page HTML files | Generated static pages (committed, work without a build step) |
| `styles.css` | Tokens, shell, components, responsive rules, reduced-motion rules |
| `app.js` | Tabs, native dialogs, command palette, mobile drawer, wizard steps, findings filters/bulk bar, scope counter, vendor terms gate, copy buttons, toasts |
| `build.py` | Generator for the static pages (inline SVG icon set, synthetic data, helpers) |
| `capture.mjs` | Headless Chrome (CDP) screenshot capture for 1440 × 900 and 390 × 844 |
| `screenshots/` | PNG screenshots listed above |

## Design and content rules applied

- **Glance audit**: one leader per screen; text is content, not explanation; no explainer paragraphs under headings; nothing said twice (one page title, active nav or back link, no duplicate counts); statuses are colour + icon shape + word; filled chips only for action-needed states; zeros hidden except trust-page `Findings disclosed 0`; empty states are one line + one action; no card inside a card.
- **Status taxonomy**: run, finding, authorization, login, agent, device, token, webhook and retest chips use the words and icon shapes from `docs/UX-SYSTEM.md` §4. Leads are a separate link and never appear in findings tables, boards or reports.
- **Healthcare wording**: Assessments, Findings, Continuous, Environments & Assets; assessment types Access Matrix, FHIR & SMART, Source Review, Vendor Assessment, Continuous, Device / Protocol; five-step confirmation names are exact; outcome `Confirmed` is a chip, never a sixth step.
- **Legal wording**: trust page and review step show `Not a legal opinion. Not a HIPAA certification.` exactly. No “HIPAA compliant”, “HIPAA certified” or “HIPAA violation” claims.
- **Accessibility**: semantic landmarks (`header`, `nav`, `main`), skip link, one `h1` per page, labelled controls, table captions and `scope` attributes, `aria-modal` via native dialogs, live toast region, keyboard-operable tabs/palette, 4.5:1 body text targets, visible focus, reduced motion.

## Limitations

- Front-end mockups only: no backend, authentication, live feeds, real scanning or persistence. All counts and timestamps are fixed sample data; state resets on reload.
- A few filter selects (dashboard date range, token type, knowledge scope, supply chain filters, log level) are visual only or use static options; tabs, dialogs, filters on Findings, bulk selection, wizard steps, live approval/steer, token scope counter and switches are interactive.
- The vendor approval view and vendor-confidential finding are a static representation on the Vendor Network page, not a separate external portal route.
- Geist is not bundled; pages fall back to the system sans (SF Pro on macOS) and mono stack. No external font request is made.
- These are design mockups, not the production `web/` app and not wired to the FastAPI control plane.
