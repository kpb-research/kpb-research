from pathlib import Path
import xml.etree.ElementTree as ET
import re
root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text()
svg = (root / "assets/engineering-footprint.svg").read_text()
ET.fromstring(svg)
for term in ["24 merged reviewer PRs", "28.5B combined displayed profile tokens", "10,124 displayed skill uses", "713 summed per-profile skills explored", "94%", "RELEASE-EVIDENCE.md"]:
    assert term in readme, term
for term in ["10/10", "24", "28.5B", "94%", "10,124"]:
    assert ">" + term + "<" in svg, term
for href in re.findall(r"\]\(([^)]+)\)", readme):
    if not re.match(r"^[a-z]+:", href, re.I) and not href.startswith("#"):
        assert (root / href.split("#", 1)[0]).exists(), href
print("PASS: profile metric wording, valid SVG and local asset references.")
