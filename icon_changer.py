"""
Drive Icon Changer
==================
Changes any USB/external drive icon to a custom circular image.

USAGE (command line):
  python icon_changer.py "<image>" "<drive>"

  <image>  Path to any image: JPG, PNG, BMP, WEBP, TIFF, GIF, etc.
  <drive>  Drive letter OR full path — any of these work:
             F
             F:
             F:\\
             F:\\SomeFolder

EXAMPLES:
  python icon_changer.py "C:\\Users\\fahad\\photo.jpg" F
  python icon_changer.py "C:\\Users\\fahad\\photo.png" "F:\\"
  python icon_changer.py "D:\\pics\\logo.webp" G

Run with no arguments for interactive mode (prompts for inputs).
"""

import sys
import os
import shutil
import subprocess

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("ERROR: Pillow not installed. Run: pip install Pillow")
    sys.exit(1)


ICON_SIZES = [256, 128, 64, 48, 32, 16]
ICON_FILENAME = "drive_icon.ico"
AUTORUN_FILENAME = "autorun.inf"

SUPPORTED_FORMATS = {
    ".jpg", ".jpeg", ".png", ".bmp", ".webp",
    ".tiff", ".tif", ".gif", ".ico", ".heic"
}


def resolve_drive_root(drive_input: str) -> str:
    """Accept F / F: / F:\\ / F:\\folder — always return F:\\"""
    drive_input = drive_input.strip().strip('"').strip("'")
    # extract drive letter from any path form
    if len(drive_input) >= 2 and drive_input[1] == ":":
        letter = drive_input[0].upper()
    elif len(drive_input) == 1 and drive_input.isalpha():
        letter = drive_input.upper()
    else:
        # try os.path.splitdrive for edge cases
        drive, _ = os.path.splitdrive(drive_input)
        if drive:
            letter = drive[0].upper()
        else:
            raise ValueError(f"Cannot parse drive from: {drive_input!r}")
    return f"{letter}:\\"


def validate_image(image_path: str):
    image_path = image_path.strip().strip('"').strip("'")
    if not os.path.isfile(image_path):
        print(f"ERROR: Image not found: {image_path}")
        sys.exit(1)
    ext = os.path.splitext(image_path)[1].lower()
    if ext not in SUPPORTED_FORMATS:
        print(f"WARNING: Extension '{ext}' uncommon — will try anyway.")
    return image_path


def make_circular_icon(image_path: str, output_path: str):
    img = Image.open(image_path).convert("RGBA")

    w, h = img.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    img = img.crop((left, top, left + side, top + side))

    def circle_frame(base, size):
        frame = base.resize((size, size), Image.LANCZOS)
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).ellipse((0, 0, size, size), fill=255)
        result = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        result.paste(frame, mask=mask)
        return result

    frames = [circle_frame(img, s) for s in ICON_SIZES]
    frames[0].save(
        output_path,
        format="ICO",
        sizes=[(s, s) for s in ICON_SIZES],
        append_images=frames[1:],
    )


def set_hidden_system(path: str):
    subprocess.run(["attrib", "+s", "+h", path], shell=True, capture_output=True)


def deploy(image_path: str, drive_input: str):
    try:
        drive_root = resolve_drive_root(drive_input)
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)

    if not os.path.exists(drive_root):
        print(f"ERROR: Drive {drive_root} not found or not accessible.")
        sys.exit(1)

    image_path = validate_image(image_path)
    icon_dest = os.path.join(drive_root, ICON_FILENAME)
    autorun_dest = os.path.join(drive_root, AUTORUN_FILENAME)
    tmp_ico = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_tmp_icon.ico")

    print(f"\n  Image : {image_path}")
    print(f"  Drive : {drive_root}")
    print()

    print("[1/3] Creating circular icon...")
    make_circular_icon(image_path, tmp_ico)

    print(f"[2/3] Copying icon to {drive_root}")
    shutil.copy2(tmp_ico, icon_dest)
    os.remove(tmp_ico)

    print(f"[3/3] Writing autorun.inf...")
    with open(autorun_dest, "w") as f:
        f.write(f"[autorun]\nicon={ICON_FILENAME}\n")

    set_hidden_system(icon_dest)
    set_hidden_system(autorun_dest)

    print(f"\nDone! Eject and reconnect {drive_root} to see the new icon.")


def interactive_mode():
    print("=== Drive Icon Changer ===\n")
    image_path = input("Image path (JPG/PNG/BMP/WEBP/etc): ").strip().strip('"').strip("'")
    drive_input = input("Drive letter or path (e.g. F  or  F:\\): ").strip()
    deploy(image_path, drive_input)


def main():
    if len(sys.argv) == 1:
        interactive_mode()
    elif len(sys.argv) == 3:
        deploy(sys.argv[1], sys.argv[2])
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
