"""Render CROP figure specs (whole page, whitespace trimmed) -> src/img/<name>.png.  usage: python crops.py figs.json"""
import json, re, sys
from pathlib import Path
import pymupdf
from PIL import Image, ImageChops
ROOT = Path(__file__).resolve().parents[5]
OUT = Path(__file__).resolve().parents[1] / "src" / "img"
for name, v in json.loads(open(sys.argv[1], encoding="utf-8").read()).items():
    if v["kind"] != "CROP" or (OUT / f"{name}.png").exists():
        continue
    m = re.search(r"(\S+\.(?:pdf|jpe?g|png))\s+pages?\s*(\d+)", v["spec"], re.I)
    if not m:
        print("UNPARSED", name, v["spec"][:80]); continue
    p = Path(m.group(1)); p = p if p.is_absolute() else ROOT / p
    if not p.exists():
        cand = list((ROOT / "subjects/sem-3/11-computer-architecture-and-processor/exam-pack").glob(p.name + "*"))
        if not cand: print("NOFILE", name, p); continue
        p = cand[0]
    doc = pymupdf.open(p); pg = doc[int(m.group(2)) - 1]
    pix = pg.get_pixmap(dpi=130)
    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    bg = Image.new("RGB", img.size, (255, 255, 255))
    box = ImageChops.difference(img, bg).convert("L").point(lambda x: 255 if x > 30 else 0).getbbox()
    if box: img = img.crop((max(0, box[0]-10), max(0, box[1]-10), min(img.width, box[2]+10), min(img.height, box[3]+10)))
    img.save(OUT / f"{name}.png"); print("ok", name, img.size)
