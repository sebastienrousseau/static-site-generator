#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Repair and check the links of the built API reference.

rustdoc copies a dependency's own doc comments into our pages when we
implement (or inherit) its traits, and a relative link in them points at
a page that only exists in that dependency's documentation. UPSTREAM
lists those links and where they really lead. Every other relative link
has to resolve to a file in the tree or a rule in `_redirects`, or the check fails.

Usage: docs-links.py <doc dir>
"""

import pathlib
import re
import sys
import urllib.parse

# `tracing`'s `WithSubscriber` docs link to `dispatcher#...`.
UPSTREAM = {
    'href="dispatcher#': 'href="https://docs.rs/tracing/latest/tracing/dispatcher/#',
}
CODE = re.compile(r"<(script|style)\b.*?</\1>", re.S)
HREF = re.compile(r'<a\b[^>]*?\shref="([^"]+)"')
EXTERNAL = re.compile(r"^(?:[a-z][a-z0-9+.-]*:|//|#)", re.I)


def repair(html):
    """Return `html` with the known upstream links made absolute."""
    for wrong, right in UPSTREAM.items():
        html = html.replace(wrong, right)
    return html


def redirected_paths(root):
    """The paths the host's `_redirects` file answers for."""
    rules = root / "_redirects"
    lines = rules.read_text(encoding="utf-8").splitlines() if rules.is_file() else []
    fields = (line.split("#")[0].split() for line in lines)
    return {f[0] for f in fields if len(f) >= 2}


def resolves(root, page, href, redirects):
    """Whether `href`, found on `page`, names a file or a redirect."""
    path = urllib.parse.unquote(urllib.parse.urlsplit(href).path)
    if not path:
        return True
    base = root if path.startswith("/") else page.parent
    target = (base / path.lstrip("/")).resolve()
    if not target.is_relative_to(root):
        return False
    if "/" + target.relative_to(root).as_posix() in redirects:
        return True
    return target.is_file() or (target / "index.html").is_file()


def broken_links(root, page, html, redirects):
    """The relative links on `page` that lead nowhere."""
    links = set(HREF.findall(CODE.sub("", html)))
    return sorted(
        link
        for link in links
        if not EXTERNAL.match(link) and not resolves(root, page, link, redirects)
    )


def main(argv):
    if len(argv) != 2:
        sys.exit(__doc__)
    root = pathlib.Path(argv[1]).resolve()
    pages = sorted(root.rglob("*.html"))
    if not pages:
        sys.exit(f"docs-links: no HTML pages under {root}")
    redirects = redirected_paths(root)
    failures = 0
    for page in pages:
        html = page.read_text(encoding="utf-8")
        fixed = repair(html)
        if fixed != html:
            page.write_text(fixed, encoding="utf-8")
        for link in broken_links(root, page, fixed, redirects):
            failures += 1
            print(f"{page.relative_to(root)}: broken link {link}")
    print(f"docs-links: {len(pages)} pages, {failures} broken links")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
