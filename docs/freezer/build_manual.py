"""Builds docs/freezer/<version>/manual.html with Paulo's builder (SrMouraSilva/plugins-lv2 212147e), unchanged.

    python build_manual.py <Paulo's tools/manual folder>
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, sys.argv[1])
import build_manual_html as b

docs = Path(__file__).resolve().parent
config = json.loads((docs / "manual.json").read_text(encoding="utf-8"))
page = b.render((docs / "manual.md").read_text(encoding="utf-8"), docs, config, "freezer")
# The pictures are 906 px wide (3x): shown at half that, so they are sharp on high-density screens
assert page.count("<figure><img") == 7
page = page.replace("<figure><img", '<figure style="max-width:453px"><img')
page = page.replace("</style>", ".annotated .stage { max-width: 453px; margin: 0 auto; }\n.hero-art { max-width: min(100%, 387px); }\n</style>", 1)
out = docs / config["version"].lstrip("v") / "manual.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page, encoding="utf-8")
print(f"{out}: {len(page) // 1024} KB")
