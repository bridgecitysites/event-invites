# Research note: scan-to-invite gift card (V-018, 2026-12-10)

Copied from Bridge City R&D (`ventures/ideas.md`). Written before the build. It covers whether the idea exists, the trust problem, ideas, costs and a candid view. The owner then chose to build it for personal use only, so the selling questions below are parked.

Tags: `agency`, `shop`, `webforge`. Nothing here was tested by us. Marks: 🟡 a source says it, 🔴 R&D judgement or not checked.

**Does it exist? In pieces, yes.**
- 🟡 QR cards on flowers and gift boxes are already sold, but for video or voice messages. VidDay's VideoGreet puts a QR card (or access code) in the box ([VidDay](https://www.vidday.com/post/how-to-add-video-messages-to-flower-deliveries)), Prestige Flowers prints a video or voice message on the card for free ([PR Newswire](https://prnewswire.com/news-releases/prestige-flowers-brings-people-closer-with-its-new-free-personalised-video-card-feature-301622467.html)), and Livstick, QR Message, Moonpig, CEWE and Hallmark do versions of it ([Livstick](https://livstick.com/solutions-for-flowers), [Moonpig](https://moonpig.com/us/personalised-cards/video-cards/)).
- 🟡 QR codes on printed invitations that open an RSVP page are standard: RSVPify says guests scan and reply with no app, and Evite and Paperless Post run the same online-invite model ([RSVPify](https://rsvpify.com/?p=45635), [Bitly on Evite](https://bitly.com/blog/evite-qr-code/)).
- 🟡 Romantic versions exist at small scale. LoveMemo is a phone app that builds a private romantic page and a printable QR card ([DEV](https://dev.to/jxnata/i-built-a-romantic-app-to-surprise-my-wife-see-what-i-learned-from-it-16b2)). BeMyV makes a playful Valentine invite you send as a link and shows the Yes or No reply ([App Store](https://apps.apple.com/us/app/bemyv/id6758558628)). OurVibes opens card messages and invitations from a code ([App Store](https://apps.apple.com/kw/app/ourvibes/id6449023024)).
- 🔴 What I did not find (a search is not proof): a product sold as the full set, gift plus card plus date invitation plus RSVP back to the sender. The core is a small step for the video-card companies, so the moat is thin.

**The biggest problem is trust.**
- 🟡 The FTC has warned that a QR code on an unexpected package could lead to a phishing site ([NBC News](https://www.nbcnews.com/news/amp/rcna221345), [NC IT](https://it.nc.gov/blog/2026/02/09/alert-raleigh-new-york-fancy-qr-codes-make-quishing-more-dangerous)). A gift with a mystery QR code is exactly that picture.
- 🟡 A vendor survey of 188 million scans found 58% of consumers think QR codes are safe and 14% had met a QR scam ([Uniqode, 2026](https://www.uniqode.com/blog/qr-code-security/qr-code-scams-and-how-you-can-protect-yourself)). Vendor data, so treat it as a rough signal.
- 🔴 Ways to fix it without losing the surprise: the sender's first name and a private hint printed on the card in words; a short plain web address printed under the code; the page asks for no password, payment or app install; the page opens with the sender's name; and the person who gave the gift is expected, since the flowers come with a real delivery.

**Ways to make it better without changing the core (🔴 R&D judgement).**
1. **Reply, not just read.** Yes, Not that time (pick another), or Let me think. The answer goes privately back to the sender.
2. **Safety for first dates.** Show the exact address only after a Yes, and suggest public places. Keep the page unlisted, with an unguessable address and no search indexing, and expire it after the date.
3. **Edit after printing.** A dynamic QR code is a short link that redirects, so the sender can change the time or place after the card is printed ([DEV](https://dev.to/flob95/it-started-with-a-birthday-present-why-i-built-an-open-source-qr-code-generator-394i)).
4. **Layers.** Card, then scan, then a short video or voice note from the sender, then the invitation. The video-card companies already prove people like this step.
5. **Calendar and map in one tap** after a Yes, plus a reminder the day before.
6. **A fallback for people who won't scan:** a short code to type. NFC is optional only: about 20% of phones lack it, and tags cost $0.50 to $2.00 each ([Uniqode](https://www.uniqode.com/blog/qr-code/qr-code-alternatives)). A vendor survey says users who try NFC like it ([NFC Forum via Digital Transactions](https://www.digitaltransactions.net/news/story/Once-They-Use-It_-Consumers-Favor-NFC-Over-QR-Codes_-NFC-Forum-Survey-Says)).
7. **A keepsake afterwards:** the page turns into a thank-you with the date's photo.
8. **More than dates:** apologies, proposals, surprise trips, birthday parties and a multi-stop scavenger hunt, each a template on the same engine.

**Quickest build that keeps quality.**
- 🟡 Static assets on Cloudflare Pages are free and unlimited, Workers' free plan allows 100,000 requests a day, and Workers KV's free plan allows 100,000 reads and 1,000 writes a day with 1 GB of storage ([Pages pricing](https://developers.cloudflare.com/pages/functions/pricing/index.md), [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/index.md), [KV limits](https://developers.cloudflare.com/kv/platform/limits)). That is enough for a pilot of hundreds of invites at no hosting cost.
- 🔴 Build plan: a mobile web page, not an app, so there is no app-store wait. One creator form (message, date, time, place, sender name, optional voice or video), one unguessable short link per invite, a QR made in the browser with an open-source library, a print-ready card (PDF) with the QR, the sender's first name and the short address, and RSVP stored in KV and sent to the sender by email. Claude could build a first working version in a day or two; that is an estimate, not a measured time.
- 🔴 Not checked yet: email and text delivery services and their free tiers, payment (Stripe) in Canada, print-on-demand partners, and privacy duties under PIPEDA for storing names, addresses and replies. Each needs a short check before any build.

**Who would pay, and how (🔴 not tested).**
- 🟡 Saskatchewan gift baskets and flower bundles mostly run about $35 to $50, with premium ones at $75 to $120 ([Groupon](https://www.groupon.com/local/saskatchewan/flowers-sweets-and-gift-baskets)). A card add-on at a few dollars would be a small share of the basket price. The price itself is 🔴 untested.
- 🟡 Saskatoon has many florists and basket makers (Quinn & Kim's, Creative Compliments and others), and some give same-day delivery for orders placed before about 2 PM ([Tourism Saskatchewan](https://www.tourismsaskatchewan.com/listings/2440/quinn-and-kims-flowers), [Three Best Rated](https://threebestrated.ca/florists-in-saskatoon-sk)).
- 🔴 Two routes: (a) sell it to the sender, per invite, with a basket from any shop; (b) sell it to florists and gift shops as an add-on at checkout, which fits the agency and Web Forge (a florist's site gets a "Add a date invitation" option). Route (b) is the better fit for Bridge City, because shops already have the gift and the delivery.

**Candid view (🔴).** A good small product or a feature to give florists, not a venture-sized app. The video-card companies could copy it in a month, so speed and the florist relationships are the edge, not the technology. Best first move is a hand-made test, then decide.

**Cheapest test (owner runs it, R&D spends nothing).** Make 5 cards by hand for real occasions: a card design, a one-page invite on any free page builder, and a free static QR. Give them with real gifts to people who know the sender. Count how many scan and how many reply. If fewer than 3 of 5 scan, the format fails before any build.

**Open questions for the owner.** Which first use: dates, or broader (parties, proposals)? Sold to senders or to florists? Is a first date with a stranger in scope, or only people who already know each other (this changes the safety work)?
