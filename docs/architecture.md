# Architecture

Everything is in `index.html` (about 60 KB) plus `vendor/qrcode.js`. No build step, no framework.

## Two modes in one file

- **Maker mode:** the page opens normally. It builds the maker form, a live card preview (canvas) and a preview of the invitation.
- **Invite mode:** the page opens with a hash starting `#i` followed by base64url JSON. It renders the invitation from that data. This is the older link-only mode, still available when no picture, animation or sound is used and "page file" is unticked.

## Shared runtime

These functions are used by the maker (for previews) and are copied into every downloaded invitation file by `Function.toString`:

`el, enc, dec, clean, whenText, stamp, playFx, renderInvite`

- `clean(o)` keeps only these keys: `f` (from, the sender), `t` (to), `h` (headline), `m` (message), `d` (date and time), `p` (place), `a` (address, shown after Yes), `c` (contact for replies), `k` (reply kind, sms or mail), `x` (opening animation kind).
- `renderInvite(root, data, opts)` with `opts = {bg, fx, contained, autoOpen}` draws the sealed card, runs the opening animation on the Open tap, then shows the sheet with the picture fading into the white card, the message, date, place and the three replies.
- `playFx(host, kind, fixed, cust)` plays an opening animation. Built-in kinds are drawn on a canvas (fireworks, confetti, coins) or with panels (curtains). A custom animation is an image, GIF or video shown as an overlay with one of eight entrance and exit styles from the Web Animations API (`zoomout, drop, pop, slide, rise, spin, flip, fade`).
- The invitation sheet appears at `seconds * 1000 - 500` ms for a custom animation so the animation gives way to the card. Otherwise it appears 450 ms after the envelope burst.
- `prefers-reduced-motion` skips animations.

## Locked page file (current)

`buildLockedFile(o, bg, fx, keyText)` encrypts `{d, bg, fx}` with AES-GCM (128-bit key, random 12-byte IV, Web Crypto) and writes a self-contained HTML file with only the scrambled box `{iv, ct}`, the shared runtime functions, CSS and a small boot script. The boot script reads the key from `location.hash` (`#k` plus the base64url key), decrypts, then calls `renderInvite`. No key or a wrong key shows a plain "scan the card again" message. The key is `S.key` (16 random bytes), made when the maker opens; the QR is `folder + file name + "#k" + key`. The file name is `inv-` plus 8 random letters. The page also sets `referrer: no-referrer`.

Web Crypto needs a secure context (https or a local file), which GitHub Pages provides.

## Older plain page file (no longer used)

`buildInviteFile` is kept in the code for reference and for the link-only mode; the download button uses the locked file.

## Downloaded invitation file (older description)

`buildInviteFile(o, bg, fx)` returns one self-contained HTML file: the two inline CSS blocks (`<style id="s1">`, `<style id="s2">`), the shared functions, and a JSON blob `{d, bg, fx}` with `<` escaped. Pictures, animations, video and sound are inlined as data URIs. The file has `noindex,nofollow`. Its file name carries random letters so the address cannot be guessed.

The custom animation object `fx` is `{src, kind, vsound, mode, secs, style, audio, vol}`:
- `kind` is image or video, `mode` is full (fills the screen) or centered, `secs` is seconds on screen.
- `vsound` is true when a video has a sound track (found by scanning the bytes for `soun`, `A_OPUS`, `A_VORBIS` or `A_AAC`).
- `audio` is a separately uploaded sound (data URI), which replaces and mutes the video's own sound.
- Video plays from a Blob URL made from the data URI, with a muted retry if the browser refuses sound.
- Sound starts inside the Open tap handler (`new Audio(...)`), because phones need a tap first.

## Maker internals

- `SHAPES` (rect 1200x1800, ship 1200x1800, heart 1500x1400, bone 2100x800, ticket 1800x800 pixels at 300 dpi) each with a `path()` and a text layout. `ORDER` lists them for the picker.
- The card is drawn on a canvas. The QR sits on a white rounded plate with a 4-module quiet zone. The cut line is an inner-ring solid pink outline. The PNG is transparent outside the shape.
- Dot-size meter: millimetres per QR dot at the chosen size; warns under 0.5 mm (tight) and under 0.35 mm (too small).
- State object `S = {shape, cardImg, invSrc, fxSrc, fxKind, fxSound, audio, audioName, rid, fnEdited, fileMode}`.
- Pictures: PNG and JPEG are downscaled through a canvas; GIF and WebP originals are kept (limit 6 MB); video limit 8 MB; sound limit 3 MB.
- `currentUrl(o)` makes the QR address: in page-file mode it is `folder(base) + filename`, otherwise `base + "#i" + enc(o)`. On a `*.github.io` page the base field defaults to the page's own folder plus `invites/`.
- Downloads use `claude.use("downloads")` when running as a Claude artifact, and a plain anchor otherwise.

## Third-party pieces

- `vendor/qrcode.js`: qrcode-generator 1.4.4, MIT, vendored so nothing loads from a CDN.
- Google Fonts (Bricolage Grotesque, DM Sans): loaded by link; system fonts are the fallback. Invitation files link the same fonts.

## Rebuild checklist

1. Serve `index.html` and `vendor/` over HTTPS.
2. Open it; make a card; download the PNG and the page file.
3. Put the page file in `invites/`; wait for Pages to publish; scan the card.
