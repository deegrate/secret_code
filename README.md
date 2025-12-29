# secret_code

Minimal script to fetch a published Google Doc that lists Unicode characters with x,y coordinates and print the assembled 2D character grid.

Usage
-----

Run directly:

```bash
python3 secret_code.py
```

Or pass a different published-doc URL:

```bash
python3 secret_code.py https://docs.google.com/document/d/e/<id>/pub
```

Description
-----------

`print_unicode_grid(doc_url)` fetches the document, parses table rows assumed to contain `x`, `glyph`, `y`, and prints the assembled grid to stdout.

License: MIT
