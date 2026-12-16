"""Write one short make.fun entry text to the output directory."""

import os
import sys
from pathlib import Path

TEXT = "Rain on the sill, one jar lit: 180 g soy wax, 14 g mahogany teakwood oil, CD-8 wick. Melt to 80 °C, stir 2 min at 65 °C, pour at 60 °C. Cure 5 days. Trim to 6 mm each burn and never leave it on the sill alone."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
