# Drive Icon Changer

Change any USB/external drive icon to a custom circular image.

## Requirements

- Windows 10/11
- Python 3.8+
- Pillow (auto-installed via `install.bat`) — ⚠️ if install fails, run manually: `pip install Pillow`

## Setup (first time only)

Double-click `install.bat` — installs Pillow.

## Usage

Open Command Prompt in this folder, then run:

```
python icon_changer.py "<image_path>" <drive_letter>
```

### Examples

```
python icon_changer.py "C:\Users\fahad\photo.jpg" F
python icon_changer.py "C:\Users\fahad\Downloads\pic.png" G
python icon_changer.py "D:\images\logo.png" E
```

## After running

**Eject and reconnect the drive** — Windows needs a reconnect to show the new icon.

If icon still doesn't show after reconnect, open File Explorer → right-click drive → Refresh.

## What it does

1. Crops image to square (center)
2. Applies circular mask
3. Generates `.ico` with all standard sizes (16–256px)
4. Places `drive_icon.ico` + `autorun.inf` on drive root (hidden)

## Supported image formats

JPG, PNG, BMP, WEBP, TIFF — anything Pillow can open.

## Notes

- Script must run as regular user (no admin needed)
- Works on any NTFS/exFAT/FAT32 drive
- To revert: delete `drive_icon.ico` and `autorun.inf` from drive root, then reconnect
