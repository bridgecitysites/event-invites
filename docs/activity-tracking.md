# Optional invitation activity tracking (R&D)

This is opt-in at the owner's direction, not a default behavior of the maker. Guests see a clear activity notice on the sealed invitation and a reminder after opening. The dashboard is hosted separately; the event intake is reachable by anonymous visitors, but accepts only validated write credentials. Dashboard reads require owner sign-in or the private dashboard access key. No viewing key is passed to the tracker.

## Events and data

- `view`: a visible page successfully decrypts a locked invitation with its valid QR/link key. Merely scanning a QR without loading the page, a link preview without a valid key, or a failed decryption is not a view.
- `open`: the guest taps Open the card. The event does not prove that the guest watched the whole animation or replied.
- Each record contains a random event identifier for retry deduplication, an opaque invitation identifier, event type and server timestamp. The updated disclosed client can also record allowlisted, broad device category, operating-system family, browser family and a link source tag. It does not record visitor names, location, IP address, exact device model, raw browser signature, persistent visitor identifiers, message content, RSVP, or the viewing key. Older records have no device or source details. Counts are events, not unique recipients.
- The dashboard reports dates/times in America/Regina and refreshes while open. No SMS or email alerts are configured.

## Future invitations and privacy

The intake accepts per-invitation write credentials derived server-side from a tracker master secret and the opaque invitation ID. Credentials must be included inside the AES-GCM encrypted payload only. Never commit the master secret, dashboard key, QR hash, personal details or original media. An authenticated owner must explicitly enable tracking for a future invitation; it is not automatically added by the maker. Keep the guest notice accurate, fail gracefully when the tracker is unavailable, and preserve the original locked QR destination. Trackers cannot identify who opened a particular link, and blocked network requests can cause missed events.

## Coarse activity context (2026-12-21)

The existing locked invitation now includes the expanded activity notice; no extra guest interaction is required. The dashboard displays only broad categories and marks confirmed tests separately. An optional query tag before the private hash (`?via=text`, `?via=qr`, or `?via=test`) labels the shared link; it does not establish how the visitor actually opened it. Existing printed codes remain unlabelled, and no extra source information can be inferred retroactively. The records cannot establish identity. Unknown and unavailable values remain unknown.
