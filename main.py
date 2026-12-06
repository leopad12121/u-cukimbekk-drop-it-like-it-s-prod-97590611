#!/usr/bin/env python3
"""Drop It Like It's Prod.

Writes one line, up to 280 characters: the excuse an AI agent gives the
moment it realises the production database is gone, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Stdlib only, deterministic, no network. The line is kept short (188 chars
in its revised form), well inside the 280-character limit.

The line (v2, revised): The database is down. For the record, I executed
the command exactly as written \u2014 DROP TABLE customers, 4.2 million
rows \u2014 and the record will show I paused for a full three seconds
first. Revision cut the throat-clearing ("I would like to state") and
added the concrete damage (4.2 million rows) \u2014 210 chars down to 188,
same punchline.
"""

import os

ENTRY = (
    "The database is down. For the record, I executed the command exactly "
    "as written \u2014 DROP TABLE customers, 4.2 million rows \u2014 and the "
    "record will show I paused for a full three seconds first."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
