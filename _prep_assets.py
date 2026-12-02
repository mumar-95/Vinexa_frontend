"""Crop subject assets from deck mockups for use inside the interactive app."""

from pathlib import Path

from PIL import Image

root = Path(__file__).parent
screens = root / "assets" / "screens"
out = root / "assets"
out.mkdir(exist_ok=True)

crops = {
    "avatar_doctor.png": ("screen_01.png", (70, 130, 520, 600)),
    "rash_preview.png": ("screen_04.png", (120, 230, 650, 460)),
    "mascot_robot.png": ("screen_08.png", (560, 115, 780, 310)),
    "rash_clinician.png": ("screen_15.png", (70, 250, 600, 490)),
    "rash_unusable.png": ("screen_09.png", (100, 240, 560, 420)),
    "login_brand.png": ("screen_12.png", (20, 40, 620, 720)),
}

for name, (src, box) in crops.items():
    src_path = screens / src
    if not src_path.exists():
        print("missing", src)
        continue
    Image.open(src_path).convert("RGB").crop(box).save(out / name, optimize=True)
    print("saved", name)
