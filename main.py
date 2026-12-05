import os
from pathlib import Path

os.umask(0o022)

# Blood in the streets: BTC -12% today, -65% from the high, Fear & Greed 9.
emoji = "🩸"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(emoji, encoding="utf-8")
out.chmod(0o644)
