#!/usr/bin/env python3
"""Sinh logo kinhdoanhnho.com (cùng họ huy hiệu với daynentang, kynanglamviec, trachnhiemxahoi).

Biểu tượng giữa (chọn bằng tham số):
  A  mái hiên cửa tiệm đặt trên quyển sách mở – học để mở tiệm
  B  mầm cây mọc từ chồng đồng xu trên sách mở – vốn nhỏ lớn dần
  C  xe đẩy bán hàng và mũi tên đi lên trên sách mở – bắt đầu từ quầy nhỏ

Chạy:
  python3 _build/art/logo_art.py            -> _build/static/assets/ (phương án mặc định)
  python3 _build/art/logo_art.py --all      -> _build/art/phuong-an/{A,B,C}/ (để chọn)
Chữ được đổi thành đường nét (Inter Bold) để hiển thị giống nhau trên mọi máy.
"""
import sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

DEFAULT = "A"
HERE = Path(__file__).resolve().parent
FONT = TTFont("/usr/share/fonts/opentype/inter/Inter-Bold.otf")
GS, CMAP = FONT.getGlyphSet(), FONT.getBestCmap()

TEAL, TEAL2, DEEP, INK = "#0f4c45", "#17695f", "#0a332e", "#06201d"
SUN1, SUN2, GOLD, CREAM = "#f4a64a", "#d9822b", "#f6c35a", "#fffdf8"
RED, RED2 = "#c2410c", "#f97316"
FIELD, FIELD2 = "#3f8f4f", "#6fbf5a"


def text_path(txt, size, cx, baseline, fill, spacing=0.0):
    upm = FONT["head"].unitsPerEm
    s = size / upm
    glyphs = [CMAP.get(ord(ch)) for ch in txt]
    widths = [FONT["hmtx"][g][0] * s + spacing * size if g else size * 0.3 for g in glyphs]
    x = cx - (sum(widths) - spacing * size) / 2
    pen = SVGPathPen(GS)
    for g, w in zip(glyphs, widths):
        if g:
            GS[g].draw(TransformPen(pen, (s, 0, 0, -s, x, baseline)))
        x += w
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def book(y=0):
    return (f'<g transform="translate(0 {y})">'
            f'<path d="M-66 -6 Q-32 -20 0 -8 Q32 -20 66 -6 V16 Q32 4 0 16 Q-32 4 -66 16Z" fill="{CREAM}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M0 -8 V16" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-54 0 Q-30 -9 -10 -2 M-54 8 Q-30 -1 -10 6 M10 -2 Q30 -9 54 0 M10 6 Q30 -1 54 8" stroke="{TEAL2}" stroke-width="2" fill="none" stroke-linecap="round"/></g>')


