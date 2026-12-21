# Event invites ("Scan to invite")

A card with a QR code goes in a gift basket or bouquet. The person scans it and opens a private invitation page with the details, an opening animation, and a reply back to the sender. Built 2026-12-10 for the owner's **personal use** (siblings, family, friends), not for sale.

- **Live page (the maker):** https://bridgecitysites.github.io/event-invites/ (live since 2026-12-10; see [docs/hosting.md](docs/hosting.md))
- **Private by design:** invitation files are locked. The public repo holds only scrambled text; the code that opens it is in the printed card's QR and nowhere else. See [docs/features-and-limits.md](docs/features-and-limits.md).
- **No server, no database, no accounts for ordinary invitations.** One HTML file plus one vendored library. An owner-authorized, disclosed R&D activity tracker is optional for specific locked invitation pages; see [docs/activity-tracking.md](docs/activity-tracking.md).

## How it works in one minute

1. Open the maker (`index.html`). Write the message, date, place and the sender's name. Add a card picture, an invitation picture, an opening animation (GIF, picture, MP4), your own sound, and pick a card shape.
2. Download the **card PNG** (print it, cut along the line) and the **locked invitation page file** (a small `.html` file with a random name).
3. Put the page file in the `invites/` folder of this repo (GitHub: Add file, Upload files). GitHub Pages then serves it at `.../invites/<file>.html`. The QR on the card already points to that address.
4. The person scans the card, taps Open, watches the animation, reads the invitation and answers Yes, Another time or Let me think. The answer opens a prefilled text or email to the sender.

## What is in this repo

| Path | What it is |
|---|---|
| `index.html` | The whole app: maker mode and invitation runtime, vanilla HTML, CSS and JS |
| `vendor/qrcode.js` | qrcode-generator 1.4.4 (MIT), the only library |
| `invites/` | Hosted invitation page files (random names, not listed anywhere) |
| `docs/how-it-was-built.md` | The story: every request, in order, and what was built for it |
| `docs/architecture.md` | How the code is organised, so it can be rebuilt or changed |
| `docs/features-and-limits.md` | What the app allows, what it refuses and why |
| `docs/hosting.md` | GitHub Pages setup, adding an invitation, privacy |
| `docs/research-v018.md` | The research done before building (market, trust, costs) |
| `docs/checks.md` | What was tested, what was not |
| `tests/` | Headless-browser checks (Playwright and Chrome) |
| `CLAUDE.md` | Instructions for Claude sessions working on this repo |

## Rebuild from this repo

Nothing to build. Serve the folder over HTTPS (GitHub Pages does this) or open `index.html` locally. Fonts come from Google Fonts; without them the page falls back to system fonts. See [docs/architecture.md](docs/architecture.md) for the pieces.

## Rules

- Personal use only. Sender's name always comes first on the invitation page.
- No passwords, payments or app installs on any invitation page.
- Only real details on invitations. No fake countdowns, counts or testimonials.
- Origin: Bridge City R&D idea V-018 ([bridgecitysites/R-D](https://github.com/bridgecitysites/R-D), `ventures/scan-invite/`). This repo is now the home of the code.