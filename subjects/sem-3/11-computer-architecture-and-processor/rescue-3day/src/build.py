"""Build the CAP 3-day rescue PDFs: content/dayN.md -> ../pdf/dayN.pdf.  usage: python build.py [day1 ...]"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[4] / "tools"))
sys.path.insert(0, str(HERE))
from study_pack_build import build  # noqa
from figures import ALL  # noqa
build(HERE, pack="CAP (ECE2108) · 3-day plan", combined="CAP-3-day-all.pdf", figures=ALL, extra_css=".src{color:#9ca3af;font-size:7.5pt} figure img{max-height:150mm;width:auto!important;max-width:100%} .answers h3{page-break-after:avoid} ol,ul,table,.box{break-inside:auto!important} li,tr{break-inside:avoid}", only=tuple(sys.argv[1:]))
