# Hosting on GitHub Pages

The maker and the invitations are static files, so GitHub Pages hosts both.

## Setup

Done 2026-12-10: the repository was made public (the free plan cannot publish Pages from a private repo) and Pages was switched on in Settings, Pages. Making the repo public and the first Pages save were done by the owner approving GitHub's confirmation.

- Source: branch `main`, folder `/` (root).
- Address: `https://bridgecitysites.github.io/event-invites/`
- `.nojekyll` is in the root so Pages serves files as they are.

GitHub Pages sites are public on the web. On the free plan, Pages needs a public repository. If the repository is private, Pages needs a paid GitHub plan. Check Settings, Pages.

## Adding an invitation, fastest way (Publish button)

1. In GitHub, Settings, Developer settings, Fine-grained personal access tokens, Generate new token. Resource owner: bridgecitysites. Repository access: **Only select repositories**, then `event-invites`. Permissions: **Contents: Read and write** (nothing else). Set an expiry (for example 90 days). If the organization asks for approval, approve it.
2. Open the live maker, finish the card, paste the token into "GitHub token", tick "Keep the token for this browser tab only" if you like, and press **Publish the invitation**.
3. When it says **Ready**, scan the card with your phone.

The token stays in the page and goes only to GitHub. Do not share it or paste it into chat. If it leaks, delete it in GitHub (Settings, Developer settings) and make a new one.

## Adding an invitation by hand (still works)

1. In the maker, finish the card and download the **page file** (a name like `inv-xxxxxxxx.html`) and the **card PNG**.
2. In this repo, open the `invites/` folder, choose Add file, then Upload files, drop the page file in, and commit to `main`.
3. Wait a minute or two. Open `https://bridgecitysites.github.io/event-invites/invites/<file>.html` on your phone and check that it loads.
4. Print the card. The QR points to that address, plus the viewing code after a `#`, because the maker defaults its address field to this folder when opened on the Pages site.

## Privacy

- Page files are locked (encrypted). The file in `invites/` is scrambled text; only the code in the card's QR opens it, and that code is never uploaded or sent to GitHub.
- File names are random and carry no names. Pages also carry `noindex`.
- What the public can still see: that a file exists, its size and its upload time.
- Keep photos, videos and sounds only on your computer. They are inside the locked file, not stored separately.
- Remove old invitations after the date (delete the file).
- Delete an invitation by deleting its file from `invites/`.

## If hosting is moved

Any static host works. Upload the folder, then change the maker's "Web address of your folder" field to the new `invites/` address.
