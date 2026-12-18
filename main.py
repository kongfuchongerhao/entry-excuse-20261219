# One line, written verbatim to entry.txt.
import os

LINE = (
    "Sorry I'm late — my GPS took me into a parking garage, lost signal, "
    "and I only escaped after Level B2 elected me mayor and I resigned."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
