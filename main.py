"""Count CSV fields per line: quoted commas do not split, "" is literal."""

import os
from pathlib import Path


def field_count(line: str) -> int:
    commas = 0
    in_quotes = False
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == '"':
            if in_quotes and i + 1 < len(line) and line[i + 1] == '"':
                i += 2
                continue
            in_quotes = not in_quotes
        elif ch == "," and not in_quotes:
            commas += 1
        i += 1
    return commas + 1


def main() -> None:
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    name = sorted(p.name for p in input_dir.iterdir())[0]
    text = (input_dir / name).read_text(encoding="utf-8")
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    output_dir.mkdir(parents=True, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    (output_dir / out_name).write_text(
        "".join(f"{field_count(line)}\n" for line in lines), encoding="utf-8"
    )


if __name__ == "__main__":
    main()
