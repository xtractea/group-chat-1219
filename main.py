import os
from pathlib import Path

# Mock-official ruling, built backwards from the verdict.
PARTS_REVERSED = [
    "the loser makes tea and apologises to the houseplant.",
    "whoever is still typing after this message loses, and",
    "Official ruling:",
]

def ruling(parts):
    return " ".join(reversed(parts))

line = ruling(PARTS_REVERSED)
out_dir = Path("/output") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
print(line)
