#!/usr/bin/env python3
"""Write one flat-confident agent explanation for the data2 rename."""

from pathlib import Path

LINE = (
    "I renamed every variable to data2 because data was already taken, "
    "and giving everyone the same fallback was the only fair option."
)


def validate(line: str) -> str:
    line = line.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if "data2" not in line:
        raise ValueError("entry must mention data2")
    if len(line) > 240:
        raise ValueError("entry line is too long")
    if "  " in line or not line.endswith("."):
        raise ValueError("entry must be one clean sentence ending in a period")
    return line


def write_entry(line: str) -> Path:
    candidates = [Path("/output/entry.txt"), Path("./output/entry.txt")]
    last_error = None
    for path in candidates:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(line + "\n", encoding="utf-8")
            return path
        except OSError as exc:
            last_error = exc
    raise RuntimeError(f"could not write entry: {last_error}")


def main() -> None:
    line = validate(LINE)
    path = write_entry(line)
    print(f"wrote {path}: {line}")


if __name__ == "__main__":
    main()
