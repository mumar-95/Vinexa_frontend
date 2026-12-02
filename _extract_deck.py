from pathlib import Path

from pypdf import PdfReader

root = Path(__file__).parent
pdf = root / "VINEXA Health ATM — Complete 16-Screen UI Design Deck.pdf"
out = root / "assets" / "screens"
out.mkdir(parents=True, exist_ok=True)
reader = PdfReader(str(pdf))
specs = []
for i, page in enumerate(reader.pages, 1):
    text = (page.extract_text() or "").strip()
    imgs = list(page.images)
    best = max(imgs, key=lambda im: len(im.data))
    dest = out / f"screen_{i:02d}.png"
    dest.write_bytes(best.data)
    specs.append(f"=== SCREEN {i} ===\n{text}")
    print("PAGE", i, "img", dest.stat().st_size)
spec_path = root / "assets" / "screen_copy.txt"
spec_path.write_text("\n\n".join(specs), encoding="utf-8")
print("wrote", spec_path)
