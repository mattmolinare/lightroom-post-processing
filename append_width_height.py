import os
import sys

from PIL import Image


def main():
    paths = sys.argv[1:]
    for path in paths:
        with Image.open(path) as image:
            width, height = image.size
        root, ext = os.path.splitext(path)
        os.replace(path, f"{root}_{width}x{height}{ext}")


if __name__ == "__main__":
    main()
