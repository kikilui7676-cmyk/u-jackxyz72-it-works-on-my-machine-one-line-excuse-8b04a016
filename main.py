"""One-line excuse entry: writes the line to entry.txt."""

import os
from pathlib import Path

PARTS = (
    "Because the feature flag here is on " "for exactly one user — me — ",
    "which I realised at 9:01 a.m., mid-demo, as our CEO clicked it ",
    'and I heard myself say "live for everyone."',
)


def main():
    out = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out.mkdir(parents=True, exist_ok=True)
    line = "".join(PARTS)
    assert len(line) <= 200
    (out / "entry.txt").write_bytes((line + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
