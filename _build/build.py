import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(__file__)); import hinh_nen, quan_nho
#!/usr/bin/env python3
"""Bộ sinh trang tĩnh song ngữ cho kinhdoanhnho.com (cùng mô hình với trachnhiemxahoi.com).

Nội dung:
  data/chude.yaml     7 trụ cột (name/short + name_en/short_en)
  data/nganh.yaml     12 ngành; `slug:` = bài trụ cột của ngành khi đã đăng
  data/lotrinh.yaml   lộ trình học theo thứ tự
  content/bai/*.md    bài tiếng Việt (status: published)
  content/en/*.md     bài tiếng Anh (pair: slug bài tiếng Việt)
  content/nhap/       nháp nhạy cảm – KHÔNG đưa lên GitHub, chỉ build khi --preview
  docs/MAU-BAI.md     mẫu front matter và khung bài

Chạy:
  python3 _build/build.py            -> public/
  python3 _build/build.py --preview  -> preview/ (có cả bài nháp, mở file trực tiếp)
"""
import html, re, shutil, sys, datetime
from pathlib import Path
import markdown, yaml

ROOT = Path(__file__).resolve().parent.parent
PREVIEW = "--preview" in sys.argv
OUT = ROOT / ("preview" if PREVIEW else "public")
SITE = "https://kinhdoanhnho.com"
TODAY = datetime.date.today().isoformat()
e = lambda s: html.escape(str(s), quote=True)


def y(p):
    return yaml.safe_load((ROOT / p).read_text(encoding="utf-8"))


PILLARS = y("data/chude.yaml")["pillars"]
SECTORS = y("data/nganh.yaml")["sectors"]
CUR = y("data/lotrinh.yaml")


def md(t):
    h = markdown.markdown(t, extensions=["tables", "md_in_html", "attr_list", "sane_lists"])
    return h.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")


def load(folder, drafts=None):
    files = sorted((ROOT / folder).glob("*.md"))
    if PREVIEW and drafts:
        files += sorted((ROOT / drafts).glob("*.md"))
    out = []
    for f in files:
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", f.read_text(encoding="utf-8"), re.S)
        assert m, f"Thiếu front matter: {f}"
        meta = yaml.safe_load(m.group(1))
        meta["body"] = m.group(2)
        for k in ("slug", "title", "short", "pillar", "checked", "summary"):
            assert meta.get(k), f"{f.name}: thiếu trường {k}"
        if meta.get("status") == "published" or PREVIEW:
            out.append(meta)
    return sorted(out, key=lambda a: a.get("order", 99))


