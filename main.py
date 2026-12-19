import os
from pathlib import Path
CLAUSES = {2: "the loser brews tea and apologises to the houseplant.", 0: "Official ruling:", 1: "whoever is still typing after this message loses, and"}
def ruling(clauses):
    assert sorted(clauses) == list(range(len(clauses))), "clause order must be contiguous"
    return " ".join(clauses[k].strip() for k in sorted(clauses))
def emit(text):
    assert "\n" not in text and text.endswith(".")
    folder = Path("/output") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)
if __name__ == "__main__":
    emit(ruling(CLAUSES))
