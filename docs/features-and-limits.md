# What the app allows, and what it does not

## Allowed

| Area | What you can do | Limit |
|---|---|---|
| Message | Sender name, recipient name, headline, message, date and time, place, address, reply contact | The sender's name is always shown first |
| Card picture | PNG, JPEG, GIF, WebP; zoom and move sliders | A GIF prints as its first frame |
| Invitation picture | Same formats; becomes the page background and fades into the message card | GIF and WebP keep moving; 6 MB maximum |
| Card shapes | Rectangle, pirate ship, heart, dog bone, ticket | PNG with a see-through background and an optional cut line |
| QR size | Slider, with a dot-size meter | The code always sits on a white plate; warns under 0.5 mm per dot |
| Opening animation | Fireworks, confetti, gold coins, stage curtains, none, or your own GIF, picture, MP4 or WebM | Own file 6 MB (picture) or 8 MB (video); about 15 seconds or less |
| Animation zoom and position | Zoom 30 to 200 percent, move left or right, move up or down, and a Whole picture (no cropping) mode | Applies to your own animation only |
| Entrance styles | Zoom out, drop, pop, slide, rise, spin, flip, fade | Own animation only |
| Sound | Your own MP3, WAV, M4A or OGG, or a video's own sound | 3 MB, about 20 seconds; starts on the Open tap |
| Publish | One-click publish to the GitHub repo with your own token, then a live check | Token must be limited to this repo with Contents read and write; kept for the browser tab at most |
| Replies | Yes, Another time, Let me think, by prefilled text or email to the sender | The reply goes through the recipient's own phone, not through any server |
| After Yes | Address, Google Calendar link, `.ics` link, map link | |

## Not allowed, by design

- **No picture blended into the QR code.** It can make the scan fail. The code stays on a white plate.
- **No passwords, payments or app installs** on any invitation page. The FTC has warned that QR codes on unexpected packages can lead to scams, and this page must never look like one.
- **No fake urgency or social proof.** Only real dates and details; no invented countdown timers, counts or testimonials.
- **No storing of replies or personal data by the invitation maker.** Replies exist only in the sender's own messages. A specific invitation may opt into disclosed, minimal activity logging for R&D; see [activity-tracking.md](activity-tracking.md).
- **No selling.** This is a personal-use tool. Selling it would need the trust, privacy and legal work noted in [research-v018.md](research-v018.md).

## Privacy: what is public and what is not

- **Public in the repo:** the app, the docs, and the locked invitation files in `invites/`. A locked file is scrambled text. It holds no names, message, place, address, phone number or pictures that anyone can read.
- **Not in any repo:** your photos, videos, sounds, the printed card PNG, and the viewing code. The code lives only in the card's QR (after the `#`) and in the maker while it is open.
- **Still visible to the public:** that a file exists, its random name, its size and when it was uploaded (GitHub shows commit times). Nothing about who or what it is for.
- **Anyone who has the card can open the invitation.** If the card is photographed or passed on, so is access. Give it only to the person invited. Delete the file from `invites/` after the date.
- If the viewing code is lost (the card is gone), the file cannot be opened by anyone, including you. Make a new card.

## Known limits

- The reply number or email you type is shown to whoever opens the invitation. That is the point of the reply buttons.
- A shaped card still has to be cut by hand.
- iPhone videos can be HEVC, which some browsers cannot play. Convert to H.264 if a video will not play.
- Not yet checked on a real phone: scanning a printed card, sound, text and email buttons, large videos.

## Start point for your own opening animation

- A video can start anywhere up to 0.2 s before its end. A GIF can too, in a browser that has ImageDecoder (recent Chrome, Edge, Safari); in others the GIF starts at its beginning and the slider is hidden.
- A GIF that has only one frame has no start point.
- The start point is saved inside the locked file with the other animation settings.


## Keeping a printed card while editing (2026-12-18)

- Copy the code's address before you print. It holds the file name and the code that the QR carries.
- Later, on the Publish tab, paste it under "Printed the card already?", press Use, tick "Replace the page file already published under this name" and publish. The printed QR then opens the new details.
- The page file name and the code cannot change after printing. The card's picture, words and shape are printed and cannot change either; only what the invitation page shows can.
- Anyone with the address (it includes the code) can open the invitation, so keep it private.

## Digital sharing
Publish the locked page first. Send by text opens the device SMS composer with the private invitation URL; choose the recipient and send yourself. Share card and link opens the native share sheet, attaching the PNG where supported. Some apps discard attachments or text; check both before sending. Desktop fallback is copy address and download image. No delivery tracking, automatic messages or voice calls. The viewing code is a bearer secret: anyone receiving or forwarding the complete link can open it. Real Android/iOS tests pending.

## Optional invitation activity (2026-12-21)

When the owner explicitly enables tracking for an invitation, the page displays a notice, records a successful visible load and records a tap on Open the card. The private owner dashboard shows timestamps and totals. A view does not prove a physical QR scan or a particular recipient; no visitor names, IP addresses, locations, exact device models, raw browser signatures, fingerprints, persistent visitor identifiers, invitation wording, or QR keys are stored in the activity log. The updated disclosed invitation may send coarse device, operating-system and browser categories and a link label; they cannot identify a visitor or prove a physical QR scan. Ordinary invitations remain untracked.

## Declining an existing invitation (2026-12-21)

An individual published invitation can be customized with a red "No, thank you" reply below the ordinary choices. It prepares a polite reply for the recipient to send; selecting it neither sends an automatic message nor adds a tracking event. The default invitation maker still has the original three options.
