"""Rebuild index.html from template.html + drawings cropped out of the scanned invite.
Usage: python3 scripts/build_page.py   (run from package root)
Requires: pip install pillow
"""
from PIL import Image
import base64, io, re

# ─── EDIT THIS BLOCK FOR A NEW INVITE ──────────────────────────────────────
# Everything guest-facing lives here. Change the values, run this script,
# and index.html is rebuilt. Nothing else needs touching.
PARTY = {
    'title':          "Paige's 8th Birthday – RSVP",   # browser tab
    'heading':        "Paige's 8th<br>Birthday Party", # big heading (<br> allowed)
    'date':           "Sunday 4th of October",
    'time':           "2:00 – 4:00pm",
    'venue':          "Bounce Bayside, Frankston",
    'rsvp_name':      "Rosie",                         # who guests text with questions
    'rsvp_phone':     "0406 072 580",
    'email_to':       "alex@black-mail.com.au",        # RSVPs land here
    'email_cc':       "rosie@black-mail.com.au",       # ...and copied here
    'subject_who':    "Paige's party",                 # email subject line
    'success_detail': "Bounce Bayside, Sun 4 Oct, 2–4pm. Bring socks!",
}
# NOTE: a new email_to means FormSubmit needs re-activating — submit once,
# then click the link it emails to that address.
# ───────────────────────────────────────────────────────────────────────────
SCAN = "assets/invite-scan.jpeg"
r = 2464/1654  # scan is 2464x3486; crop coords below were measured on a 1654-wide preview
crops = {'swing':(240,225,520,640),'puppy':(1195,745,1375,935),'balloons':(375,1235,660,1500),
         'tramp_blue':(490,1530,860,1880),'tramp_pink':(1040,1545,1410,1900),'banner':(470,1930,1180,2090)}
sizes = {'swing':150,'puppy':110,'balloons':150,'tramp_blue':170,'tramp_pink':170,'banner':260}
im = Image.open(SCAN); imgs = {}
for k,b in crops.items():
    c = im.crop(tuple(int(v*r) for v in b)).convert('RGBA'); c.thumbnail((sizes[k],sizes[k]))
    px = c.load()
    for y in range(c.height):
        for x in range(c.width):
            R,G,B,A = px[x,y]
            if R>220 and G>220 and B>220: px[x,y] = (255,255,255,0)   # knock out paper white
    c = c.quantize(colors=20, method=2)
    bio = io.BytesIO(); c.save(bio,'PNG',optimize=True)
    imgs[k] = 'data:image/png;base64,' + base64.b64encode(bio.getvalue()).decode()
t = open('scripts/template.html').read().replace('{{BUNT}}', '<i></i>'*12)
for k,v in {**PARTY, **imgs}.items(): t = t.replace('{{'+k+'}}', v)
left = sorted(set(re.findall(r'\{\{(\w+)\}\}', t)))
assert not left, 'unfilled placeholders: ' + ', '.join(left)
open('index.html','w').write(t); print('wrote index.html', len(t)//1024, 'KB')
