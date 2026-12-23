"""Mô hình "Thử mở quán nhỏ": đổi giá, giá vốn, chi phí, số khách để thấy lãi lỗ và điểm hòa vốn.
Hai bộ số mẫu lấy đúng từ bài nganh-ca-phe và diem-hoa-von. Đọc được khi tắt JS (bảng tính sẵn ở cuối trang)."""
import html
import json

DUONG = {"vi": "tinh-thu-quan-nho/", "en": "en/small-shop-simulator/"}
O = ["gia", "von", "ban", "ngay", "thue", "luong", "khac", "chu"]
MAU = {"cafe": dict(gia=20000, von=7000, ban=45, ngay=26, thue=3000000, luong=0, khac=1100000, chu=9000000),
       "banhmi": dict(gia=20000, von=11800, ban=100, ngay=26, thue=6000000, luong=5000000, khac=2750000, chu=6000000)}
# Tình huống: hệ số nhân hoặc phần đơn qua ứng dụng. Mọi mức đều là giả định.
TINH = {"mua": dict(ban=.7), "nl": dict(von=1.15), "nha": dict(thue=1.2), "app": dict(app=.4)}
PHI_APP, HOP = .25, 1000

T = {
    "vi": dict(
        ten="Thử mở quán nhỏ: đổi một con số, xem lãi lỗ",
        mo="Kéo giá bán, giá vốn, tiền thuê, số khách và xem quán còn lại bao nhiêu tiền mỗi tháng. Số ví dụ, tính ngay trên máy bạn.",
        lead="Mở quán giả trước khi mở quán thật. Đổi một con số, xem mỗi món bán trong ngày đang trả tiền cho việc gì, và cuối tháng còn lại bao nhiêu.",
        nhan="Mọi con số có sẵn là <b>ví dụ giả định</b>, lấy từ bài <a href='{{R}}bai/nganh-ca-phe/{{I}}'>Ngành cà phê</a> và <a href='{{R}}bai/diem-hoa-von/{{I}}'>Tính điểm hòa vốn</a>. Chưa tính thuế. Bạn nhập số nào, số đó chỉ nằm trên máy bạn, rời trang là mất.",
        h_doan="Đoán trước", doan="Xe cà phê mang đi, giá 20.000 đ một ly, giá vốn 7.000 đ. Mỗi ngày bán 45 ly, mở 26 ngày. Thuê chỗ, điện nước hết 4,1 triệu mỗi tháng. Chủ quán tự trả công 9 triệu. Cuối tháng quán còn lại bao nhiêu?",
        lua=["Khoảng 15 triệu", "Khoảng 2 triệu", "Lỗ"], bo_qua="Bỏ qua, xem luôn",
        tra=["15,2 triệu mới là lời gộp. Còn phải trả 13,1 triệu chi phí cố định nữa.", "Đúng rồi. Lời gộp 15,2 triệu, trừ 13,1 triệu chi phí cố định, còn 2,1 triệu.", "Chưa lỗ, nhưng sát lắm. Lời gộp 15,2 triệu, trừ 13,1 triệu chi phí cố định, còn 2,1 triệu."],
        h_ban="Bàn điều khiển", mau={"cafe": "Xe cà phê", "banhmi": "Tiệm bánh mì"}, mau_nhan="Bộ số mẫu",
        o=dict(gia="Giá bán một món", von="Giá vốn một món", ban="Số món bán mỗi ngày", ngay="Số ngày mở mỗi tháng", thue="Tiền thuê mỗi tháng", luong="Lương người làm mỗi tháng", khac="Điện, nước, khấu hao, khoản khác", chu="Công của chính bạn mỗi tháng"),
        dv=dict(ban="món", ngay="ngày"), h_neu="Chuyện gì xảy ra nếu…",
        neu={"mua": "Khách giảm 30%", "nl": "Nguyên liệu tăng 15%", "nha": "Tiền thuê tăng 20%", "app": "40% đơn qua ứng dụng"},
        neu_ghi="Đơn qua ứng dụng: giả định phí 25% giá bán và 1.000 đ hộp đựng. Phí thật xem trong hợp đồng của ứng dụng.",
        h_ngay="Một ngày bán hàng", chu_o="Mỗi ô là {k} món. Màu cho biết tiền lời của món đó trả cho khoản nào.",
        mon=dict(thue="Tiền thuê", luong="Lương người làm", khac="Điện, nước, khác", chu="Công của bạn", lai="Lãi", thieu="Còn thiếu", lomon="Món bán lỗ"),
        kq=dict(thu="Doanh thu", von="Giá vốn và phí theo đơn", gop="Lời gộp", cd="Chi phí cố định", con="Còn lại"),
        lai="Lãi {x} mỗi tháng", lo="Lỗ {x} mỗi tháng", hoa="Vừa hòa vốn",
        hv="Hòa vốn khi bán {n} món mỗi ngày.", hv0="Mỗi món đang lỗ, bán càng nhiều càng lỗ. Không có điểm hòa vốn.",
        tang="Nếu tăng giá thêm 10%, bạn có thể mất tới {p}% khách mà số tiền còn lại vẫn không giảm.",
        giam="Nếu giảm giá 10%, bạn phải bán thêm {p}% số món mới giữ được số tiền còn lại như cũ.", giam0="Nếu giảm giá 10%, mỗi món không còn lời.",
        chu0="Bạn đang để công của mình bằng 0. Phần còn lại này chính là tiền công của bạn, chưa phải lãi.",
        so="So với trước khi thêm tình huống: {x}.", lam="Về số mẫu",
        h_thu="Ba việc thử", thu=[
            ("Chọn xe cà phê, kéo công của bạn về 0. Quán lãi hơn thật không?", "Con số nhảy từ 2,1 triệu lên 11,1 triệu, nhưng quán không kiếm thêm đồng nào. 9 triệu đó là công bạn đứng bán. Bỏ nó ra khỏi bảng tính thì dễ tưởng quán đang lãi to."),
            ("Vẫn xe cà phê, bật “40% đơn qua ứng dụng”. Vẫn 45 ly mỗi ngày, sao lại lỗ?", "Ly bán tại chỗ lời 13.000 đ. Ly qua ứng dụng chỉ lời 7.000 đ: thu 15.000 đ sau phí, trừ giá vốn 7.000 đ và hộp 1.000 đ. Bình quân còn 10.600 đ, nên cần 48 ly mới hòa vốn. Bán 45 ly thì lỗ gần 0,7 triệu."),
            ("Chọn tiệm bánh mì, giảm giá từ 20.000 đ xuống 18.000 đ. Phải bán bao nhiêu ổ mới hòa vốn?", "Giá chỉ giảm 10% nhưng lời mỗi ổ giảm từ 8.200 đ xuống 6.200 đ. Số ổ hòa vốn tăng từ 93 lên 123 ổ mỗi ngày.")],
        h_bang="Bảng tính sẵn", bang_dau=["Tình huống", "Xe cà phê, 45 ly/ngày", "Tiệm bánh mì, 100 ổ/ngày"], goc="Như số mẫu",
        h_gioi="Mô hình này không biết gì", gioi=["Không đoán được bao nhiêu khách sẽ tới. Con số đó chỉ có khi bạn <a href='{{R}}bai/ban-thu-truoc-khi-thue-mat-bang/{{I}}'>bán thử</a>.", "Chưa tính hao hụt, thuế, tiền vốn bỏ ra lúc mở. Thuế xem bài <a href='{{R}}bai/thue-ho-kinh-doanh-2026/{{I}}'>Thuế hộ kinh doanh từ 2026</a>.", "Có tháng lãi vẫn có thể hết tiền mặt. Xem bài <a href='{{R}}bai/quy-du-phong/{{I}}'>Quỹ dự phòng</a>."],
        the=("Thử mở quán nhỏ", "Kéo giá bán, tiền thuê, số khách và xem quán lãi hay lỗ. Số ví dụ, không lưu gì.", "Thử ngay"), h_the="Thử trên mô hình",
        noi="Muốn đổi số và xem ngay kết quả: <a href='{u}'>Thử mở quán nhỏ</a>."),
    "en": dict(
        ten="Try running a small shop: change one number, watch the profit",
        mo="Move the price, unit cost, rent and customers, and see what the shop keeps each month. Sample figures, worked out on your own device.",
        lead="Open a pretend shop before the real one. Change one number, see which bill each item sold today is paying, and what is left at the end of the month.",
        nhan="All starting figures are <b>made-up examples</b> from our articles on <a href='{{R}}en/articles/sector-coffee-shop/{{I}}'>coffee shops</a> and the <a href='{{R}}en/articles/break-even-point/{{I}}'>break-even point</a>. Tax is not included. Whatever you type stays on your device and is gone when you leave.",
        h_doan="Guess first", doan="A takeaway coffee cart sells at VND 20,000 a cup, and each cup costs VND 7,000 to make. It sells 45 cups a day, 26 days a month. The pitch, electricity and water cost VND 4.1 million a month. The owner pays themselves VND 9 million. What is left at the end of the month?",
        lua=["About 15 million", "About 2 million", "A loss"], bo_qua="Skip, just show me",
        tra=["15.2 million is only the gross profit. There are still 13.1 million of fixed costs to pay.", "Right. Gross profit of 15.2 million, minus 13.1 million of fixed costs, leaves 2.1 million.", "Not a loss, but close. Gross profit of 15.2 million, minus 13.1 million of fixed costs, leaves 2.1 million."],
        h_ban="Controls", mau={"cafe": "Coffee cart", "banhmi": "Bánh mì stall"}, mau_nhan="Sample figures",
        o=dict(gia="Price per item", von="Cost per item", ban="Items sold per day", ngay="Days open per month", thue="Rent per month", luong="Staff wages per month", khac="Power, water, depreciation, other", chu="Your own pay per month"),
        dv=dict(ban="items", ngay="days"), h_neu="What happens if…",
        neu={"mua": "Customers drop 30%", "nl": "Ingredients rise 15%", "nha": "Rent rises 20%", "app": "40% of orders via an app"},
        neu_ghi="App orders assume a fee of 25% of the price plus VND 1,000 for a box. Check the real fee in the app's contract.",
        h_ngay="One day of selling", chu_o="Each square is {k} item(s). The colour shows which bill its profit pays.",
        mon=dict(thue="Rent", luong="Staff wages", khac="Power, water, other", chu="Your pay", lai="Profit", thieu="Still short", lomon="Sold at a loss"),
        kq=dict(thu="Sales", von="Item costs and order fees", gop="Gross profit", cd="Fixed costs", con="Left over"),
        lai="Profit of {x} a month", lo="Loss of {x} a month", hoa="Exactly break-even",
        hv="Break-even is {n} items a day.", hv0="Every item loses money, so selling more loses more. There is no break-even point.",
        tang="If you raise the price by 10%, you can lose up to {p}% of your customers and still keep the same amount.",
        giam="If you cut the price by 10%, you must sell {p}% more items to keep the same amount.", giam0="If you cut the price by 10%, no item makes a profit.",
        chu0="Your own pay is set to 0. What is left over is your wage, not profit.",
        so="Compared with before the “what if”: {x}.", lam="Back to sample figures",
        h_thu="Three things to try", thu=[
            ("Choose the coffee cart and move your own pay to 0. Is the shop really earning more?", "The figure jumps from 2.1 million to 11.1 million, yet the shop has not earned one đồng more. Those 9 million are your wage for standing there. Leave them out and the shop looks far better than it is."),
            ("Keep the coffee cart and switch on “40% of orders via an app”. Still 45 cups a day, so why a loss?", "A cup sold at the cart makes VND 13,000. A cup through the app makes only VND 7,000: 15,000 after the fee, minus 7,000 to make it and 1,000 for the box. The average falls to 10,600, so break-even is 48 cups. Selling 45 loses almost 0.7 million."),
            ("Choose the bánh mì stall and cut the price from VND 20,000 to 18,000. How many rolls to break even?", "The price falls only 10%, but profit per roll falls from VND 8,200 to 6,200. Break-even rises from 93 to 123 rolls a day.")],
        h_bang="Worked results", bang_dau=["Situation", "Coffee cart, 45 cups a day", "Bánh mì stall, 100 rolls a day"], goc="Sample figures",
        h_gioi="What this model cannot tell you", gioi=["It cannot guess how many customers will come. You only learn that by <a href='{{R}}en/articles/sell-small-before-renting/{{I}}'>selling small first</a>.", "It leaves out waste, tax and the money needed to open. For tax, see <a href='{{R}}en/articles/household-business-tax-2026/{{I}}'>household business tax from 2026</a>.", "A shop can make a profit in a month and still run out of cash. See <a href='{{R}}en/articles/cash-reserve/{{I}}'>the cash reserve</a>."],
        the=("Try running a small shop", "Move the price, rent and customers and see profit or loss. Sample figures, nothing is saved.", "Try it now"), h_the="Try the model",
        noi="To change the numbers and see the result at once: <a href='{u}'>Try running a small shop</a>."),
}