# ------------------------------------------------------------------ ngôn ngữ
LANGS = {
    "vi": dict(
        code="vi", pre="", name="Kinh Doanh Nhỏ", tag="Tự học mở hộ kinh doanh – vốn nhỏ, làm đúng luật, giữ được tiền",
        p=dict(cur="lo-trinh/", pil="chu-de/", sec="nganh-nghe/", arts="bai/", about="gioi-thieu/", disc="mien-tru/"),
        nav=["Lộ trình", "Chủ đề", "Ngành nghề", "Tất cả bài", "Giới thiệu", "Miễn trừ"], home_nav="Trang chủ",
        bar="Luật thuế và đăng ký hộ kinh doanh thay đổi nhiều từ 2025–2026. Mỗi bài ghi rõ ngày kiểm tra gần nhất.",
        bar_link="Cách đọc nhãn →", switch="English", skip="Bỏ qua, tới nội dung",
        foot1="– trang tự học miễn phí, phi lợi nhuận, không đăng nhập, không quảng cáo, không theo dõi. Người biên soạn: Peter Tran.",
        foot2='Thông tin trên trang để <b>tham khảo</b>, không thay thế tư vấn pháp lý hay thuế cho từng trường hợp. Hãy đối chiếu với cơ quan thuế hoặc UBND xã nơi bạn kinh doanh. Xem <a href="{disc}">miễn trừ trách nhiệm</a>.',
        foot3="Học thêm miễn phí:", foot4="Nội dung tự viết:", foot5="Văn bản pháp luật trích dẫn không thuộc đối tượng bảo hộ quyền tác giả.",
        lic="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.vi",
        n_arts="bài", read="Đọc bài", soon="Sắp có", draft="Nháp – chưa đăng", checked="Đúng đến ngày", by="Biên soạn: Peter Tran",
        summary="Tóm tắt", legal="Căn cứ pháp lý", upcoming="Sắp thay đổi", sources="Nguồn", open="mở", accessed="tra cứu",
        report="Thấy thông tin sai hoặc đã cũ? Hãy báo cho người biên soạn để sửa. Bài này không thay thế tư vấn pháp lý hay thuế.",
        crumb_arts="Bài", crumb_pil="Chủ đề", crumb_sec="Ngành nghề",
        draft_box="<b>BẢN NHÁP – chưa đăng công khai.</b> Bài có chủ đề nhạy cảm, chờ người biên soạn duyệt.",
        goals="Học xong, bạn làm được", empty="Chưa có bài nào được đăng. Các bài đầu tiên đang được biên soạn và kiểm tra nguồn.",
        t404="Không tìm thấy trang", m404='Trang bạn tìm không có. Về <a href="{home}">trang chủ</a> hoặc xem <a href="{cur}">lộ trình học</a>.',
    ),
    "en": dict(
        code="en", pre="en/", name="Kinh Doanh Nhỏ", tag="Small business self-study for Vietnam – start small, stay legal, keep your cash",
        p=dict(cur="en/roadmap/", pil="en/topics/", sec="en/sectors/", arts="en/articles/", about="en/about/", disc="en/disclaimer/"),
        nav=["Roadmap", "Topics", "Sectors", "All articles", "About", "Disclaimer"], home_nav="Home",
        bar="Vietnam's household business tax and registration rules changed a lot in 2025–2026. Every article shows the date it was last checked.",
        bar_link="About the labels →", switch="Tiếng Việt", skip="Skip to content",
        foot1="– a free, non-profit self-study site. No login, no ads, no tracking. Compiled by Peter Tran.",
        foot2='This site is for <b>general information</b> only and is not legal or tax advice for any individual case. Check with the tax office or the commune People\'s Committee where you do business. See the <a href="{disc}">disclaimer</a>.',
        foot3="Learn more for free:", foot4="Original content:", foot5="Quoted legal texts are not subject to copyright under Vietnamese law. English quotations of Vietnamese law are unofficial translations; the Vietnamese text prevails.",
        lic="https://creativecommons.org/licenses/by-nc-sa/4.0/",
        n_arts="articles", read="Read", soon="Coming soon", draft="Draft – not published", checked="Checked on", by="Compiled by Peter Tran",
        summary="In short", legal="Legal basis", upcoming="Coming changes", sources="Sources", open="open", accessed="accessed",
        report="Spotted something wrong or out of date? Please tell the editor. This article is not legal or tax advice.",
        crumb_arts="Articles", crumb_pil="Topics", crumb_sec="Sectors",
        draft_box="<b>DRAFT – not public.</b>",
        goals="When you finish, you can", empty="No articles are published yet. The first ones are being written and source-checked.",
        t404="Page not found", m404='This page does not exist. Go to the <a href="{home}">home page</a> or the <a href="{cur}">roadmap</a>.',
    ),
}
ART = {"vi": load("content/bai", "content/nhap"), "en": load("content/en", "content/nhap/en")}
ART_BY = {k: {a["slug"]: a for a in v} for k, v in ART.items()}
EN_OF = {a["pair"]: a["slug"] for a in ART["en"] if a.get("pair")}
SISTERS = [("https://daynentang.com", "Dạy Nền Tảng"), ("https://kynanglamviec.com", "Kỹ Năng Làm Việc"),
           ("https://trachnhiemxahoi.com", "Trách Nhiệm Xã Hội"), ("https://tienganhcanban.com", "Tiếng Anh Căn Bản"),
           ("https://tamhonkhoe.com", "Tâm Hồn Khỏe")]


def f(item, key, L):
    """Lấy trường theo ngôn ngữ: key_en cho tiếng Anh, có thì dùng."""
    return item.get(f"{key}_en", item.get(key)) if L["code"] == "en" else item.get(key)


def other_of(L):
    return LANGS["en" if L["code"] == "vi" else "vi"]


def art_url(L, slug):
    return f'{{{{R}}}}{L["p"]["arts"]}{slug}/{{{{I}}}}'


def local_slug(L, vi_slug):
    """Slug bài theo ngôn ngữ L, chỉ khi bài đó đã có ở ngôn ngữ này."""
    s = vi_slug if L["code"] == "vi" else EN_OF.get(vi_slug)
    return s if s and s in ART_BY[L["code"]] else None


