from pathlib import Path
import os
import shutil


def main():
    source = Path(__file__).with_name("snack-heist.jpg")
    if not source.is_file() or source.stat().st_size == 0:
        raise SystemExit(f"Source image is missing or empty: {source}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output = output_dir / "entry.png"
    shutil.copyfile(source, output)

    if output.stat().st_size != source.stat().st_size:
        raise SystemExit(
            f"Copied output size does not match source: {output} "
            f"({output.stat().st_size} bytes) != {source.stat().st_size} bytes"
        )


if __name__ == "__main__":
    main()
