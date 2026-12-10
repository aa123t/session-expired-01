import os
from pathlib import Path

LINE = "Your session expired. Please log in again. The draft you just lost has already been adopted by a stranger who types faster and never looks back."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")