def page(L, path, title, body, alt, desc="", band=""):
    depth = 0 if path in ("", "404.html") else path.strip("/").count("/") + 1
    r = "/" if path == "404.html" and not PREVIEW else "../" * depth
    idx = "index.html" if PREVIEW else ""
    # Đầu trang một hàng như daynentang/anuongvandong: Trang chủ + 5 mục; "Miễn trừ" chuyển xuống chân trang
    items = [(L["pre"], L["home_nav"])] + [(h, l) for (k, h), l in zip(L["p"].items(), L["nav"]) if k != "disc"]
    nav = "".join(f'<a href="{r}{h}{idx}"{" aria-current=page" if (path == h if h == L["pre"] else path.startswith(h)) else ""}>{l}</a>'
                  for h, l in items)
    home = r + L["pre"] + idx
    body = (body.replace("{{R}}", r).replace("{{I}}", idx).replace("{home}", home)
            .replace("{cur}", r + L["p"]["cur"] + idx).replace("{disc}", r + L["p"]["disc"] + idx))
    full = f"{title} – {L['name']}" if path not in ("", "en/") else f"{L['name']} – {L['tag']}"
    canon = f"{SITE}/{path}" if path != "404.html" else SITE + "/"
    other = "en" if L["code"] == "vi" else "vi"
    alt_html = (f'<link rel="alternate" hreflang="{L["code"]}" href="{canon}">'
                f'<link rel="alternate" hreflang="{other}" href="{SITE}/{alt}">') if alt is not None else ""
    switch = f'<a class="lang" href="{r}{alt}{idx}" hreflang="{other}" lang="{other}">{L["switch"]}</a>' if alt is not None else ""
    sis = " · ".join(f'<a href="{u}">{n}</a>' for u, n in SISTERS)
    doc = f"""<!doctype html>
<html lang="{L['code']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc or L['tag'])}">
<link rel="canonical" href="{canon}">{alt_html}
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{r}assets/style.css">
<meta property="og:title" content="{e(full)}"><meta property="og:description" content="{e(desc or L['tag'])}">
<meta property="og:image" content="{SITE}/assets/logo-1024.png">
</head><body>
<a class="skip" href="#main">{L['skip']}</a>
<header class="site-head"><div class="wrap">
<a class="brand" href="{home}"><img src="{r}assets/logo-icon.svg" alt="" width="38" height="38"><span>kinhdoanhnho.com</span></a>
<nav class="nav" aria-label="Menu">{nav}{switch}</nav></div></header>
<main id="main"{' class="co-dai"' if band else ''}>{band.replace("{{R}}", r).replace("{{I}}", idx)}<div class="wrap">{body}</div></main>
<footer><div class="wrap">
<p class="foot-links"><a href="{r}{L['p']['about']}{idx}">{L['nav'][4]}</a> · <a href="{r}{L['p']['disc']}{idx}">{L['nav'][5]}</a> · <a href="{r}{L['p']['about']}{idx}#nhan">{L['bar_link'].rstrip(' →')}</a></p>
<p><b>{L['name']}</b> {L['foot1']}</p>
<p>{L['foot2'].replace('{disc}', r + L['p']['disc'] + idx)}</p>
<p>{L['foot3']} {sis}</p>
<p>{L['foot4']} <a href="{L['lic']}">CC BY-NC-SA 4.0</a>. {L['foot5']}</p>
</div></footer></body></html>"""
    dest = OUT / (path if path.endswith(".html") else path + "index.html")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(doc, encoding="utf-8")


def card(L, a):
    t = f'<span class="tag chk">{L["draft"]}</span>' if a.get("status") != "published" else ""
    p = next((x for x in PILLARS if x["code"] == a.get("pillar")), None)
    chip = f'<span class="chip-cd">{e(f(p, "name", L))}</span>' if p else ""
    return (f'<li><a class="card" href="{art_url(L, a["slug"])}">{chip}<b>{e(a["title"])}</b>{t}'
            f'<span class="muted small">{e(a["short"])}</span><span class="doc-them">{L["read"]} →</span></a></li>')


def soon_card(L, title, sub="", plan=None):
    s = f'<br><span class="muted small">{e(sub)}</span>' if sub else ""
    if plan:
        s += '<ul class="plan">' + "".join(f"<li>{e(x)}</li>" for x in plan) + "</ul>"
    return f'<li><div class="card soon"><b>{e(title)}</b>{s}<br><span class="tag">{L["soon"]}</span></div></li>'


def lesson_item(L, ls):
    """Thẻ cho một bài trong khung chương trình: bài đã đăng hoặc 'Sắp có'. Trả (html, đã_đăng)."""
    slug = local_slug(L, ls["slug"]) if ls.get("slug") else None
    if slug and ART_BY[L["code"]][slug].get("status") == "published":
        return card(L, ART_BY[L["code"]][slug]), True
    return soon_card(L, f(ls, "t", L)), False


def all_lessons():
    return [ls for m in CUR["modules"] for ls in m.get("lessons", [])]


def pillar_arts(L, code):
    return [a for a in ART[L["code"]] if a.get("pillar") == code]


def pillar_card(L, p):
    n = len(pillar_arts(L, p["code"]))
    tag = f'<span class="tag ok">{n} {L["n_arts"]}</span>' if n else f'<span class="tag">{L["soon"]}</span>'
    return (f'<li><a class="card" href="{{{{R}}}}{L["p"]["pil"]}{p["code"]}/{{{{I}}}}"><b>{e(f(p, "name", L))}</b>'
            f'<span class="muted small">{e(f(p, "short", L))}</span><br>{tag}</a></li>')


