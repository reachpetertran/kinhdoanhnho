// Thử mở quán nhỏ: mọi phép tính chạy trên máy người đọc, không lưu, không gửi.
(function () {
  'use strict';
  const goc = document.getElementById('quan'), D = JSON.parse(document.getElementById('du-lieu').textContent), C = D.chu, vi = D.L === 'vi';
  const $ = id => document.getElementById(id), tim = (q, g) => [...(g || goc).querySelectorAll(q)];
  const KHOAN = ['thue', 'luong', 'khac', 'chu'], TOI_DA = 150;
  let s = { ...D.mau.cafe }, mau = 'cafe', bat = new Set();
  const so = v => Math.round(v).toLocaleString(vi ? 'vi-VN' : 'en-US'), tien = v => vi ? so(v) + ' đ' : 'VND\u00a0' + so(v);
  const am = v => (v < 0 ? '−' : '') + tien(Math.abs(v));

  function tinh(goc_, bat_) { // cùng công thức với tinh() trong _build/quan_nho.py
    const d = { ...goc_ }; let app = 0;
    for (const k of bat_) for (const [x, h] of Object.entries(D.tinh[k])) { if (x === 'app') app = h; else d[x] *= h; }
    const loi = d.gia - d.von - app * (d.gia * D.phi + D.hop), mon = d.ban * d.ngay, cd = KHOAN.reduce((a, k) => a + d[k], 0);
    return { d, app, loi, thu: mon * d.gia, gop: mon * loi, cd, con: mon * loi - cd, hv: loi > 0 && d.ngay > 0 ? cd / loi / d.ngay : null };
  }

  // Một ngày: tiền lời của từng món lần lượt trả cho thuê, lương, khoản khác, công chủ, rồi mới tới lãi.
  function veNgay(q) {
    const can = q.hv === null ? 0 : Math.ceil(q.hv - 1e-9), ban = Math.round(q.d.ban), tong = Math.max(ban, Math.min(can, ban * 4)), k = Math.max(1, Math.ceil(tong / TOI_DA));
    const moc = []; let tich = 0; if (q.loi > 0 && q.d.ngay > 0) for (const x of KHOAN) { tich += q.d[x] / q.loi / q.d.ngay; moc.push([x, tich]); }
    const dem = {}, manh = document.createDocumentFragment();
    for (let i = 0; i < tong; i += k) {
      const giua = i + Math.min(k, tong - i) / 2, o = document.createElement('i'), loai = giua > ban || q.loi <= 0 ? 'thieu' : (moc.find(m => giua <= m[1]) || ['lai'])[0];
      o.className = 'q-' + loai; dem[loai] = (dem[loai] || 0) + Math.min(k, tong - i); manh.append(o);
    }
    $('mot-ngay').replaceChildren(manh);
    const ten = x => C.mon[x === 'thieu' && q.loi <= 0 ? 'lomon' : x];
    const muc = [...KHOAN, 'lai', 'thieu'].filter(x => dem[x]);
    $('chu-giai').replaceChildren(...muc.map(x => { const li = document.createElement('li'), i = document.createElement('i'); i.className = 'q-' + x; li.append(i, `${ten(x)}: ${so(dem[x])}`); return li; }));
    $('mot-ngay').setAttribute('aria-label', muc.map(x => `${ten(x)} ${so(dem[x])}`).join(', '));
    $('chu-o').textContent = C.chu_o.replace('{k}', k).replace('(s)', k > 1 ? 's' : '');
  }

  function ve() {
    const q = tinh(s, bat), to = $('to'), chan = Math.abs(q.con) < 500;
    to.textContent = chan ? C.hoa : (q.con > 0 ? C.lai : C.lo).replace('{x}', tien(Math.abs(q.con)));
    to.className = 'to ' + (chan || q.con > 0 ? 'duong' : 'am');
    $('hv').textContent = q.hv === null ? C.hv0 : C.hv.replace('{n}', so(Math.ceil(q.hv - 1e-9)));
    $('k-thu').textContent = tien(q.thu); $('k-von').textContent = '−' + tien(q.thu - q.gop); $('k-gop').textContent = am(q.gop); $('k-cd').textContent = '−' + tien(q.cd); $('k-con').textContent = am(q.con);
    const nx = [], buoc = q.d.gia * .1 * (1 - q.app * D.phi);
    if (bat.size) { const c = q.con - tinh(s, []).con; nx.push(C.so.replace('{x}', (c > 0 ? '+' : '−') + tien(Math.abs(c)))); }
    if (s.chu === 0 && q.con > 0) nx.push(C.chu0);
    if (q.loi > 0) { nx.push(C.tang.replace('{p}', so(Math.floor(100 * buoc / (q.loi + buoc))))); nx.push(q.loi - buoc > 0 ? C.giam.replace('{p}', so(Math.ceil(100 * buoc / (q.loi - buoc) - 1e-9))) : C.giam0); }
    $('nhan-xet').replaceChildren(...nx.map(x => { const li = document.createElement('li'); li.textContent = x; return li; }));
    veNgay(q);
    tim('[data-mau]').forEach(b => b.setAttribute('aria-pressed', b.dataset.mau === mau)); tim('[data-tinh]').forEach(b => b.setAttribute('aria-pressed', bat.has(b.dataset.tinh)));
  }
  function ghiO(tru) { tim('[data-o]').forEach(i => { if (i !== tru) i.value = s[i.dataset.o]; }); tim('[data-keo]').forEach(i => { if (i !== tru) i.value = s[i.dataset.keo]; }); }
  function mo(chon) { $('doan').hidden = true; $('may').hidden = false; if (chon !== 'bo') { const t = $('tra-loi'); t.hidden = false; t.textContent = C.tra[+chon]; } ve(); }

  goc.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if (b.dataset.doan) return mo(b.dataset.doan);
    if (b.dataset.mau || b.id === 'lam-lai') { mau = b.dataset.mau || mau; s = { ...D.mau[mau] }; bat.clear(); $('tra-loi').hidden = true; ghiO(); }
    if (b.dataset.tinh) { $('tra-loi').hidden = true; const k = b.dataset.tinh; if (!bat.delete(k)) bat.add(k); }
    ve();
  });
  goc.addEventListener('input', ev => {
    const i = ev.target, k = i.dataset.o || i.dataset.keo; if (!k) return;
    let v = parseFloat(i.value); if (!isFinite(v) || v < 0) v = 0; if (k === 'ngay') v = Math.min(31, v); if (k === 'ban') v = Math.min(5000, Math.round(v)); s[k] = Math.min(v, 1e9);
    $('tra-loi').hidden = true; ghiO(i); ve();
  });
  goc.addEventListener('change', () => ghiO());
  ghiO(); goc.classList.remove('can-js');
})();
