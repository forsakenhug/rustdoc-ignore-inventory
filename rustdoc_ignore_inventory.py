"""Find ignored Rust examples in line docs and Markdown without building."""
import argparse
import re
from pathlib import Path

DOC = re.compile(r"^\s*(?:///(?!/)|//!)[ ]?(.*)$")
FENCE = re.compile(r"^[ ]{0,3}(`{3,}|~{3,})(.*)$")
RUST = {"rust", "ignore", "no_run", "should_panic", "compile_fail", "allow_fail", "standalone_crate"}


def inventory(lines, rust_source):
    fence = None
    for line_number, line in enumerate(lines, 1):
        if rust_source:
            doc = DOC.match(line)
            if not doc:
                fence = None
                continue
            line = doc[1]
        mark = FENCE.match(line)
        if not mark:
            continue
        delimiter, info = mark.groups()
        if fence:
            if delimiter[0] == fence[0] and len(delimiter) >= len(fence) and not info.strip():
                fence = None
            continue
        fence = delimiter
        if delimiter[0] == "`" and "`" in info:
            fence = None
            continue
        tokens = [t for t in re.split(r"[,\s]+", info.strip()) if t]
        if not tokens:
            continue
        first = tokens[0]
        if first not in RUST and not first.startswith(("edition", "ignore-")):
            continue
        ignores = [t for t in tokens if t == "ignore" or t.startswith("ignore-")]
        if ignores:
            yield line_number, ",".join(ignores)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+", help="explicit .rs or .md inputs")
    parser.add_argument("--deny", action="store_true", help="exit 1 if a match is found")
    args = parser.parse_args()
    found = False
    try:
        for file in args.files:
            if file.suffix.lower() not in (".rs", ".md"):
                raise ValueError(f"expected .rs or .md: {file}")
            for line, flags in inventory(file.read_text(encoding="utf-8-sig").splitlines(),
                                          file.suffix.lower() == ".rs"):
                print(f"{file}:{line}: {flags}")
                found = True
    except (OSError, ValueError) as exc:
        parser.exit(2, f"error: {exc}\n")
    return int(found and args.deny)


if __name__ == "__main__":
    raise SystemExit(main())
