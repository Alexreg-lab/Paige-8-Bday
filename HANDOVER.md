# Paige's 8th Birthday – RSVP page: handover

## Goal
Mobile-friendly RSVP page that matches Paige's hand-drawn invite. Guest types a name, taps
**Yes, I'll be there!** or **No, can't make it**, and Alex + Rosie get an email. Page is hosted
publicly, reachable via a QR code printed on the invite.

## Party details (all in index.html)
- Paige's 8th Birthday Party
- Sunday 4 October, 2:00–4:00pm
- Bounce Bayside, Frankston
- RSVP contact: Rosie 0406 072 580
- Emails to: alex@black-mail.com.au (To) and rosie@black-mail.com.au (CC)

## Status
DONE
- `index.html` – single self-contained file (~40 KB). Paige's drawings are cropped from the
  scan and inlined as base64 PNGs (transparent backgrounds). Bunting border, gradient heading,
  name field, Yes/No buttons, success/error states, honeypot anti-spam. Tested in a 390px
  viewport with Playwright. Fonts: Nunito + Caveat from Google Fonts (falls back gracefully).
- Email: posts JSON to `https://formsubmit.co/ajax/alex@black-mail.com.au` with
  `_cc: rosie@…`, `_subject`, `_template: table`, `_captcha: false`. No account/API key needed.
- `paige-rsvp-qr.png` – 888px, error-correction H, "Paige" label in centre, points to
  `https://paige.black-mail.com.au`. Verified it decodes.

NOT DONE (needs connectors / user action)
1. Hosting. Nothing is deployed yet. Options, pick one:
   a. GitHub Pages: public repo, upload index.html, Settings→Pages→main. Then custom domain.
   b. Vercel (connector available in Code): `create_git_project` from the GitHub repo, or
      `deploy_to_vercel` with index.html directly. (In chat I avoided pasting 55 KB of base64
      into a tool call by hand – in Code just read the file and deploy it.)
   c. Cloudflare Pages/Workers (connector available).
2. DNS: CNAME `paige` → host (GitHub: `<user>.github.io`; Vercel: `cname.vercel-dns.com`).
   The QR is already locked to https://paige.black-mail.com.au so the host can change freely.
   If a custom domain is NOT wanted, regenerate the QR with the real URL (scripts/make_qr.py).
3. FormSubmit activation: the first real submission triggers an activation email to alex@.
   Click the link once. Send a test RSVP after deploying and confirm both inboxes receive it.
   If the CC doesn't arrive, alternatives: set up a Gmail filter/forward, or swap FormSubmit
   for Web3Forms / a Cloudflare Worker + Resend (adds an API key).
4. Optional: photo of Paige in the QR centre → `python3 scripts/make_qr.py photo.jpg`.
5. Optional: store RSVPs somewhere (Supabase table via connector) so there's a list, not
   just emails. Easy to add: one extra fetch() in the button handler.

## Files
```
index.html            ← deploy this (the only file the site needs)
paige-rsvp-qr.png     ← put on the invite
HANDOVER.md
assets/invite-scan.jpeg      original scan (source of the drawings)
scripts/template.html        page source with {{swing}} {{puppy}} … placeholders
scripts/build_page.py        regenerates index.html from template + scan
scripts/make_qr.py           regenerates QR (text or photo centre)
```
To edit copy/layout: change `scripts/template.html`, run `python3 scripts/build_page.py`.
Don't edit index.html directly or the base64 blobs will make it painful.

## Design notes
Palette from the invite: pink #f28bb4, purple #b48cc8, blue #6cbbe6, lilac #a9a0d3, ink #5f5878.
Crop coordinates in build_page.py are tuned to this scan; if the drawings look off, nudge them.
White is knocked out at RGB>220 – lower it if paper texture shows through.

## Gotchas
- The invite says "4th of October" with no weekday; 4 Oct 2026 is a Sunday – check that's right.
- Keep `_captcha: false` or FormSubmit will redirect to a captcha page and the fetch will fail.
- The page works from `file://` for previewing, but FormSubmit only sends from a real origin.