def awning(w, x0, y0, h, stripes=6):
    """Mái hiên sọc đỏ – trắng, mép dưới lượn sóng."""
    sw = w / stripes
    out = []
    for i in range(stripes):
        x = x0 + i * sw
        c = RED if i % 2 == 0 else CREAM
        out.append(f'<path d="M{x} {y0} H{x + sw} V{y0 + h} Q{x + sw / 2} {y0 + h + sw * 0.55} {x} {y0 + h}Z" fill="{c}"/>')
    out.append(f'<path d="M{x0} {y0} H{x0 + w}" stroke="{INK}" stroke-width="3"/>')
    out.append(f'<path d="M{x0} {y0} V{y0 + h} ' + "".join(
        f'Q{x0 + i * sw + sw / 2} {y0 + h + sw * 0.55} {x0 + (i + 1) * sw} {y0 + h} ' for i in range(stripes))
        + f'V{y0}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    return "".join(out)


def symbol_A():
    """Cửa tiệm nhỏ có mái hiên, đứng trên sách mở."""
    return (f'<g transform="translate(200 300)">{book()}'
            f'<g transform="translate(0 -12)">'
            f'<rect x="-40" y="-52" width="80" height="48" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="-30" y="-34" width="26" height="30" fill="{TEAL2}" stroke="{INK}" stroke-width="2.5"/>'
            f'<rect x="6" y="-34" width="24" height="18" fill="{CREAM}" stroke="{INK}" stroke-width="2.5"/>'
            f'<circle cx="-9" cy="-19" r="2" fill="{CREAM}"/>'
            f'<path d="M-46 -70 H46 L50 -64 H-50Z" fill="{INK}"/>'
            f'{awning(96, -48, -64, 14)}'
            f'</g></g>')


def symbol_B():
    """Chồng đồng xu có mầm cây hai lá."""
    coins = "".join(f'<ellipse cx="0" cy="{-6 - i * 9}" rx="30" ry="8" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
                    f'<path d="M-30 {-6 - i * 9} v-0" />' for i in range(4))
    return (f'<g transform="translate(200 300)">{book()}'
            f'<g transform="translate(0 -6)">'
            f'<rect x="-30" y="-36" width="60" height="30" fill="{SUN2}" stroke="{INK}" stroke-width="3"/>{coins}'
            f'<path d="M0 -42 C0 -56 -2 -66 0 -80" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'<path d="M0 -66 C-8 -82 -30 -84 -36 -74 C-26 -62 -8 -62 0 -66Z" fill="{FIELD2}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M0 -74 C8 -92 32 -96 38 -84 C28 -70 8 -70 0 -74Z" fill="{FIELD}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'</g></g>')


def symbol_C():
    """Xe đẩy bán hàng có mái hiên, mũi tên đi lên phía sau."""
    return (f'<g transform="translate(200 300)">{book()}'
            f'<path d="M-50 -30 L-14 -56 L10 -40 L48 -80" fill="none" stroke="{CREAM}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>'
            f'<path d="M34 -82 L52 -84 L50 -66Z" fill="{CREAM}"/>'
            f'<g transform="translate(-4 -12)">'
            f'<rect x="-34" y="-30" width="62" height="26" rx="3" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M-30 -30 V-52 M24 -30 V-52" stroke="{INK}" stroke-width="3"/>'
            f'{awning(66, -36, -60, 10, 5)}'
            f'<path d="M28 -22 H42 L46 -30" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
            f'<circle cx="-22" cy="-2" r="6" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="16" cy="-2" r="6" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>'
            f'</g></g>')


SYMBOLS = {"A": symbol_A, "B": symbol_B, "C": symbol_C}


def scene(v):
    p = [f'<rect width="400" height="440" fill="{TEAL}"/>',
         f'<circle cx="200" cy="170" r="92" fill="url(#ksun)"/>',
         f'<path d="M20 300 L100 228 L150 256 L205 202 L262 250 L310 218 L390 300Z" fill="{TEAL2}"/>']
    # dãy nhà phố (bên trái)
    for x, h, c in [(46, 70, DEEP), (70, 92, "#0c3d37"), (96, 78, DEEP), (120, 60, "#0c3d37")]:
        p.append(f'<rect x="{x}" y="{312 - h}" width="24" height="{h}" fill="{c}"/>')
        for j in range(int(h // 22)):
            p.append(f'<rect x="{x + 7}" y="{312 - h + 8 + j * 22}" width="10" height="8" fill="{GOLD}" opacity=".9"/>')
    # ruộng (bên phải)
    p.append(f'<path d="M252 312 Q300 272 372 270 V312Z" fill="{FIELD}"/>')
    p.append(f'<path d="M262 312 Q312 286 372 286 V312Z" fill="{FIELD2}"/>')
    p.append(f'<path d="M282 312 Q322 300 372 300" fill="none" stroke="{FIELD}" stroke-width="3"/>')
    p.append(f'<path d="M0 306 Q200 292 400 306 L400 440 L0 440Z" fill="{DEEP}"/>')
    p.append(SYMBOLS[v]())
    return "".join(p)


DEFS = (f'<defs><clipPath id="kc"><path d="M48 392 V186 A152 152 0 0 1 352 186 V392 Z"/></clipPath>'
        f'<linearGradient id="ksun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SUN1}"/><stop offset="1" stop-color="{SUN2}"/></linearGradient></defs>')


def badge(v, with_text=True):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 428" role="img" aria-label="Kinh Doanh Nhỏ">',
         '<title>Kinh Doanh Nhỏ – kinhdoanhnho.com</title>', DEFS,
         f'<path d="M36 400 V186 A164 164 0 0 1 364 186 V400 Z" fill="{TEAL}"/>',
         f'<g clip-path="url(#kc)">{scene(v)}</g>',
         f'<path d="M48 392 V186 A152 152 0 0 1 352 186 V392 Z" fill="none" stroke="{CREAM}" stroke-width="4"/>']
    if with_text:
        s.append(f'<path d="M14 322 H386 L374 352 L386 382 H14 L26 352Z" fill="{CREAM}" stroke="{TEAL}" stroke-width="6"/>')
        s.append(text_path("KINH DOANH NHỎ", 30, 200, 363, TEAL, spacing=0.05))
        s.append(f'<rect x="27" y="392" width="346" height="30" fill="{TEAL}"/>')
        s.append(text_path("EST. 2026 · KINHDOANHNHO.COM", 14, 200, 412, GOLD, spacing=0.09))
    s.append("</svg>")
    return "".join(s)


def icon(v):
    mid = {
        "A": (f'<path d="M14 52 Q23 47 32 51 Q41 47 50 52 V58 Q41 55 32 58 Q23 55 14 58Z" fill="{CREAM}" stroke="{INK}" stroke-width="1.5"/>'
              f'<rect x="18" y="30" width="28" height="19" fill="{GOLD}" stroke="{INK}" stroke-width="1.8"/>'
              f'<rect x="22" y="37" width="9" height="12" fill="{TEAL2}" stroke="{INK}" stroke-width="1.4"/>'
              f'<path d="M15 22 H49 L50 25 H14Z" fill="{INK}"/>'
              + "".join(f'<path d="M{15 + i * 5.67} 25 h5.67 v6 q-2.83 3 -5.67 0Z" fill="{RED if i % 2 == 0 else CREAM}" stroke="{INK}" stroke-width="1"/>' for i in range(6))),
        "B": (f'<path d="M14 52 Q23 47 32 51 Q41 47 50 52 V58 Q41 55 32 58 Q23 55 14 58Z" fill="{CREAM}" stroke="{INK}" stroke-width="1.5"/>'
              + "".join(f'<ellipse cx="32" cy="{47 - i * 5}" rx="12" ry="3.5" fill="{GOLD}" stroke="{INK}" stroke-width="1.5"/>' for i in range(3))
              + f'<path d="M32 36 V22" stroke="{INK}" stroke-width="2"/>'
              f'<path d="M32 28 C28 20 19 20 17 25 C21 30 28 30 32 28Z" fill="{FIELD2}" stroke="{INK}" stroke-width="1.5"/>'
              f'<path d="M32 24 C36 15 46 14 48 20 C44 26 36 26 32 24Z" fill="{FIELD}" stroke="{INK}" stroke-width="1.5"/>'),
        "C": (f'<path d="M14 52 Q23 47 32 51 Q41 47 50 52 V58 Q41 55 32 58 Q23 55 14 58Z" fill="{CREAM}" stroke="{INK}" stroke-width="1.5"/>'
              f'<path d="M12 30 L24 20 L32 26 L50 10" fill="none" stroke="{CREAM}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
              f'<rect x="17" y="34" width="26" height="11" fill="{GOLD}" stroke="{INK}" stroke-width="1.6"/>'
              + "".join(f'<path d="M{16 + i * 5.6} 28 h5.6 v4 q-2.8 2.5 -5.6 0Z" fill="{RED if i % 2 == 0 else CREAM}" stroke="{INK}" stroke-width="1"/>' for i in range(5))
              + f'<circle cx="22" cy="47" r="3" fill="{CREAM}" stroke="{INK}" stroke-width="1.4"/><circle cx="38" cy="47" r="3" fill="{CREAM}" stroke="{INK}" stroke-width="1.4"/>'),
    }[v]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Kinh Doanh Nhỏ">'
            f'<defs><clipPath id="ki"><rect width="64" height="64" rx="13"/></clipPath>'
            f'<linearGradient id="kis" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SUN1}"/><stop offset="1" stop-color="{SUN2}"/></linearGradient></defs>'
            f'<g clip-path="url(#ki)"><rect width="64" height="64" fill="{TEAL}"/><circle cx="32" cy="24" r="17" fill="url(#kis)"/>'
            f'<rect y="50" width="64" height="14" fill="{DEEP}"/>{mid}</g></svg>')


def write(v, out):
    out.mkdir(parents=True, exist_ok=True)
    (out / "logo.svg").write_text(badge(v, True), encoding="utf-8")
    (out / "logo-khong-chu.svg").write_text(badge(v, False), encoding="utf-8")
    (out / "logo-icon.svg").write_text(icon(v), encoding="utf-8")
    (out / "favicon.svg").write_text(icon(v), encoding="utf-8")


if __name__ == "__main__":
    if "--all" in sys.argv:
        for v in SYMBOLS:
            write(v, HERE / "phuong-an" / v)
        print("OK", HERE / "phuong-an")
    else:
        v = next((a for a in sys.argv[1:] if a in SYMBOLS), DEFAULT)
        write(v, HERE.parent / "static/assets")
        print("OK", v)
