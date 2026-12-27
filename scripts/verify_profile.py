from pathlib import Path
import xml.etree.ElementTree as ET
import re
root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text()
svg = (root / "assets/engineering-footprint.svg").read_text()
ET.fromstring(svg)
for term in ["23 merged reviewer PRs", "26.1B combined displayed profile tokens", "94%", "RELEASE-EVIDENCE.md"]:
    assert term in readme, term
for term in ["10/10", "23", "26.1B", "94%"]:
    assert ">" + term + "<" in svg, term
for href in re.findall(r"\]\(([^)]+)\)", readme):
    if not re.match(r"^[a-z]+:", href, re.I) and not href.startswith("#"):
        assert (root / href.split("#", 1)[0]).exists(), href
assert "7.80B" not in readme + svg and "97.26%" not in readme + svg
print("PASS: profile metric wording, valid SVG and local asset references.")