def plan_items(L, s):
    """Bài vệ tinh của ngành: (danh sách <li>, số bài đã đăng)."""
    out, pub = [], 0
    for x in s.get("plan", []):
        sl = local_slug(L, x["slug"]) if x.get("slug") else None
        if sl and ART_BY[L["code"]][sl].get("status") == "published":
            href = art_url(L, sl) + (f'#{x["anchor"]}' if x.get("anchor") else "")
            out.append(f'<li><a href="{href}">{e(f(x, "t", L))}</a></li>')
            pub += 1
        else:
            out.append(f'<li>{e(f(x, "t", L))} <span class="tag">{L["soon"]}</span></li>')
    return out, pub


def sector_card(L, s, show_plan=False):
    slug = local_slug(L, s["slug"]) if s.get("slug") else None
    if slug and ART_BY[L["code"]][slug].get("status") == "published":
        a = ART_BY[L["code"]][slug]
        items, pub = plan_items(L, s)
        if show_plan and pub:
            return (f'<li><div class="card"><a href="{art_url(L, slug)}"><b>{e(f(s, "name", L))}</b></a>'
                    f'<span class="muted small">{e(a["short"])}</span><ul class="plan">{"".join(items)}</ul></div></li>')
        return f'<li><a class="card" href="{art_url(L, slug)}"><b>{e(f(s, "name", L))}</b><span class="muted small">{e(a["short"])}</span></a></li>'
    plan = [f(x, "t", L) for x in s.get("plan", [])] if show_plan else None
    return soon_card(L, f(s, "name", L), plan=plan)


HOME = {
    "vi": dict(h1="Mở hộ kinh doanh nhỏ, làm đúng luật, giữ được tiền",
               lead="Trang này viết cho người có vốn nhỏ muốn tự kinh doanh: mở quán, mở tiệm, bán hàng online. Bạn sẽ biết thủ tục, thuế, cách giữ tiền, và nên chọn ngành nào hợp với mình. Hoàn toàn miễn phí.",
               b1="Học theo lộ trình", b2="Xem 12 ngành nghề",
               h_pil="Bạn muốn tìm hiểu gì?", h_sec="Ngành nghề", sec_lead="Mỗi ngành có một bài phân tích: vốn, chi phí, kỹ năng, rủi ro, lý do thất bại, ai nên làm và ai không nên.",
               h_rule="Bốn nguyên tắc xuyên suốt trang", rules="""<ol><li><b>Thử nhỏ trước</b>, thuê mặt bằng sau.</li>
<li><b>Giữ quỹ dự phòng</b> cho vài tháng chi phí cố định, ngoài tiền đầu tư.</li>
<li><b>Tách tiền kinh doanh</b> khỏi tiền nhà, ghi sổ mỗi ngày.</li>
<li><b>Theo dõi doanh thu cộng dồn</b> để biết lúc nào phát sinh nghĩa vụ thuế mới.</li></ol>""",
               logo_alt="Logo Kinh Doanh Nhỏ"),
    "en": dict(h1="Start a small household business, stay legal, keep your cash",
               lead="This site is for people in Vietnam with little capital who want to work for themselves: a food stall, a shop, an online store. You will learn the procedures, the tax rules, how to protect your cash, and which trade fits you. It is completely free. The English version helps NGOs, trainers, researchers and foreigners supporting Vietnamese small businesses.",
               b1="Follow the roadmap", b2="See 12 sectors",
               h_pil="What do you want to learn?", h_sec="Sectors", sec_lead="Each sector guide covers capital, costs, skills, risks, why shops fail, and who should or should not try it.",
               h_rule="Four rules used across the site", rules="""<ol><li><b>Test small first</b>, rent a shop later.</li>
<li><b>Keep a cash reserve</b> for several months of fixed costs, on top of your investment.</li>
<li><b>Separate business money</b> from family money and record it every day.</li>
<li><b>Track your running revenue</b> so you know when new tax duties begin.</li></ol>""",
               logo_alt="Kinh Doanh Nhỏ logo"),
}


