# Research: making "download, then it is live" faster (2026-12-10)

Question from the owner: can the invitation go online the moment it is downloaded, without uploading it to `invites/` on GitHub by hand? Marks: 🟡 a source says it, 🔴 R&D judgement, not tested.

## Facts found

- 🟡 GitHub's REST API can create or update a file in a repository with one request, and it works with a fine-grained personal access token that has "Contents" write permission ([GitHub docs](https://docs.github.com/en/rest/repos/contents)).
- 🟡 The API allows requests from any web page (CORS with `Access-Control-Allow-Origin: *`), so the maker page could call it directly ([GitHub docs](https://docs.github.com/en/enterprise-cloud@latest/rest/using-the-rest-api/using-cors-and-jsonp-to-make-cross-origin-requests)).
- 🟡 GitHub recommends fine-grained tokens over classic ones, and says tokens are like passwords ([GitHub docs](https://docs.github.com/en/rest/authentication/keeping-your-api-credentials-secure)).
- 🟡 Pages limits: published site at most 1 GB, source repo recommended 1 GB, soft bandwidth 100 GB a month, soft limit of 10 builds an hour, and a deployment that takes over 10 minutes times out ([GitHub docs](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)). A test build elsewhere took about 37 seconds ([a user report](https://levelup.gitconnected.com/github-pages-free-plan-the-three-limits-nobody-reads-3a4f4ad4dcb7)); GitHub says changes can take up to 10 minutes to appear ([GitHub help](https://help.github.com/articles/what-is-github-pages)).
- 🟡 Cloudflare Pages drag and drop takes a folder or zip, up to 1,000 files and 25 MiB per file, and is still a manual drag ([Cloudflare](https://developers.cloudflare.com/pages/get-started/direct-upload/), [Vercel comparison](https://vercel.com/kb/guide/vercel-drop-vs-cloudflare-direct-upload)). Vercel Drop is the same idea. Neither removes the manual step.

## Options

| # | Option | Steps for the owner | Cost | Risk |
|---|---|---|---|---|
| 1 | Today: download, then upload to `invites/` in GitHub | About 5 clicks | Free | None |
| 2 | **Publish button in the maker** that commits the locked file through the GitHub API | Paste a token once, then one click | Free | The token (see below) |
| 3 | Text-only invitation in the card's own link, no file at all | Zero upload | Free | No pictures, video or long text; the QR gets dense |
| 4 | Send the file to Claude in chat and ask for it to be committed | One message | Free | Needs a chat session |
| 5 | Drag the folder to Cloudflare or Vercel instead of GitHub | Still a drag | Free | New account, no gain |
| 6 | A small server (Cloudflare Worker) that accepts uploads | Zero after set-up | Free tier | New account, a secret to guard, more to maintain |

## Recommendation (🔴)

Option 2, with a "go live" check. After one click the maker commits `invites/inv-xxxx.html`, then shows "Publishing" and checks the live address every few seconds until it opens, then says "Ready, scan the card now". The wait is the Pages build, which is usually under a few minutes.

Keep option 3 as the shortcut for text-only cards.

## The token problem (the part to decide)

- The token would let the page write to this repo. Make it a **fine-grained token for this one repo only, Contents write only, and set to expire** (for example in 90 days).
- All `github.io` pages under `bridgecitysites.github.io` share one browser origin. Browser storage on that origin could in theory be read by any other page the organization hosts there. Today that is only this repo. 🔴 Safer: keep the token in memory only (paste it each session), or store it encrypted with a passphrase typed each time.
- The token is typed by the owner into the page. It is never sent to Claude or written in a file in the repo.
- Because invitation files are locked, even a stolen token does not expose invitation contents. It could still add or delete files in the repo, which is why it must be limited to this repo and expire.

## Other points

- 🔴 Each invitation file adds to the repo, and deleting it does not shrink the history. An invitation with an 8 MB video is about 11 MB once locked and encoded, so roughly 90 such invitations would reach the 1 GB recommended size. Plain pictures are much smaller.
- 🔴 Pages is for personal projects like this one, not for running a business; this stays personal use.
