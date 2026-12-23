"""Xuất public/lessons.json (định dạng chung v1 của các site Peter Tran): danh sách bài đã đăng, để cổng chiduong.daynentang.com
và các app cùng hệ dẫn link tới đúng bài. Chỉ có tên, mô tả, link; không chép nội dung bài, không có dữ liệu người dùng.

Chạy riêng, không sinh lại trang:   python3 _build/lessons_json.py
build.py cũng gọi run() ở cuối mỗi lần build.
"""
import json, re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
SITE = "kinhdoanhnho.com"


def doc(folder):
    """Front matter của các bài đã đăng, theo thứ tự `order`."""
    out = []
    for f in sorted((ROOT / folder).glob("*.md")):
        m = re.match(r"^---\n(.*?)\n---\n", f.read_text(encoding="utf-8"), re.S)
        meta = yaml.safe_load(m.group(1))
        if meta.get("status") == "published":
            out.append(meta)
    return sorted(out, key=lambda a: a.get("order", 99))


def iso(d):
    """18/11/2026 -> 2026-11-18"""
    ng, th, nam = str(d).split("/")
    return f"{nam}-{int(th):02d}-{int(ng):02d}"


def lay_bai():
    en = {a["pair"]: a["slug"] for a in doc("content/en") if a.get("pair")}
    bai = []
    for a in doc("content/bai"):
        b = {"id": a["slug"], "khoa": a["pillar"], "tieu_de": a["title"], "mo_ta": a["short"],
             "url": f"https://{SITE}/bai/{a['slug']}/", "kiem_ngay": iso(a["checked"])}
        if a["slug"] in en:
            b["url_en"] = f"https://{SITE}/en/articles/{en[a['slug']]}/"
        bai.append(b)
    return bai


def run(out=None):
    bai = lay_bai()
    urls = [b["url"] for b in bai]
    assert len(urls) == len(set(urls)), "Trùng url trong lessons.json"
    body = {"phien_ban": "v1", "site": SITE, "giay_phep": "CC BY-NC-SA 4.0", "so_bai": len(bai), "bai": bai}
    dest = Path(out or ROOT / "public") / "lessons.json"
    dest.write_text(json.dumps(body, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"lessons.json: {len(bai)} bài")


if __name__ == "__main__":
    run()
