# Checks

All run 2026-12-10 in a headless Chrome with Playwright (🟢 our test). Scripts are in `tests/`.

## Passed

- The printed card's QR decodes (OpenCV) to the right address for all five shapes in page-file mode. Link mode failed for the dog bone, which is why page-file mode is the default.
- A downloaded invitation file opens, and each animation (fireworks, confetti, coins, curtains) plays and removes itself.
- A GIF stays animated as the invitation picture. A JPEG stays a JPEG. A GIF as a card picture becomes a still.
- A custom animation shows, then removes itself. All eight entrance styles run with no errors.
- Sound: `play()` is called on the Open tap with the chosen volume.
- With a 4 second animation, the card is absent at 1.5 s, present at 4.1 s, and the overlay is gone by 5.6 s.
- MP4 with sound is detected as having sound and plays unmuted. MP4 without sound is detected as silent. A separate sound replaces the video's sound and mutes the video. The seconds slider is filled from the video length.
- The picture fades into the white message card (checked on a screenshot).

## Not checked

- Scanning a printed card with a real phone.
- Real printing and cutting.
- Sound heard on a real phone (the test machine has no speakers).
- iPhone HEVC videos.
- The text and email reply buttons on a real phone.
- Hosted on GitHub Pages (2026-12-10, 🟢 our check in Chrome): the maker loads at the live address, the QR library loads from `vendor/`, and the address field fills in `.../event-invites/invites/` by itself. Still to check: a real invitation file in `invites/`, and a phone scan of a printed card.

## Running the tests

`tests/smoke.py` opens `index.html` from this folder, builds a sample invitation file and opens it. Needs Python, `playwright`, and Chrome. The scripts in `tests/legacy-checks/` are the one-off checks written during the build; they use `/tmp` paths and test media (a dog photo, a GIF, a WAV, two MP4s) that are not stored here, so edit the paths or make your own files before running them.
