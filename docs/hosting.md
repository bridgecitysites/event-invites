# Hosting on GitHub Pages

The maker and the invitations are static files, so GitHub Pages hosts both.

## Setup

- Source: branch `main`, folder `/` (root).
- Address: `https://bridgecitysites.github.io/event-invites/`
- `.nojekyll` is in the root so Pages serves files as they are.

GitHub Pages sites are public on the web. On the free plan, Pages needs a public repository. If the repository is private, Pages needs a paid GitHub plan. Check Settings, Pages.

## Adding an invitation

1. In the maker, finish the card and download the **page file** (a name like `inv-xxxxxxxx.html`) and the **card PNG**.
2. In this repo, open the `invites/` folder, choose Add file, then Upload files, drop the page file in, and commit to `main`.
3. Wait a minute or two. Open `https://bridgecitysites.github.io/event-invites/invites/<file>.html` on your phone and check that it loads.
4. Print the card. The QR already points to that address because the maker defaults its address field to this folder when opened on the Pages site.

## Privacy

- Anyone with the exact address can open an invitation. File names are random and the folder has no index, and the pages carry `noindex`.
- If the repository is public, the files in `invites/` are readable by anyone who finds the repo. Do not upload anything you would not want a stranger to see, and remove old invitations after the date (delete the file).
- Delete an invitation by deleting its file from `invites/`.

## If hosting is moved

Any static host works. Upload the folder, then change the maker's "Web address of your folder" field to the new `invites/` address.
