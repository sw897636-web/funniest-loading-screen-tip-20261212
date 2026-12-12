import os
from pathlib import Path

TEXT = "Tip: Date every leftover container like evidence; future you will still sniff it and rule the case 'probably fine.'\n"

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").expanduser()
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
