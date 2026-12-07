"""Extract the line skeleton of the tables in a folder of page images."""
import argparse
from pathlib import Path

import cv2

from pdf2table.imageProcessing import createSkeletonImage


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path, help="folder of .jpg or .png page images")
    parser.add_argument("output_dir", type=Path, help="folder for the skeleton images")
    args = parser.parse_args()

    pages = sorted(p for p in args.input_dir.iterdir() if p.suffix.lower() in (".jpg", ".png"))
    if not pages:
        parser.error(f"no .jpg or .png files in {args.input_dir}")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for page in pages:
        img = cv2.imread(str(page))
        if img is None:
            print(f"skipped {page.name}: not a readable image")
            continue
        out = args.output_dir / f"{page.stem}_skeleton.png"
        cv2.imwrite(str(out), createSkeletonImage.create_skeleton(img))
        print(out)


if __name__ == "__main__":
    main()
