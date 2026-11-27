"""One Word From Your Ex — make.fun bounty
Slug: u-brave-eagle-12-one-word-from-your-ex-cfd97ba2
Prize: $2, deadline Sat 28 Nov 2026 19:00 WIB (28 Nov 2026 12:00 UTC)
Limit: exactly one word (sealed gate: UTF-8 text of 1 to 24 characters,
not only white space)

Writes the entry text to /output/entry.txt (override with ENTRY_OUTPUT
for local testing). Deterministic, no network, no randomness, no I/O
other than the single output file. The file is exactly the entry text,
no trailing newline.

Why "k": the single letter that ends a conversation — no argument, no
goodbye, just the coldest reply in the language. One letter, maximum
sting, nothing left to explain.
"""

import os
from pathlib import Path

TEXT = 'k'  # 1 character, 1 word — inside the sealed 1-24 gate.


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
