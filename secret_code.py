import re
from urllib.request import urlopen
import html
import sys


def print_unicode_grid(doc_url: str) -> None:
    """Fetch `doc_url`, parse table rows of (x, glyph, y), assemble and print grid."""
    resp = urlopen(doc_url)
    html_text = resp.read().decode("utf-8")

    rows = re.findall(r"<tr[^>]*>(.*?)</tr>", html_text, flags=re.S | re.I)
    points = []
    for row in rows:
        cells = re.findall(r"<(?:td|th)[^>]*>(.*?)</(?:td|th)>", row, flags=re.S | re.I)
        if len(cells) < 3:
            continue
        x_text = re.sub(r"<.*?>", "", cells[0]).strip()
        char_text = re.sub(r"<.*?>", "", cells[1]).strip()
        y_text = re.sub(r"<.*?>", "", cells[2]).strip()
        try:
            x = int(x_text)
            y = int(y_text)
        except Exception:
            continue
        ch = html.unescape(char_text) or " "
        points.append((x, y, ch))

    if not points:
        return

    max_x = max(p[0] for p in points)
    max_y = max(p[1] for p in points)
    width = max_x + 1
    height = max_y + 1

    grid = [[" " for _ in range(width)] for _ in range(height)]
    for x, y, ch in points:
        if 0 <= y < height and 0 <= x < width:
            grid[y][x] = ch

    for row in grid:
        print("".join(row))


if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else (
        "https://docs.google.com/document/d/e/2PACX-1vRPzbNQcx5UriHSbZ-9vmsTow_R6RRe7eyAU60xIF9Dlz-vaHiHNO2TKgDi7jy4ZpTpNqM7EvEcfr_p/pub"
    )
    print_unicode_grid(url)
