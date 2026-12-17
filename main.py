import os
from pathlib import Path

PARTS = [
    "Mix 100g coarse breadcrumb coffee, ",
    "500g cold filtered water, 0.5g salt (1:5) in jar; ",
    "stir 10s, cover, fridge 18h. ",
    "Paper-filter, never squeeze. ",
    "Serve 60g of it + 120g water (1:2).",
]
TEXT = "".join(PARTS)

def write_entry():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