def home(L):
    H = HOME[L["code"]]
    latest = sorted(ART[L["code"]], key=lambda a: a.get("order", 99))[:6]
    lat = (f'<h2>{"Bài mới" if L["code"] == "vi" else "Latest articles"}</h2><ul class="cards grid">{"".join(card(L, a) for a in latest)}</ul>'
           if latest else f'<p class="note">{L["empty"]}</p>')
    pic = (hinh_nen.kinhdoanhnho() if L["code"] == "vi" else
           f'<figure class="huy-hieu"><img src="{{{{R}}}}assets/logo.svg" alt="{H["logo_alt"]}" width="300" height="320"></figure>')
    band = f"""<section class="band hero-nen"><div class="rong">
<div><p class="eyebrow">{L['bar']} <a href="{{{{R}}}}{L['p']['about']}{{{{I}}}}#nhan">{L['bar_link']}</a></p>
<h1>{H['h1']}</h1><p class="lead">{H['lead']}</p>
<p class="cta"><a class="btn" href="{{{{R}}}}{L['p']['cur']}{{{{I}}}}">{H['b1']}</a><a class="btn ghost" href="{{{{R}}}}{L['p']['sec']}{{{{I}}}}">{H['b2']}</a></p></div>
<div class="hero-hinh">{pic}</div></div></section>"""
    body = f"""{lat}
<h2>{quan_nho.T[L['code']]['h_the']}</h2>{quan_nho.the(L['code'])}
<h2>{H['h_pil']}</h2><ul class="cards grid">{"".join(pillar_card(L, p) for p in PILLARS)}</ul>
<h2>{H['h_sec']}</h2><p>{H['sec_lead']}</p><ul class="cards grid">{"".join(sector_card(L, s) for s in SECTORS)}</ul>
<h2>{H['h_rule']}</h2><div class="quy-tac">{H['rules']}</div>"""
    page(L, L["pre"], L["name"], body, "en/" if L["code"] == "vi" else "", band=band)


def pillars(L):
    o = other_of(L)
    vi = L["code"] == "vi"
    lead = "Bảy chủ đề chính. Chủ đề có số bài là chủ đề đã có bài; các chủ đề khác đang được biên soạn." if vi else \
        "Seven main topics. Topics showing a number of articles have articles; the others are being written."
    page(L, L["p"]["pil"], L["nav"][1], f"<h1>{L['nav'][1]}</h1><p class=lead>{lead}</p><ul class='cards grid'>{''.join(pillar_card(L, p) for p in PILLARS)}</ul>", o["p"]["pil"])
    for p in PILLARS:
        arts = pillar_arts(L, p["code"])
        shown = {a["slug"] for a in arts}
        inner = "".join(card(L, a) for a in arts)
        for ls in all_lessons():
            if ls.get("pillar") != p["code"]:
                continue
            h, pub = lesson_item(L, ls)
            if not pub:
                inner += h
        if p["code"] == "nganh":
            inner += "".join(sector_card(L, s, True) for s in SECTORS)
        if not inner:
            inner = f'<li><p class="note">{L["empty"]}</p></li>'
        b = (f'<p class="crumb"><a href="{{{{R}}}}{L["p"]["pil"]}{{{{I}}}}">{L["crumb_pil"]}</a> ›</p><h1>{e(f(p, "name", L))}</h1>'
             f'<p class=lead>{e(f(p, "short", L))}</p><ul class="cards">{inner}</ul>')
        page(L, f'{L["p"]["pil"]}{p["code"]}/', f(p, "name", L), b, f'{o["p"]["pil"]}{p["code"]}/', f(p, "short", L))


def sectors(L):
    o = other_of(L)
    vi = L["code"] == "vi"
    lead = ("Chọn ngành gần với vốn, kỹ năng và nơi bạn sống. Mỗi bài ngành có bảng chấm điểm vốn, rủi ro, cạnh tranh, kỹ năng và khả năng mở rộng. "
            "Các con số vốn là ước tính tham khảo, có ghi thời điểm và khu vực khảo sát.") if vi else (
            "Pick a trade that fits your money, skills and location. Each guide scores capital, risk, competition, skill barrier and growth potential. "
            "Capital figures are rough estimates, with the date and area of the price check.")
    page(L, L["p"]["sec"], L["nav"][2], f"<h1>{L['nav'][2]}</h1><p class=lead>{lead}</p><ul class='cards grid'>{''.join(sector_card(L, s, True) for s in SECTORS)}</ul>",
         o["p"]["sec"], "12 ngành kinh doanh nhỏ phổ biến ở Việt Nam: vốn, rủi ro, ai nên làm." if vi else "12 common small-business trades in Vietnam: capital, risk, who should try.")


