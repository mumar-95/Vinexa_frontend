"""Crop doctor panel from Screen 01 and clear baked English speech text."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ASSETS = Path(__file__).parent / "assets"
SCREEN = ASSETS / "screens" / "screen_01.png"
DEST = ASSETS / "welcome_doctor_clean.png"
REF = Path(
    r"C:\Users\Mduma\.cursor\projects\c-Users-Mduma-Downloads-Downloaded-files-GenAI-Vinexa-Front-end-Vinexa-frontend\assets\image-18b7100f-f81b-4931-bd62-3840742a0239.jpg"
)


def clear_bubble(im: Image.Image) -> Image.Image:
    """Paint over the speech-bubble text region with nearby background color."""
    w, h = im.size
    # Sample soft blue near top of card
    bg = im.getpixel((max(8, w // 20), max(8, h // 12)))
    cover = Image.new("RGB", im.size, bg)
    mask = Image.new("L", im.size, 0)
    draw = ImageDraw.Draw(mask)
    # Bubble sits upper-right of doctor card
    draw.rounded_rectangle((int(w * 0.42), int(h * 0.08), int(w * 0.98), int(h * 0.48)), radius=24, fill=255)
    draw.ellipse((int(w * 0.38), int(h * 0.28), int(w * 0.55), int(h * 0.48)), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(8))
    return Image.composite(cover, im, mask)


def main() -> None:
    # Prefer full design-deck screen crop for exact look
    src = SCREEN if SCREEN.exists() else REF
    im = Image.open(src).convert("RGB")
    w, h = im.size

    # Approximate left doctor card region inside Screen 01 content area
    # Header ~12%, footer ~10%, left card ~ mid left half
    left = int(w * 0.035)
    top = int(h * 0.145)
    right = int(w * 0.48)
    bottom = int(h * 0.88)
    card = im.crop((left, top, right, bottom))
    cleaned = clear_bubble(card)
    cleaned.save(DEST, optimize=True)
    print(f"saved {DEST} from {src.name} size={cleaned.size}")


if __name__ == "__main__":
    main()
