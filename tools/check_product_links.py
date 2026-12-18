"""Check linked GBC Photonics catalog pages for the exact module part number."""

import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


MODULES = Path(__file__).resolve().parents[1] / "data" / "modules"
CATALOG_URL = re.compile(r"https://gbcphotonics\.com/en/[a-z0-9-]+/([0-9]+)-[a-z0-9-]+\.html")
MAX_PAGE_BYTES = 2_000_000


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class ProductPage(HTMLParser):
    def __init__(self, product_id):
        super().__init__()
        self.description_id = f"product-description-short-{product_id}"
        self.description_depth = 0
        self.description = []
        self.canonicals = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "link" and "canonical" in (attributes.get("rel") or "").lower().split():
            self.canonicals.append(attributes.get("href"))
        if tag == "div" and (self.description_depth or attributes.get("id") == self.description_id):
            self.description_depth += 1

    def handle_endtag(self, tag):
        if tag == "div" and self.description_depth:
            self.description_depth -= 1

    def handle_data(self, data):
        if self.description_depth:
            self.description.append(data)


def check_product(http, url, product_id, expected_part):
    request = Request(url, headers={"User-Agent": "Transceiver-Compatibility-Review"})
    with http.open(request, timeout=16) as response:
        payload = response.read(MAX_PAGE_BYTES + 1)
    if len(payload) > MAX_PAGE_BYTES:
        return "page exceeded the size limit"

    page = ProductPage(product_id)
    page.feed(payload.decode("utf-8"))
    page.close()
    if page.canonicals != [url]:
        return "catalog page does not declare this canonical URL"
    description = "".join(page.description).split(maxsplit=1)
    if not description:
        return "part number missing from the product description"
    if description[0] != expected_part:
        return f"catalog lists {description[0]!r}, expected {expected_part!r}"
    return None


def main():
    http = build_opener(NoRedirect())
    verified = failed = skipped = 0
    for module_path in sorted(MODULES.glob("*.json")):
        module = json.loads(module_path.read_text(encoding="utf-8"))
        url = module.get("product_url")
        if not url or urlsplit(url).hostname != "gbcphotonics.com":
            skipped += 1
            continue

        product = CATALOG_URL.fullmatch(url)
        # Record IDs can replace dots with hyphens or uppercase template characters.
        part = module.get("part_number") or module.get("part_number_template") or module.get("id")
        if not product or not part:
            problem = "expected a canonical GBC Photonics product URL and an exact part number"
        else:
            try:
                problem = check_product(http, url, product[1], part)
            except (OSError, UnicodeError) as error:
                problem = f"could not verify the catalog page ({error})"

        if problem:
            failed += 1
            print(f"FAIL {module_path.name}: {problem}")
        else:
            verified += 1
            print(f"OK {part}: {url}")

    print(f"GBC Photonics product links: {verified} verified, {failed} failed, "
          f"{skipped} modules without a GBC Photonics product link")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
