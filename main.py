import os
from pathlib import Path

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text("Session expired. Your unsaved work is now the only thing that remembers you.", encoding="utf-8")