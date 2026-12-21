# How it was built (2026-12-10)

The app was built in one afternoon (Saskatchewan time) in a chat between the owner and Claude, working for Bridge City R&D. This file records each request in order, so the reasoning survives.

## 0. The idea (15:02)

The owner wanted an app where a gift (flowers, a basket) carries a paper card with a QR code. Scanning it opens an invitation page for a date or other event. The appeal is the physical gift, so sending a link or text defeats the point. He asked R&D to think about ways to improve it without changing the core, and to find the quickest build.

R&D researched it and logged it as V-018: see [research-v018.md](research-v018.md). The main finding was that pieces exist already (QR video cards for flowers, QR RSVP pages) and that trust is the biggest problem, because the FTC has warned about QR codes on unexpected packages.

## 1. "Let's just build this as something for myself" (15:45)

The owner read the candid verdict (a small product, not venture-sized) and chose personal use: a way to make a sibling or relative feel the effort. That removed the selling questions and let the build be a single self-contained page.

**First version:** a maker page that writes the invitation and a 4 by 6 inch printable card with a QR, and an invitation page opened by the QR. Data lived in the link itself (`#i` plus base64url JSON), so nothing was stored anywhere.

## 2. Pictures, preview, animation, shapes (16:01)

The owner asked for:
- A card picture and a separate invitation-page picture (for example his brother's dog, or a family-trip collage).
- A smaller QR, or a picture blended into the code. Blending into the code was refused because it can break the scan, so the code sits on a white plate with a size slider and a dot-size meter instead.
- A preview of what the scanner sees.
- A grand opening animation that he can choose.
- Card shapes: a pirate ship plus three more, and keep the rectangle. Chosen: pirate ship, heart, dog bone, ticket.

**Decisions:** a long link with a picture inside is too dense for a QR, and the dog bone failed to decode that way. So the default became **page-file mode**: the maker downloads the invitation as its own small HTML file, and the QR carries only a short address to it. All five shapes then decoded in tests.

## 3. Blend and GIFs (16:55, 16:56)

- The invitation picture now fades into the white message square instead of sitting behind a plain white box.
- Uploads may be GIFs. The printed card uses the first frame, since paper cannot move.
- The owner can upload his own opening animation.

## 4. Sound and entrance styles (17:08)

- Own sound upload, with a volume slider and a Play test. It starts on the recipient's Open tap, because phones allow sound only after a tap.
- Eight entrance and exit styles for an uploaded animation: zoom out and fade, drop from the ceiling, pop and burst, slide, rise, spin, flip, fade. The invitation card appears as the animation leaves.

## 5. MP4 opening animation (17:16)

- MP4 and WebM uploads. The video's own sound is detected and used automatically. A separately uploaded sound replaces it and mutes the video. Seconds on screen are filled from the video length.

## 6. Move to this repo (17:25)

The owner asked for everything about the creation to be saved here, so it can be rebuilt from the repo, and for hosting through GitHub. This repo holds the source, the docs, the tests, and the hosted invitation files.

## 7. Privacy: nothing personal in the public repo (18:00)

Pages needs a public repo, but the owner does not want his details, his family's details or his phone number public. Decision: **lock the invitation page file.**

- The page file is encrypted in the browser (AES-GCM) before it is downloaded. Names, message, date, place, address, reply number, pictures, video and sound are all inside the lock. The public file is scrambled text.
- The key is made fresh for each card and printed in the card's QR code after a `#`. The part of a web address after `#` is never sent to GitHub or any server, so GitHub, search engines and strangers cannot read the invitation. Only a person holding the card can.
- The file name is now random (`inv-xxxxxxxx.html`). It used to contain the recipient's first name, which would have shown in a public file list.
- No code or the wrong code shows only "Please scan the card again."
- The app itself holds no personal data: the maker runs in the browser and stores nothing. Photos and originals stay on the owner's computer.

## 8. Zoom for the opening animation (18:10)

The owner found that his own GIF or video sometimes showed too zoomed in, because the "fills the screen" mode crops the picture to cover the phone. Added, for an uploaded animation: a **Zoom** slider (30 to 200 percent), **Move left or right** and **Move up or down** sliders (which part shows when it fills the screen), and a new display mode **Whole picture, nothing cropped**. When the picture is smaller than the screen (zoom under 100 or whole picture), it sits on a dark backdrop. Zoom is applied to an inner box so it does not clash with the entrance and exit styles.

## 9. Publish in one click (18:14)

The owner asked to skip uploading the file by hand (option 2 of [research-streamlining.md](research-streamlining.md)). Added a **Publish the invitation** button under the page-file download. It locks the file, sends it to GitHub's contents API as `invites/inv-xxxx.html` with the commit message `invite: add inv-xxxx.html` (no personal text), then checks the live address every 5 seconds and says **Ready** when it opens (up to 10 minutes). The owner's own fine-grained token (this repository only, Contents read and write, with an expiry) is typed into a password box; it is sent only to `api.github.com`, never written to a file or the commit, and can be kept for the current browser tab only (session storage), never in permanent storage. The repository and folder fields default from the page's own address. If the maker is opened from a different site (for example the Claude preview), it cannot check the live address and says so.

## Problems met and how they were fixed

| Problem | Fix |
|---|---|
| Link-mode QR too dense on small shapes; the bone did not decode | Page-file mode (short address) became the default |
| Cut line showed overlap lines on shapes made of several parts (bone, ship) | Draw the outline as an inner ring (erosion) so joined shapes give one clean line; the bone was rebuilt as a single outline from arcs |
| Heart text clipped at the tip | Shorter sub text, lines moved up |
| Ship looked like a box | Redrawn with two sails, mast, pennant and curved hull |
| Copy-reply button invisible (dark on dark) | CSS fix inside the white sheet |
| Double full stop in the date line | Strip a trailing full stop |
| Artifact preview sandbox blocks print, mailto and direct downloads, and its link is private | Declared the downloads capability; real use needs public hosting, which is why this repo and GitHub Pages exist |

## 10. Reorganizing the maker page, and a start point for the opening animation

Asked (6:30 pm, Dec 10): the page felt all over the place, because he had to scroll down to see what the guest sees and back up to edit the animation; and he wanted to choose where in an uploaded video or GIF the opening animation begins.

Decided:
- Five tabs on the left (Write, Pictures, Opening, Card, Publish) and a preview that stays in view on the right. The preview switches between the printed card and what the guest sees, and each tab picks the likely view. Changing a card setting shows the card, and changing anything else shows the guest view. On a phone the preview is reached with a floating Preview button, and "Back to editing" returns.
- Replay now starts the opening at once instead of waiting for a tap on "Open the card".
- Start point: a slider, "Start playing at", appears once a video or GIF with a known length is uploaded. A video seeks to that moment. A GIF is drawn frame by frame with ImageDecoder from the chosen moment, looping back to it. Seconds on screen follows the start point until he sets it himself. Without ImageDecoder a GIF always starts at its beginning, and the slider is hidden for it.
- The invitation page now ignores spaces in the code, because a link he pasted into his phone had picked up stray spaces. A space in the path itself still breaks the address; that has to be fixed in the link.

Checked: tests/smoke.py, tests/publish_test.py, and the new tests/start_point_test.py (a GIF and a video whose colours change over time; the colour shown first proves the start point). Not checked: a real phone, sound, and iPhone videos.


## 2026-12-18: print first, edit the details later

The owner was away from his computer and needed to print the card at once, but wanted to change what the invitation shows afterwards. The card's code (the part after `#k`) and the page file name were made new on every page load, so a printed QR could not be kept while editing. Decision: the maker can take an earlier card's address (file name and code), and Publish can replace the file already published under that name. Replacing is a tick box, off by default, so a file is never overwritten by accident. The code is still never saved or committed by the maker; the owner keeps the printed card's address himself.

## 2026-12-20 — digital delivery
Owner requested sending cards by text or phone. Added Send by text and Share card and link in the maker. Native share uses PNG plus private URL when supported, otherwise shares the URL. No automated sending, provider, or change to the encrypted runtime. Publish first. Phone and smoke tests pending.

## Restoring an existing printed card (2026-12-21)

The owner supplied the invitation details and the missing opening clip. A locked invitation was rebuilt at the original printed destination using the existing viewing code, with the supplied clip's matching audio and an animated invitation background after opening. The existing code and app security architecture remain unchanged; all personal details and media remain encrypted. No personal content or viewing code is recorded in this documentation.

## Optional activity dashboard (2026-12-21)

The owner requested knowing when a QR-linked invitation was viewed or opened for R&D and explicitly approved a public write-only intake with a private dashboard. The existing locked invitation was updated without changing its QR address, wording, or media. Tracking is disclosed on the guest page, records only minimal event data, and uses a separate per-invitation write credential encrypted inside the locked payload. The maker remains untracked by default. No QR key, personal invitation data or dashboard credentials are committed.

## 2026-12-21: Add a decline option to an existing card

The owner asked for a red decline option at the bottom of the already published invitation. Added a fourth choice, "No, thank you", below the previous three. It prepares a polite decline in the recipient's existing SMS or email workflow and does not send anything by itself. Only this invitation's runtime and CSS changed; the encrypted payload, viewing code, QR destination, activity logging and maker remain unchanged. The four reply paths passed an isolated runtime test; visual and real-phone testing were not performed, and the headless smoke suite could not launch its missing browser executable.

## Coarse browser context (2026-12-21)

The owner asked for additional information about invitation activity without new guest steps. The existing private dashboard was expanded with broad device/OS/browser category columns, tagged link labels, and a test filter. Only the previously authorised tracked invitation sends these categories after updating its guest notice; the default maker is unchanged. Exact models, raw user agents, IP addresses, location, fingerprints and persistent visitor identifiers are intentionally excluded. The five historical rows were preserved and retain null context, and confirmed owner/assistant tests are labelled by their known timestamps. The live dashboard migration, build, TypeScript check and isolated category tests succeeded. The live guest invitation was not opened for testing to avoid creating misleading activity.

## Shorter activity notice (2026-12-21)

The owner chose the concise activity statement for the sealed invitation. The visible notice was shortened without changing the disclosed analytics, the after-opening notice, the locked payload, the printed QR, or the dashboard. No live invitation was opened during verification.
