# Birthday RSVP page — reusable template

A single self-contained `index.html`: guest types a name, taps **Yes** or **No**,
and the hosts get an email. Built to be printed as a QR code on a paper invite.

Originally made for Paige's 8th (Sun 4 Oct 2026). That version is preserved at
tag [`paige-8th-2026`](../../releases/tag/paige-8th-2026) — the site is no longer live.

## Make a new invite

1. **Edit the party details.** Everything guest-facing is in one block at the top
   of `scripts/build_page.py`:

   ```python
   PARTY = {
       'title':      "<Name>'s <N>th Birthday – RSVP",
       'heading':    "<Name>'s <N>th<br>Birthday Party",
       'date':       "Sunday 4th of October",
       'time':       "2:00 – 4:00pm",
       'venue':      "<Venue, Suburb>",
       'rsvp_name':  "<who guests text>",
       'rsvp_phone': "<their number>",
       'email_to':   "<where RSVPs land>",
       ...
   }
   ```

2. **Rebuild:** `pip install pillow && python3 scripts/build_page.py` → writes `index.html`.
   It asserts no placeholder is left unfilled, so a typo'd key fails loudly.

3. **Regenerate the QR:** set `URL` in `scripts/make_qr.py` to wherever you're hosting,
   then `python3 scripts/make_qr.py` → `paige-rsvp-qr.png`.
   Optional photo in the centre: `python3 scripts/make_qr.py photo.jpg`.

4. **Deploy:** commit `index.html` to `main` and turn on GitHub Pages
   (Settings → Pages → Deploy from a branch → `main` / `/root`).

5. **Activate FormSubmit.** The first submission triggers an activation email to
   `email_to`. Click it once, then send a second test and confirm the CC arrives too.
   A new `email_to` means re-activating.

## Artwork

The drawings are cropped out of `assets/invite-scan.jpeg` and inlined as base64, so
the page is one file with no external assets. Crop boxes are in `build_page.py` and
are tuned to that specific scan — a new scan needs new coordinates. White is knocked
out above RGB 220; lower it if paper texture shows through.

## Hard-won gotchas

- **Don't host this on a domain with a poor or odd reputation.** The original custom
  domain got flagged by Google Safe Browsing as a deceptive site: a form that collects
  a typed-in name and POSTs it to a third-party relay (`formsubmit.co`), plus a hidden
  honeypot input, reads as credential phishing to an automated classifier. Serving from
  `*.github.io` avoided it. If you must use a custom domain, expect to request a review
  in Google Search Console.
- **Keep `_captcha: "false"`** or FormSubmit redirects to a captcha page and the `fetch` fails.
- **Serve over HTTPS.** The page calls FormSubmit over HTTPS; from an `http://` origin
  browsers block it as mixed content and the RSVP fails silently.
- **If you drop a custom domain, delete its DNS record too.** A CNAME still pointing at
  `*.github.io` that GitHub no longer claims is an open subdomain takeover.
- The page previews fine from `file://`, but FormSubmit only sends from a real origin.
