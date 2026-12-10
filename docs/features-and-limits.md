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
| Entrance styles | Zoom out, drop, pop, slide, rise, spin, flip, fade | Own animation only |
| Sound | Your own MP3, WAV, M4A or OGG, or a video's own sound | 3 MB, about 20 seconds; starts on the Open tap |
| Replies | Yes, Another time, Let me think, by prefilled text or email to the sender | The reply goes through the recipient's own phone, not through any server |
| After Yes | Address, Google Calendar link, `.ics` link, map link | |

## Not allowed, by design

- **No picture blended into the QR code.** It can make the scan fail. The code stays on a white plate.
- **No passwords, payments or app installs** on any invitation page. The FTC has warned that QR codes on unexpected packages can lead to scams, and this page must never look like one.
- **No fake urgency or social proof.** Only real dates and details; no invented countdown timers, counts or testimonials.
- **No storing of replies or personal data.** There is no server. Replies exist only in the sender's own messages.
- **No selling.** This is a personal-use tool. Selling it would need the trust, privacy and legal work noted in [research-v018.md](research-v018.md).

## Known limits

- The address is hidden until Yes only on screen. It is still inside the page file, so anyone who opens the file source can read it.
- Pictures, text and sound sit in a file on the public web. The random file name protects it only while nobody shares the link. Give the card only to the person invited.
- A shaped card still has to be cut by hand.
- iPhone videos can be HEVC, which some browsers cannot play. Convert to H.264 if a video will not play.
- Not yet checked on a real phone: scanning a printed card, sound, text and email buttons, large videos.
