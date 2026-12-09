#!/usr/bin/env python3
"""Madam Moiselle perfume, DIY 'inspired by' recipe.

Writes one short recipe to /output/entry.txt: the public scent notes
(top bergamot and mandarin; heart Turkish rose and jasmine; base
patchouli and vanilla), proportions, maceration and a safety note.
Stdlib only; no network.
"""

import os

ENTRY = (
    "Mix 10 drops bergamot, 8 mandarin, 12 Turkish rose, 6 jasmine, "
    "4 patchouli, 3 vanilla in 30ml alcohol; macerate 48 hours, "
    "strain, patch-test your wrist."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