def tinh(d, bat=()):
    """Kết quả một tháng. quan-nho.js dùng đúng công thức này."""
    d, app = dict(d), 0
    for k in bat:
        for x, h in TINH[k].items():
            if x == "app":
                app = h
            else:
                d[x] *= h
    loi = d["gia"] - d["von"] - app * (d["gia"] * PHI_APP + HOP)
    cd = d["thue"] + d["luong"] + d["khac"] + d["chu"]
    return dict(loi=loi, con=d["ban"] * d["ngay"] * loi - cd)


def tien(L, v):
    s = f"{abs(round(v)):,}"
    return s.replace(",", ".") + " đ" if L == "vi" else "VND " + s


def _o(L, t, k):
    lon = {"gia": (1000, 100000, 500), "von": (0, 80000, 100), "ban": (1, 300, 1), "ngay": (1, 31, 1)}.get(k, (0, 30000000, 100000))
    dv = t["dv"].get(k, "đ" if L == "vi" else "VND")
    v = MAU["cafe"][k]
    return (f'<div class="o-so"><label for="o-{k}">{t["o"][k]} <span>({dv})</span></label>'
            f'<input type="number" inputmode="numeric" id="o-{k}" data-o="{k}" min="0" step="any" value="{v}">'
            f'<input type="range" data-keo="{k}" min="{lon[0]}" max="{lon[1]}" step="{lon[2]}" value="{v}" aria-label="{t["o"][k]}"></div>')


