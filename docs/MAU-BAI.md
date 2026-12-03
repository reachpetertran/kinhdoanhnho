# Mẫu bài kinhdoanhnho.com

Lưu bài tiếng Việt ở `content/bai/<slug>.md`, bài tiếng Anh ở `content/en/<slug-en>.md` (thêm `pair: <slug-viet>`).
Bài nháp (chờ Peter duyệt) và bài nhạy cảm: VI ở `content/nhap/`, EN ở `content/nhap/en/` (không lên GitHub). Duyệt xong thì chuyển sang `content/bai/` và `content/en/`, đổi `status: published`, thêm `slug:` vào mục tương ứng trong `data/lotrinh.yaml`.

```yaml
---
slug: thue-ho-kinh-doanh-2026
order: 1
status: published            # hoặc draft
title: "Tiêu đề bài"
short: Một câu mô tả ngắn hiện trên thẻ bài.
pillar: thue                 # phap-ly | thue | quan-ly-tien | kiem-chung | nganh | lao-dong | phat-trien
sector: quan-an              # chỉ với bài ngành (mã trong data/nganh.yaml)
checked: 04/12/2026          # Đúng đến ngày
summary:                     # tóm tắt 3 dòng, kết luận trước
  - ...
  - ...
  - ...
legal:                       # Căn cứ pháp lý: số hiệu, ngày ban hành, hiệu lực, tình trạng
  - "Nghị định .../2026/NĐ-CP, ban hành dd/mm/yyyy, hiệu lực dd/mm/yyyy – còn hiệu lực"
sources:
  - t: Tên văn bản hoặc nguồn
    u: https://...
    d: 04/12/2026            # ngày tra cứu
upcoming: |
  Dự thảo ... **Chưa phải luật.**
---
```

Thân bài (Markdown), theo thứ tự:
1. Nội dung chính, chia theo bước hoặc câu hỏi người đọc hay hỏi (trích nguyên văn ngắn khi cần).
2. Ví dụ tính toán (bảng, ghi "ví dụ giả định").
3. Checklist việc cần làm.
4. Rủi ro và lỗi thường gặp.
5. Đối chiếu với ai (cơ quan thuế, UBND xã…).

Bài ngành thêm: vốn ước tính (ghi thời điểm, khu vực), chi phí vận hành, kỹ năng, pháp lý riêng, rủi ro, lý do thất bại,
yếu tố thành công, mô hình phù hợp, lộ trình, bảng điểm, "ai nên làm, ai không nên".

Nhãn trong bài: **[Đã xác nhận]** · **[Suy luận]** · **[Đánh giá chuyên môn]** · **[Cần kiểm chứng]**.
Bản tiếng Anh ghi: trích dẫn luật là bản dịch không chính thức, bản tiếng Việt có giá trị.
