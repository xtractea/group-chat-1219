import os
from pathlib import Path

# Mock-official ruling, assembled backwards from the verdict.
PARTS_REVERSED = [
    "the loser brews tea and apologises to the houseplant.",
    "whoever is still typing after this message loses, and",
    "Official ruling:",
]

def ruling(parts):
    text = " ".join(reversed(parts))
    assert "\n" not in text
    return text

def main():
    line = ruling(PARTS_REVERSED)
    out_dir = Path("/output") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)

if __name__ == "__main__":
    main()