def than(L):
    t = T[L]
    e = html.escape
    dl = json.dumps(dict(L=L, mau=MAU, tinh=TINH, phi=PHI_APP, hop=HOP,
                         chu={k: t[k] for k in ("tra", "mon", "lai", "lo", "hoa", "hv", "hv0", "tang", "giam", "giam0", "chu0", "so", "chu_o")}),
                    ensure_ascii=False).replace("<", "\\u003c")

    def kq(ten, bat):
        r = [tinh(MAU[m], bat)["con"] for m in MAU]
        return f"<tr><td>{ten}</td>" + "".join(f"<td>{(t['lai'] if v >= 0 else t['lo']).split('{x}')[0]}{tien(L, v)}</td>" for v in r) + "</tr>"
    bang = kq(t["goc"], ()) + "".join(kq(t["neu"][k], (k,)) for k in TINH)
    return f"""<h1>{t['ten']}</h1><p class="lead">{t['lead']}</p>
<p class="note">{t['nhan']}</p>
<div id="quan" class="can-js">
<section class="doan-q" id="doan"><h2>{t['h_doan']}</h2><p>{t['doan']}</p>
<div class="hang-nut">{"".join(f'<button type="button" class="btn ghost" data-doan="{i}">{x}</button>' for i, x in enumerate(t['lua']))}<button type="button" class="lien" data-doan="bo">{t['bo_qua']}</button></div></section>
<div id="may" hidden>
<p class="sum" id="tra-loi" role="status" hidden></p>
<div class="dau-q"><p class="to" id="to" role="status"></p><p id="hv"></p></div>
<div class="quan-luoi">
<section class="ket-q"><h2>{t['h_ngay']}</h2><div id="mot-ngay" class="o-ngay" role="img"></div><p class="small muted" id="chu-o"></p><ul class="chu-giai" id="chu-giai"></ul>
<dl class="bang-q">{"".join(f'<div class="d-{k}"><dt>{x}</dt><dd id="k-{k}"></dd></div>' for k, x in t['kq'].items())}</dl>
<ul class="nhan-xet" id="nhan-xet"></ul></section>
<section class="ban-q"><h2>{t['h_ban']}</h2>
<div class="hang-nut" role="group" aria-label="{t['mau_nhan']}">{"".join(f'<button type="button" class="nut-chon" data-mau="{k}" aria-pressed="{"true" if k == "cafe" else "false"}">{x}</button>' for k, x in t['mau'].items())}</div>
{"".join(_o(L, t, k) for k in O)}
<h3>{t['h_neu']}</h3><div class="hang-nut">{"".join(f'<button type="button" class="nut-chon" data-tinh="{k}" aria-pressed="false">{x}</button>' for k, x in t['neu'].items())}</div>
<p class="small muted">{t['neu_ghi']}</p><button type="button" class="lien" id="lam-lai">{t['lam']}</button></section>
</div></div></div>
<h2>{t['h_thu']}</h2>{"".join(f'<details class="thu-q"><summary>{e(a)}</summary><p>{e(b)}</p></details>' for a, b in t['thu'])}
<h2>{t['h_bang']}</h2><div class="tbl"><table><thead><tr>{"".join(f'<th>{x}</th>' for x in t['bang_dau'])}</tr></thead><tbody>{bang}</tbody></table></div>
<h2>{t['h_gioi']}</h2><ul>{"".join(f'<li>{x}</li>' for x in t['gioi'])}</ul>
<script type="application/json" id="du-lieu">{dl}</script>
<script src="{{{{R}}}}assets/quan-nho.js" defer></script>"""


def the(L):
    a, b, c = T[L]["the"]
    return f'<ul class="cards"><li><a class="card" href="{{{{R}}}}{DUONG[L]}{{{{I}}}}"><b>{a}</b><span>{b}</span><span class="doc-them">{c} →</span></a></li></ul>'


NOI_BAI = {"diem-hoa-von", "gia-von-gia-ban-tien-loi", "dinh-gia-ban", "nganh-ca-phe", "phi-san-loi-that-moi-don", "tu-tra-luong-cho-minh"}


def noi(L, slug_vi):
    """Dòng dẫn sang mô hình ở cuối phần tóm tắt của các bài liên quan."""
    return '<p class="note">' + T[L]["noi"].format(u="{{R}}" + DUONG[L] + "{{I}}") + "</p>" if slug_vi in NOI_BAI else ""