def articles(L):
    key = L["code"]
    o = other_of(L)
    arts = ART[key]
    lst = "".join(card(L, a) for a in arts) if arts else f'<li><p class="note">{L["empty"]}</p></li>'
    page(L, L["p"]["arts"], L["nav"][3], f"<h1>{L['nav'][3]}</h1><ul class='cards'>{lst}</ul>", o["p"]["arts"])
    for i, a in enumerate(arts):
        p = next((x for x in PILLARS if x["code"] == a["pillar"]), None)
        assert p, f'{a["slug"]}: pillar không có trong data/chude.yaml'
        crumb = f'<a href="{{{{R}}}}{L["p"]["pil"]}{p["code"]}/{{{{I}}}}">{e(f(p, "name", L))}</a>'
        srcs = "".join(f'<li>{e(s["t"])}' + (f' – <a href="{e(s["u"])}" rel="noopener">{L["open"]}</a>' if s.get("u") else "")
                       + (f' ({L["accessed"]} {e(s["d"])})' if s.get("d") else "") + "</li>" for s in a.get("sources", []))
        legal = (f'<div class="sum"><b>{L["legal"]}</b><ul>{"".join(f"<li>{e(x)}</li>" for x in a["legal"])}</ul></div>'
                 if a.get("legal") else "")
        draft = f'<p class="danger">{L["draft_box"]}</p>' if a.get("status") != "published" else ""
        prev = arts[i - 1] if i > 0 else None
        nxt = arts[i + 1] if i + 1 < len(arts) else None
        pn = ('<div class="pn">' + (f'<a href="{art_url(L, prev["slug"])}">← {e(prev["title"])}</a>' if prev else "<span></span>")
              + (f'<a href="{art_url(L, nxt["slug"])}">{e(nxt["title"])} →</a>' if nxt else "") + "</div>")
        pair = EN_OF.get(a["slug"]) if key == "vi" else a.get("pair")
        alt = f'{o["p"]["arts"]}{pair}/' if pair and pair in ART_BY[o["code"]] else None
        body = f"""<p class="crumb"><a href="{{{{R}}}}{L['p']['arts']}{{{{I}}}}">{L['crumb_arts']}</a> › {crumb}</p>{draft}
<h1>{e(a["title"])}</h1>
<p class="chips"><span class="chip ok">{L['checked']} {e(a["checked"])}</span><a class="chip" href="{{{{R}}}}{L["p"]["pil"]}{p["code"]}/{{{{I}}}}">{e(f(p, "name", L))}</a><span class="chip">{L['by']}</span></p>
<div class="sum"><b>{L['summary']}</b><ul>{"".join(f"<li>{e(x)}</li>" for x in a["summary"])}</ul></div>
{legal}{quan_nho.noi(key, a["slug"] if key == "vi" else a.get("pair"))}
{md(a["body"])}
{f'<div class="change"><b>{L["upcoming"]}</b>{md(a["upcoming"])}</div>' if a.get("upcoming") else ""}
<h2>{L['sources']}</h2><ul class="src">{srcs}</ul>
<p class="small muted">{L['report']}</p>
{pn}"""
        page(L, f'{L["p"]["arts"]}{a["slug"]}/', a["title"], body, alt, a["short"])


def curriculum(L):
    vi = L["code"] == "vi"
    o = other_of(L)
    done = total = 0
    parts, toc = [], []
    for i, m in enumerate(CUR["modules"], 1):
        items = []
        n = 0
        for ls in m.get("lessons", []):
            h, pub = lesson_item(L, ls)
            items.append(h)
            n += 1
            done += pub
        if m.get("sectors"):
            for s in SECTORS:
                c = sector_card(L, s, True)
                items.append(c)
                n += 1 + len(s.get("plan", []))
                done += "card soon" not in c
                done += plan_items(L, s)[1]
        total += n
        goals = "".join(f"<li>{e(g)}</li>" for g in (m["goals"] if vi else m["goals_en"]))
        toc.append(f'<li><a href="#p{i}">{e(f(m, "title", L))}</a> <span class="muted small">({n} {L["n_arts"]})</span></li>')
        parts.append(f'<h2 id="p{i}">{e(f(m, "title", L))}</h2><div class="sum"><b>{L["goals"]}</b><ul>{goals}</ul></div><ul class="cards">{"".join(items)}</ul>')
    prog = (f"Khung chương trình gồm {total} bài, chia 8 phần. Đã đăng {done}/{total}. Bài mới được đăng dần sau khi kiểm tra nguồn."
            if vi else f"The full programme has {total} lessons in 8 parts. {done} of {total} published. New lessons go up once their sources are checked.")
    head = "Khung chương trình" if vi else "Programme outline"
    body = (f"<h1>{L['nav'][0]}</h1><p class=lead>{e(CUR['intro'] if vi else CUR['intro_en'])}</p>"
            f'<p class="meta">{prog}</p><nav class="toc" aria-label="{head}"><b>{head}</b><ol>{"".join(toc)}</ol></nav>' + "".join(parts))
    page(L, L["p"]["cur"], L["nav"][0], body, o["p"]["cur"],
         "Khung chương trình tự học mở hộ kinh doanh: thử nhỏ, giữ tiền, thủ tục, thuế, lao động, chọn ngành, bán hàng, lớn lên." if vi
         else "Full self-study programme for starting a household business in Vietnam.")


