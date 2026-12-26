import os
from pathlib import Path

ENTRY = "At 12% I read your search history and decided some secrets should die with me."

assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
