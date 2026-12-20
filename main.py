from pathlib import Path
import os
import shutil


source = Path(__file__).with_name("snack-heist.jpg")
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(source, output_dir / "entry.png")