ABOUT = {
    "vi": """<h1>Giới thiệu</h1><img class="hero-badge" src="{{R}}assets/logo.svg" alt="Logo Kinh Doanh Nhỏ" width="190" height="203">
<p class=lead><b>Kinh Doanh Nhỏ</b> là trang tự học miễn phí cho người có vốn nhỏ muốn tự kinh doanh ở Việt Nam, chủ yếu theo hình thức hộ kinh doanh.</p>
<h2>Viết cho ai</h2>
<p>Người chuẩn bị mở quán, mở tiệm, bán hàng online; hộ kinh doanh đang hoạt động muốn làm đúng luật và quản lý tiền tốt hơn. Trang không viết về gọi vốn, doanh nghiệp vừa hay xuất nhập khẩu.</p>
<h2>Nguyên tắc biên soạn</h2>
<ul><li>Ưu tiên nguồn gốc: văn bản pháp luật chính thức, trang của cơ quan nhà nước, số liệu thống kê chính thức, nghiên cứu có bình duyệt.</li>
<li>Mỗi văn bản pháp luật ghi số hiệu, ngày ban hành, ngày hiệu lực, tình trạng hiệu lực và ngày tra cứu.</li>
<li>Không hứa hẹn thu nhập. Con số vốn và lợi nhuận là ước tính tham khảo, ghi rõ thời điểm và khu vực.</li>
<li>Viết trung lập: trình bày luật và cách làm, không bình luận chính trị.</li>
<li>Không thu thập dữ liệu người đọc: không đăng nhập, không cookie, không công cụ theo dõi.</li></ul>
<h2 id="nhan">Cách đọc nhãn trong bài</h2>
<ul><li><span class="tag ok">Đã xác nhận</span> – đã đối chiếu với văn bản gốc hoặc nguồn chính thức.</li>
<li><span class="tag">Suy luận</span> – phân tích của người biên soạn, dựa trên dữ kiện đã xác nhận.</li>
<li><span class="tag">Đánh giá chuyên môn</span> – ước tính theo kinh nghiệm, chưa có số liệu chính thức. Chỉ dùng để định hướng.</li>
<li><span class="tag chk">Cần kiểm chứng</span> – chưa kiểm tra xong. Hãy hỏi lại cơ quan có thẩm quyền trước khi dựa vào.</li></ul>
<h2>Người biên soạn</h2>
<p>Peter Tran – đánh giá viên (auditor) về trách nhiệm xã hội, an toàn và hệ thống quản lý, nhiều năm làm việc với nhà máy và cơ sở kinh doanh ở Việt Nam và khu vực. Ví dụ trong bài được viết chung, không nêu tên doanh nghiệp hay khách hàng nào. Trang có dùng công cụ AI hỗ trợ tra cứu và soạn thảo; mọi nội dung do người biên soạn kiểm tra và chịu trách nhiệm.</p>
<h2>Các trang học miễn phí khác của Peter Tran</h2>
<ul><li><a href="https://daynentang.com">Dạy Nền Tảng</a> – nền tảng học tập cho mọi lứa tuổi.</li>
<li><a href="https://kynanglamviec.com">Kỹ Năng Làm Việc</a> – kỹ năng đi làm, từ người mới tới quản lý.</li>
<li><a href="https://trachnhiemxahoi.com">Trách Nhiệm Xã Hội</a> – biết luật lao động, biết nơi nhờ giúp.</li>
<li><a href="https://tienganhcanban.com">Tiếng Anh Căn Bản</a> – tự học tiếng Anh.</li>
<li><a href="https://tamhonkhoe.com">Tâm Hồn Khỏe</a> – chăm sóc tinh thần.</li></ul>""",
    "en": """<h1>About</h1><img class="hero-badge" src="{{R}}assets/logo.svg" alt="Kinh Doanh Nhỏ logo" width="190" height="203">
<p class=lead><b>Kinh Doanh Nhỏ</b> (“Small Business”) is a free self-study site for people in Vietnam with little capital who want to run their own business, mostly as a registered household business (hộ kinh doanh).</p>
<h2>Who it is for</h2>
<p>People about to open a food stall, a shop or an online store, and existing household businesses that want to stay legal and manage money better. The main audience is Vietnamese; the English version supports NGOs, trainers, researchers and foreigners who work with Vietnamese small businesses. The site does not cover fundraising, mid-sized companies or import-export.</p>
<h2>How we write</h2>
<ul><li>Primary sources first: official legal texts, government pages, official statistics and peer-reviewed research.</li>
<li>Every legal text shows its number, issue date, effective date, current status and the date we checked it.</li>
<li>No income promises. Capital and profit figures are rough estimates with the date and area of the price check.</li>
<li>Neutral writing: we explain the law and practical steps, without political commentary.</li>
<li>English quotations of Vietnamese law are unofficial translations; the Vietnamese text prevails.</li>
<li>No data collection: no login, no cookies, no tracking.</li></ul>
<h2 id="nhan">How to read the labels</h2>
<ul><li><span class="tag ok">Verified</span> – checked against the original text or an official source.</li>
<li><span class="tag">Inference</span> – the editor's analysis, based on verified facts.</li>
<li><span class="tag">Expert judgement</span> – an estimate from experience, without official data. Use it as a rough guide only.</li>
<li><span class="tag chk">To be verified</span> – checking is not finished. Confirm with the competent authority before relying on it.</li></ul>
<h2>The editor</h2>
<p>Peter Tran – a social compliance, safety and management systems auditor with many years of work with factories and businesses in Vietnam and the region. Examples are general and never name any company or client. AI tools help with research and drafting; the editor checks and is responsible for all content.</p>
<h2>Other free sites by Peter Tran</h2>
<ul><li><a href="https://daynentang.com">Dạy Nền Tảng</a> – foundation learning for all ages.</li>
<li><a href="https://kynanglamviec.com">Kỹ Năng Làm Việc</a> – work skills, from first job to manager.</li>
<li><a href="https://trachnhiemxahoi.com">Trách Nhiệm Xã Hội</a> – labour law and where workers can get help.</li>
<li><a href="https://tienganhcanban.com">Tiếng Anh Căn Bản</a> – English self-study.</li>
<li><a href="https://tamhonkhoe.com">Tâm Hồn Khỏe</a> – mental and spiritual well-being.</li></ul>""",
}

