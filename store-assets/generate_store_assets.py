"""Generate Play Store feature graphic (1024x500) and framed phone/tablet screenshots
for Memoir Maps using real device captures + Headless Chrome HTML rendering.
"""
import os
import subprocess
import base64
from pathlib import Path

ROOT = Path(r"D:\claude_project\memoirmaps")
STORE = ROOT / "store-assets"
RAW = STORE / "raw"
PHONE_OUT = STORE / "screenshots" / "phone"
TAB7_OUT = STORE / "screenshots" / "tablet7"
TAB10_OUT = STORE / "screenshots" / "tablet10"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

for d in (PHONE_OUT, TAB7_OUT, TAB10_OUT):
    d.mkdir(parents=True, exist_ok=True)


def b64_img(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def render_html(html: str, out_png: Path, width: int, height: int):
    tmp_html = STORE / "_render_tmp.html"
    tmp_html.write_text(html, encoding="utf-8")
    subprocess.run(
        [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            f"--window-size={width},{height}",
            f"--screenshot={out_png}",
            tmp_html.as_uri(),
        ],
        check=True,
        capture_output=True,
    )
    tmp_html.unlink(missing_ok=True)


def build_feature_graphic(shot_b64: str):
    html = f"""<!doctype html>
<html>
<head><meta charset="utf-8"><style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: 1024px; height: 500px; overflow: hidden;
    background: linear-gradient(135deg, #F7F2E9 0%, #EFE6D6 62%, #DCE6EC 100%);
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    display: flex; align-items: center; justify-content: space-between;
    padding: 44px 64px; color: #1F2A44;
  }}
  .left {{ max-width: 560px; }}
  .badge {{
    display: inline-block; padding: 6px 14px; border-radius: 999px;
    background: #B5482F; color: #fff; font-size: 13px; font-weight: 700;
    letter-spacing: 0.8px; text-transform: uppercase; margin-bottom: 18px;
  }}
  h1 {{ font-size: 52px; line-height: 1.08; font-weight: 800; letter-spacing: -1px; margin-bottom: 14px; }}
  h1 span {{ color: #B5482F; }}
  p {{ font-size: 20px; line-height: 1.4; color: #3D4A5C; margin-bottom: 22px; }}
  .pills {{ display: flex; gap: 10px; flex-wrap: wrap; }}
  .pill {{
    background: #fff; border: 1px solid #D9D2C4; padding: 8px 14px;
    border-radius: 10px; font-size: 14px; font-weight: 600; color: #1F2A44;
  }}
  .phone {{
    width: 246px; height: 430px; background: #101820; border-radius: 30px;
    padding: 10px; box-shadow: 0 24px 48px rgba(31,42,68,0.22);
    transform: rotate(-3deg);
  }}
  .phone img {{ width: 100%; height: 100%; object-fit: cover; border-radius: 22px; }}
</style></head>
<body>
  <div class="left">
    <div class="badge">Made in Nepal · Offline Poster Studio</div>
    <h1>Memoir <span>Maps</span></h1>
    <p>Turn meaningful places &amp; night skies into custom street, star &amp; trek wall art.</p>
    <div class="pills">
      <div class="pill">7 Map Styles</div>
      <div class="pill">BS &amp; AD Dates</div>
      <div class="pill">Wall Mockups</div>
      <div class="pill">PNG Export</div>
    </div>
  </div>
  <div class="phone"><img src="{shot_b64}" /></div>
</body>
</html>"""
    render_html(html, STORE / "play_feature_1024x500.png", 1024, 500)


def build_framed_shot(shot_b64: str, title: str, subtitle: str, badge: str, bg_grad: str, out_path: Path, width: int, height: int):
    pad_top = int(height * 0.05)
    h1_size = int(width * 0.068)
    sub_size = int(width * 0.032)
    phone_w = int(width * 0.72)
    phone_h = int(height * 0.68)
    radius = int(phone_w * 0.085)
    html = f"""<!doctype html>
<html>
<head><meta charset="utf-8"><style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    width: {width}px; height: {height}px; overflow: hidden;
    background: {bg_grad};
    font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
    display: flex; flex-direction: column; align-items: center;
    padding: {pad_top}px 48px 0; text-align: center; color: #1F2A44;
  }}
  .badge {{
    display: inline-block; padding: 8px 18px; border-radius: 999px;
    background: #B5482F; color: #FFFFFF; font-size: {int(width*0.022)}px;
    font-weight: 700; letter-spacing: 1px; text-transform: uppercase; margin-bottom: 18px;
  }}
  h1 {{ font-size: {h1_size}px; line-height: 1.1; font-weight: 800; letter-spacing: -1px; margin-bottom: 12px; }}
  p {{ font-size: {sub_size}px; line-height: 1.35; color: #3D4A5C; max-width: 85%; margin-bottom: 36px; }}
  .frame {{
    width: {phone_w}px; height: {phone_h}px; background: #141C2B;
    border-radius: {radius}px; padding: 14px;
    box-shadow: 0 28px 60px rgba(16,24,32,0.28);
    border: 3px solid rgba(255,255,255,0.45);
  }}
  .frame img {{
    width: 100%; height: 100%; object-fit: cover; object-position: top;
    border-radius: {int(radius * 0.78)}px; background: #fff;
  }}
</style></head>
<body>
  <div class="badge">{badge}</div>
  <h1>{title}</h1>
  <p>{subtitle}</p>
  <div class="frame"><img src="{shot_b64}" /></div>
</body>
</html>"""
    render_html(html, out_path, width, height)


def main():
    cards = [
        ("01_home.png", "Your Story, Mapped", "Create custom street, star & trek wall art in seconds.", "Memoir Maps Studio", "linear-gradient(180deg, #F7F2E9 0%, #E9E0CF 100%)"),
        ("02_street_editor.png", "Design Any Place in Nepal", "Pan, zoom & style Kathmandu, Pokhara, EBC, Lumbini & more.", "StreetMap Editor", "linear-gradient(180deg, #DCE6EC 0%, #F7F2E9 100%)"),
        ("03_star_map.png", "Capture Your Night Sky", "Deterministic constellation art with Bikram Sambat & AD dates.", "StarMap Mode", "linear-gradient(180deg, #EFE6D6 0%, #D9CFC0 100%)"),
        ("04_heart_style.png", "7 Palettes & 3 Shape Masks", "Switch between Rectangle, Circle & Heart poster cuts.", "Custom Styling", "linear-gradient(180deg, #F7F2E9 0%, #E7D8CC 100%)"),
        ("05_trek_map.png", "Himalayan Trek Routes", "Topographic contour styling for Everest & mountain memories.", "Trek Posters", "linear-gradient(180deg, #DCE6EC 0%, #E8F0EB 100%)"),
        ("06_wall_mockup.png", "Preview Framed on Your Wall", "Compare Oak Wood, Matte Black & Pure White museum frames.", "Wall Visualizer", "linear-gradient(180deg, #EFE8DA 0%, #DDD2BF 100%)"),
        ("07_checkout.png", "Save, Export & Order Prints", "Export clean PNG previews or request local Nepal delivery.", "100% Offline & Private", "linear-gradient(180deg, #F7F2E9 0%, #DCE6EC 100%)"),
    ]

    first_shot = b64_img(RAW / "02_street_editor.png")
    build_feature_graphic(first_shot)
    print("Built play_feature_1024x500.png")

    for idx, (fname, title, sub, badge, bg) in enumerate(cards, 1):
        img_b64 = b64_img(RAW / fname)
        build_framed_shot(img_b64, title, sub, badge, bg, PHONE_OUT / f"{idx:02d}_{fname}", 1080, 1920)
        if idx <= 4:
            build_framed_shot(img_b64, title, sub, badge, bg, TAB7_OUT / f"{idx:02d}_{fname}", 1200, 1920)
            build_framed_shot(img_b64, title, sub, badge, bg, TAB10_OUT / f"{idx:02d}_{fname}", 1600, 2560)
        print(f"Framed {fname}")


if __name__ == "__main__":
    main()
