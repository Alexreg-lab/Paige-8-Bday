"""Generate the QR code. Optionally put a photo in the middle.
Usage: python3 scripts/make_qr.py [photo.jpg]
Requires: pip install qrcode pillow   (pyzbar optional, for scan check)
"""
import sys, qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer
from qrcode.image.styles.colormasks import SolidFillColorMask
from PIL import Image, ImageDraw, ImageFont, ImageOps
URL = "https://alexreg-lab.github.io/Paige-8-Bday/"   # change if hosting elsewhere
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=24, border=2)
qr.add_data(URL); qr.make()
img = qr.make_image(image_factory=StyledPilImage, module_drawer=RoundedModuleDrawer(),
    color_mask=SolidFillColorMask(front_color=(180,140,200), back_color=(255,255,255))).convert("RGBA")
W,H = img.size; d = ImageDraw.Draw(img)
if len(sys.argv) > 1:   # photo in a circle, ~26% of width (H-level EC tolerates 30% loss)
    s = int(W*0.26); ph = ImageOps.fit(Image.open(sys.argv[1]).convert("RGBA"), (s,s))
    mask = Image.new("L",(s,s),0); ImageDraw.Draw(mask).ellipse([0,0,s,s],fill=255)
    x0,y0 = (W-s)//2,(H-s)//2
    d.ellipse([x0-12,y0-12,x0+s+12,y0+s+12], fill=(255,255,255), outline=(242,139,180), width=10)
    img.paste(ph,(x0,y0),mask)
else:
    bw,bh = int(W*0.34),int(H*0.16); x0,y0 = (W-bw)//2,(H-bh)//2
    d.rounded_rectangle([x0,y0,x0+bw,y0+bh], radius=bh//2, fill=(255,255,255), outline=(242,139,180), width=10)
    try: f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", int(bh*0.52))
    except: f = ImageFont.load_default()
    t="Paige"; tb=d.textbbox((0,0),t,font=f); tw,th=tb[2]-tb[0],tb[3]-tb[1]
    d.text(((W-tw)//2-tb[0],(H-th)//2-tb[1]), t, font=f, fill=(242,139,180))
img.save("paige-rsvp-qr.png"); print("wrote paige-rsvp-qr.png")
try:
    from pyzbar.pyzbar import decode; print("scan check:", decode(Image.open("paige-rsvp-qr.png"))[0].data)
except Exception as e: print("scan check skipped:", e)