DISC = {
    "vi": """<h1>Miễn trừ trách nhiệm</h1>
<p class=lead>Nội dung trên Kinh Doanh Nhỏ là thông tin tham khảo để tự học. Nội dung này không phải tư vấn pháp lý, thuế, kế toán hay đầu tư cho từng trường hợp cụ thể.</p>
<ul><li><b>Luật thay đổi thường xuyên.</b> Mỗi bài ghi “Đúng đến ngày”. Sau ngày đó, quy định có thể đã khác.</li>
<li><b>Hãy đối chiếu</b> với cơ quan thuế quản lý bạn, UBND cấp xã nơi đăng ký kinh doanh, hoặc luật sư, kế toán có chứng chỉ trước khi ra quyết định.</li>
<li><b>Con số về vốn, chi phí, lợi nhuận</b> là ước tính tham khảo. Giá thực tế khác nhau theo địa phương và thời điểm.</li>
<li><b>Không có cam kết thu nhập.</b> Kinh doanh luôn có rủi ro mất vốn.</li>
<li><b>Liên kết ngoài</b> dẫn tới trang của bên khác; trang này không kiểm soát nội dung ở đó.</li></ul>
<p>Thấy thông tin sai hoặc đã cũ, xin báo cho người biên soạn để sửa.</p>""",
    "en": """<h1>Disclaimer</h1>
<p class=lead>Content on Kinh Doanh Nhỏ is general information for self-study. It is not legal, tax, accounting or investment advice for any individual case.</p>
<ul><li><b>Laws change often.</b> Each article shows the date it was last checked. Rules may differ after that date.</li>
<li><b>Please confirm</b> with your tax office, the commune People's Committee where you registered, or a licensed lawyer or accountant before making decisions.</li>
<li><b>Capital, cost and profit figures</b> are rough estimates. Real prices vary by place and time.</li>
<li><b>No income promise.</b> Every business carries a risk of losing money.</li>
<li><b>External links</b> lead to other sites; we do not control their content.</li></ul>
<p>If you spot something wrong or out of date, please tell the editor.</p>""",
}


def about(L):
    o = other_of(L)
    page(L, L["p"]["about"], L["nav"][4], ABOUT[L["code"]], o["p"]["about"])
    page(L, L["p"]["disc"], L["nav"][5], DISC[L["code"]], o["p"]["disc"])


def mo_hinh(L):
    k = L["code"]
    page(L, quan_nho.DUONG[k], quan_nho.T[k]["ten"], quan_nho.than(k), quan_nho.DUONG["en" if k == "vi" else "vi"], quan_nho.T[k]["mo"])


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "_build/static", OUT)
    for L in LANGS.values():
        for fn in (home, curriculum, pillars, sectors, articles, about, mo_hinh):
            fn(L)
    V, E = LANGS["vi"], LANGS["en"]
    page(V, "404.html", V["t404"], f"<h1>{V['t404']}</h1><p>{V['m404']}</p><p lang='en'>{E['m404'].replace('{home}', '/en/').replace('{cur}', '/en/roadmap/')}</p>", None)
    urls = []
    for L in LANGS.values():
        urls += [L["pre"], quan_nho.DUONG[L["code"]]] + list(L["p"].values()) + [f'{L["p"]["pil"]}{p["code"]}/' for p in PILLARS]
        urls += [f'{L["p"]["arts"]}{a["slug"]}/' for a in ART[L["code"]]]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                    + "".join(f"<url><loc>{SITE}/{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    if not PREVIEW:
        leaked = [a["slug"] for k in ART for a in ART[k] if a.get("status") != "published"]
        assert not leaked, f"Bài nháp lọt ra public: {leaked}"
    if not PREVIEW:
        import lessons_json
        lessons_json.run(OUT)
    print(f"OK -> {OUT.name}/ : {len(ART['vi'])} bài VI, {len(ART['en'])} bài EN")


main()
