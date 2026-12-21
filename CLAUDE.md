# Event invites: instructions for Claude

This is the "Scan to invite" app (Bridge City R&D idea V-018), built for the owner's **personal use**. Read `README.md` and `docs/architecture.md` first.

- **One file.** The app is `index.html` plus `vendor/qrcode.js`. Keep it a single vanilla HTML/JS file with no build step and no server.
- **Keep the shared runtime shared.** `el, enc, dec, clean, whenText, stamp, playFx, renderInvite` are copied into every downloaded invitation by `Function.toString`. Do not make them depend on maker-only variables, and do not use outside helpers inside them.
- **Rules for the invitation page** (from the owner): no passwords, no payments, no app installs; the sender's name comes first; only real details (no fake timers, counts or testimonials); nothing stored or sent to a server by default. The owner may explicitly enable disclosed, minimal R&D activity logging for a specific invitation; see `docs/activity-tracking.md`.
- **Page files must stay locked.** The repo is public. Never put names, messages, places, phone numbers, emails, photos, videos or sounds in any committed file in plain form, and never commit the viewing code (the `#k...` part of the card address). Only locked files go in `invites/`.
- **The Publish button** (in `index.html`, near `pbtn`) sends only to `api.github.com`. Never log, store permanently, commit or show the token, and keep personal text out of the commit message and file name. Run `tests/publish_test.py` after changing it.
- **Never publish a real person's invitation** or picture without the owner's say-so. Files in `invites/` are public if the repo is public.
- **Do not change repo visibility or hosting settings** without the owner's OK in chat.
- **Check before saying done:** run `tests/smoke.py`; for visual changes, screenshot the card and the invitation. Say what was not checked (real phone scan, print, sound).
- **Document changes:** add a line to the Changelog below, and update `docs/how-it-was-built.md` (what was asked, what was decided) and `docs/features-and-limits.md` if what the app allows changes.
- **Talking to the owner:** short answers, lead with the next action, number the steps, end with one next action, be candid. Files stay in full, plain sentences. Dates are Saskatchewan time (America/Regina).
- **Commit messages:** a short plain sentence, for example `invite: add pirate ship card` or `docs: update hosting`.
- **Part of Bridge City HQ** ([bridgecitysites/hq](https://github.com/bridgecitysites/hq)); the idea was researched in [bridgecitysites/R-D](https://github.com/bridgecitysites/R-D) as V-018.

## Changelog

- 2026-12-10: moved the prototype (versions 1 to 5) into this repo from the R&D repo and the Claude artifact; vendored the QR library; default address on GitHub Pages.
- 2026-12-10: repository made public and GitHub Pages switched on (main, root). Live at https://bridgecitysites.github.io/event-invites/
- 2026-12-10: page files are now locked (AES-GCM, key in the card QR after #); file names are random and no longer contain the recipient's name.
- 2026-12-10: zoom, move and "whole picture" mode for the uploaded opening animation.
- 2026-12-10: Publish button (one-click commit to the repo with the owner's token, then a live check).
- 2026-12-10: maker page reorganized into five tabs (Write, Pictures, Opening, Card, Publish) with a sticky preview beside them; Replay now plays the opening at once.
- 2026-12-10: start point for an uploaded video or GIF opening animation (a GIF start point needs ImageDecoder, so a recent Chrome, Edge or Safari).
- 2026-12-10: invitation page ignores stray spaces or a percent-encoded space in the code after the #k.
- 2026-12-18: Publish tab can reuse a printed card's code (paste the address from the card) and replace the published page file, so a card can be printed first and its details edited later.

- 2026-12-20: added maker-only SMS link and native share sheet with PNG plus locked link where supported; phone tests pending.
- 2026-12-21: restored an owner-authorized locked invitation at its existing printed QR destination; the private content and viewing code were not committed in plaintext. No maker or hosting-setting changes.
- 2026-12-21: owner approved optional, disclosed invitation activity logging and a private R&D dashboard. The original invitation is still locked and the printed QR destination is unchanged.
- 2026-12-21: added a red decline choice to one already published invitation, preserving the encrypted details, printed QR and activity logging. The choice prepares a reply on the recipient's phone and does not send automatically.
- 2026-12-21: expanded the disclosed activity dashboard with coarse device, operating-system and browser categories plus optional tagged-link sources. Historical test times are labelled separately. The existing locked invitation and printed QR remain unchanged; no raw browser signature, IP, exact model, location or fingerprint is retained.
- 2026-12-21: shortened the sealed invitation's activity disclosure at the owner's request; the statement remains visible and activity collection is unchanged.
