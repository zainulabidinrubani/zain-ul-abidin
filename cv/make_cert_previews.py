"""Turn the certificate PDFs and PNGs in certificates/ into small web previews.

Run:  /tmp/pdfenv/bin/python cv/make_cert_previews.py
Out:  certificates/preview/<slug>.jpg  (white border trimmed, 1100 px wide)
"""
import os
import pymupdf
from PIL import Image, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CERT = os.path.join(ROOT, "certificates")
OUT = os.path.join(CERT, "preview")
os.makedirs(OUT, exist_ok=True)

# source file -> slug
SOURCES = {
    "Zain_Ul_Abidin_Certificate.pdf": "genai-mastermind-outskill",
    "certificate-BTA-2026-751FE4.png": "genai-bta-751fe4",
    "certificate-BTA-2026-EB69EC.png": "prompt-bta-cpe",
    "DSTP_Certificate_ 2GXCXSYMK.pdf": "ai-python-dstp",
    "certificate-BTA-2026-62F835.png": "rag-bta-62f835",
    "11041417_11389491_1794846389570.pdf": "jira-intro",
    "11046763_11389491_1794948423082.pdf": "jira-agile",
    "certificate_bc240415072.pdf": "cpp-cisco",
}


def trim(im, pad=6):
    """Cut the flat white margin around a scan."""
    rgb = im.convert("RGB")
    bg = Image.new("RGB", rgb.size, (255, 255, 255))
    diff = ImageChops.difference(rgb, bg).convert("L").point(lambda v: 255 if v > 12 else 0)
    box = diff.getbbox()
    if not box:
        return rgb
    l, t, r, b = box
    l, t = max(0, l - pad), max(0, t - pad)
    r, b = min(rgb.width, r + pad), min(rgb.height, b + pad)
    return rgb.crop((l, t, r, b))


def save(im, slug):
    im = trim(im)
    w = 1100
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    path = os.path.join(OUT, slug + ".jpg")
    im.save(path, "JPEG", quality=86, optimize=True, progressive=True)
    print(f"{slug:28s} {im.width}x{im.height}  {os.path.getsize(path)//1024} KB")


for name, slug in SOURCES.items():
    src = os.path.join(CERT, name)
    if not os.path.exists(src):
        print("MISSING", name)
        continue
    if name.lower().endswith(".pdf"):
        doc = pymupdf.open(src)
        pix = doc[0].get_pixmap(dpi=200)
        im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    else:
        im = Image.open(src).convert("RGB")
    save(im, slug)
