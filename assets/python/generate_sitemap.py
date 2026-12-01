from pathlib import Path
from urllib.parse import quote
import xml.etree.ElementTree as ET

# Website base URL
BASE_URL = "https://joymahapatra.github.io"

# Repository root (two levels above the script directory)
ROOT = Path(__file__).resolve().parents[2]

# Directories to exclude from sitemap
EXCLUDE_DIRS = {
    ".git",
    ".github",
    "assets",
    "node_modules",
    "templates",
    "includes",
    "_site"
}

# Files to exclude from sitemap
EXCLUDE_FILES = {"404.html"}

# Collect unique URLs
urls = set()

for file in ROOT.rglob("*.html"):
    relative = file.relative_to(ROOT)

    # Skip excluded directories
    if any(part in EXCLUDE_DIRS for part in relative.parts):
        continue

    # Skip excluded files
    if file.name in EXCLUDE_FILES:
        continue

    # Convert index.html to canonical directory URL
    if file.name == "index.html":
        path = relative.parent.as_posix()
        path = "" if path == "." else path + "/"
    else:
        path = relative.as_posix()

    urls.add(f"{BASE_URL}/{quote(path)}")

# Create XML sitemap
urlset = ET.Element(
    "urlset",
    xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
)

for url in sorted(urls):
    entry = ET.SubElement(urlset, "url")
    ET.SubElement(entry, "loc").text = url

# Format and save XML
tree = ET.ElementTree(urlset)
ET.indent(tree, space="    ")

output_file = ROOT / "sitemap.xml"

tree.write(
    output_file,
    encoding="utf-8",
    xml_declaration=True
)

print(f"Generated sitemap.xml with {len(urls)} URLs.")
print(f"Saved to: {output_file}")

