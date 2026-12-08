"""Best AI Shorts Formula (v2) -- make.fun entry.

Writes the replacement formula to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), following the kit protocol for
program/v1 competitions. Standard library only.
"""

import os

ENTRY = (
    "Hook 0-2s: log '02:00 STAKE', VO '3 moves\u20141 failed.' "
    "Loop: which? Caps: 3-word mono low, yellow time red FAIL. "
    "Map: 2-8 stake,8-14 swap,14-20 claim, RE-HOOK 'ERROR 05:00',"
    "20-26 autopsy,26-30 balance now; Tomorrow: new error? "
    "Tools: Runway+11Labs+CapCut 9:16 30fps. Locks carry."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 1-280 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
