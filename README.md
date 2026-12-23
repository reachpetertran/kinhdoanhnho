# kinhdoanhnho.com

Mã nguồn website **Kinh Doanh Nhỏ** – tự học mở hộ kinh doanh: vốn nhỏ, làm đúng luật, giữ được tiền. Biên soạn: Peter Tran.

- Song ngữ: tiếng Việt `/`, tiếng Anh `/en/`.
- Trang tĩnh (HTML/CSS), không đăng nhập, không cookie, không công cụ theo dõi, không tải mã hay phông chữ bên ngoài.
- Nội dung tự viết: CC BY-NC-SA 4.0. Văn bản pháp luật trích dẫn không thuộc đối tượng bảo hộ quyền tác giả.

## Cấu trúc
```
data/chude.yaml        7 trụ cột nội dung
data/nganh.yaml        12 ngành (slug: bài trụ cột của ngành khi đã đăng)
data/lotrinh.yaml      lộ trình học theo thứ tự
content/bai/*.md       bài tiếng Việt đã đăng
content/en/*.md        bài tiếng Anh (pair: slug bài tiếng Việt)
content/nhap/          nháp nhạy cảm – KHÔNG đưa lên GitHub (.gitignore)
docs/MAU-BAI.md        mẫu bài (front matter + khung)
_build/build.py        sinh public/ ; --preview sinh preview/ có cả bài nháp
_build/quan_nho.py     trang mô hình "Thử mở quán nhỏ" (VI, EN); JS ở _build/static/assets/quan-nho.js
_build/art/logo_art.py sinh logo (phương án A/B/C)
public/                Cloudflare Pages phục vụ thư mục này
```

## Build
```
pip install markdown pyyaml
python3 _build/build.py
```
Cloudflare Pages: build command để trống · output `public` · nhánh `main`.
