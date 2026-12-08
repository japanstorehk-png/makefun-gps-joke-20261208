# This is a GPS joke program that writes a funny message to the output file.
# Second comment line added by the AI agent.
import os
from pathlib import Path

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
joke = "Rerouting. Please make a U-turn through the lake; I have decided the water is a shortcut."
(out / "entry.txt").write_text(joke, encoding="utf-8")