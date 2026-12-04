"""Figures: src/svg/<name>.svg (drawn) or src/img/<name>.png (cropped). Missing -> the DRAW spec as a text box."""
import base64, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
SPECS = {}
for f in (HERE / "content").glob("*.figs.json"):
    SPECS.update(json.loads(f.read_text(encoding="utf-8")))

class _Figs(dict):
    def __missing__(self, name):
        svg = HERE / "svg" / f"{name}.svg"
        png = HERE / "img" / f"{name}.png"
        if svg.exists():
            return lambda: svg.read_text(encoding="utf-8")
        if png.exists():
            b = base64.b64encode(png.read_bytes()).decode()
            return lambda: f'<img src="data:image/png;base64,{b}" style="max-width:100%;max-height:150mm">'
        spec = SPECS.get(name, {}).get("spec", name)
        return lambda: f'<div style="border:1px dashed #999;padding:8px;font-size:9pt">Diagram to draw: {spec}</div>'
ALL = _Figs()
