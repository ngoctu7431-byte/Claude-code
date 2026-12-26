"""Xuất ẢNH "ĐƠN BÁN HÀNG" (PNG) theo mẫu Tú duyệt (12/11/2026) — để Tú lưu hình gửi khách.

Chỉ cần Python + Pillow (chạy được trên app điện thoại có chạy code). Font + logo kèm trong assets/.
Dùng: python3 in_don_ban_hang.py <don.json> <out.png>
don.json lấy từ get_document Sales Order, các khoá:
  name, transaction_date, delivery_date, customer_name, tax_id, contact_mobile (hoặc contact_phone),
  address_display, contact_display, set_warehouse, sales_person (= sales_team[0].sales_person),
  items[{item_code, item_name, uom, qty, rate, amount, ghi_chu}], net_total, total_taxes_and_charges,
  rounded_total, crm_ghi_chu_giao (ghi chú đơn — in dưới dòng Bằng chữ)
  khong_gia: true → in "PHIẾU XUẤT KHO" KHÔNG giá (bỏ cột đơn giá, thành tiền, bằng chữ, tổng tiền; Tú xin 26/12/2026)
"""
import json, os, re, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, '..', 'assets')
F_REG = os.path.join(A, 'DejaVuSans.ttf')
F_BOLD = os.path.join(A, 'DejaVuSans-Bold.ttf')
LOGO = os.path.join(A, 'logo-ntc.png')
K = 2  # hệ số phóng (ảnh nét)

SO = ['không', 'một', 'hai', 'ba', 'bốn', 'năm', 'sáu', 'bảy', 'tám', 'chín']


def doc3(n, day_du):
    tram, chuc, dv = n // 100, n // 10 % 10, n % 10
    out = []
    if day_du or tram:
        out.append(SO[tram] + ' trăm')
    if chuc > 1:
        out.append(SO[chuc] + ' mươi')
        if dv == 1:
            out.append('mốt')
        elif dv == 5:
            out.append('lăm')
        elif dv:
            out.append(SO[dv])
    elif chuc == 1:
        out.append('mười')
        if dv == 5:
            out.append('lăm')
        elif dv:
            out.append(SO[dv])
    elif dv:
        if day_du or tram:
            out.append('lẻ')
        out.append(SO[dv])
    return ' '.join(out)


def bang_chu(n):
    n = int(round(n))
    if n == 0:
        return 'Không đồng.'
    donvi = ['', ' nghìn', ' triệu', ' tỷ']
    nhom = []
    while n:
        nhom.append(n % 1000)
        n //= 1000
    parts = [doc3(nhom[i], i < len(nhom) - 1) + donvi[i] for i in range(len(nhom) - 1, -1, -1) if nhom[i]]
    s = ' '.join(parts)
    return s[0].upper() + s[1:] + ' đồng.'


def so(x):
    return f"{int(round(x)):,}".replace(',', '.')


def ngay(d):
    y, m, dd = d.split('-')
    return f"{dd}/{m}/{y}"


def font(size, bold=False):
    return ImageFont.truetype(F_BOLD if bold else F_REG, size * K)


def wrap(draw, text, f, width):
    lines = []
    for para in str(text or '').split('\n'):
        cur = ''
        for w in para.split(' '):
            t = (cur + ' ' + w).strip()
            if draw.textlength(t, font=f) <= width or not cur:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def render(d, out):
    W = 780
    img = Image.new('RGB', (W * K, 3000 * K), 'white')
    dr = ImageDraw.Draw(img)
    S = lambda v: int(v * K)
    LH = 17  # chiều cao dòng

    def text(x, y, s, f, fill='black', anchor='la'):
        dr.text((S(x), S(y)), s, font=f, fill=fill, anchor=anchor)

    def rect(x0, y0, x1, y1, w=1, fill=None):
        dr.rectangle([S(x0), S(y0), S(x1), S(y1)], outline='black', width=max(1, S(w)), fill=fill)

    def para(x, y, s, f, width):
        ls = wrap(dr, s, f, S(width))
        for i, l in enumerate(ls):
            text(x, y + i * LH, l, f)
        return len(ls) * LH

    f11, f11b, f12, f12b = font(11), font(11, True), font(12), font(12, True)
    M = 22
    # Đầu trang
    lg = Image.open(LOGO).convert('RGB')
    lg = lg.resize((S(88), S(88 * lg.height / lg.width)))
    img.paste(lg, (S(M), S(14)))
    text(125, 18, 'CÔNG TY CỔ PHẦN SẢN XUẤT VÀ THƯƠNG MẠI NỆM THÀNH CÔNG', f12b)
    text(125, 38, 'Mã số thuế: 1102015078 · Website: www.nemthanhcong.com', f11)
    text(125, 56, 'Địa chỉ: Đường số 8, Cụm Công Nghiệp Hoàng Gia, ấp Mới 2, Xã Mỹ Hạnh, Tỉnh Tây Ninh', f11)
    dr.line([S(M), S(88), S(W - M), S(88)], fill='black', width=S(1))
    y, m, dd = d['transaction_date'].split('-')
    kg = bool(d.get('khong_gia'))
    text(W / 2, 112, 'PHIẾU XUẤT KHO' if kg else 'ĐƠN BÁN HÀNG', font(19, True), anchor='ma')
    text(W / 2, 142, f"Số: {d['name']} · Ngày {dd} tháng {m} năm {y}", f11b, anchor='ma')

    # Hai khung
    addr = re.sub(r'\s*<br>\s*', ', ', d.get('address_display') or '')
    addr = re.sub(r'Email:.*', '', addr)
    addr = re.sub(r'(,\s*)+', ', ', addr).strip(' ,')
    kho = re.sub(r'\s*-\s*TC$', '', d.get('set_warehouse') or '')
    top = 168
    L0, L1, R0, R1 = M, 455, 465, W - M
    kv_l = [('Tên khách hàng', d.get('customer_name')), ('Mã số thuế', d.get('tax_id')),
            ('Điện thoại', d.get('contact_mobile') or d.get('contact_phone')), ('Địa chỉ giao', addr),
            ('Người nhận hàng', d.get('contact_display'))]
    kv_r = [('Hạn giao hàng', ngay(d['delivery_date'])), ('Kho xuất', kho), ('Nhân viên bán', d.get('sales_person'))]

    def box(x0, x1, title, kv):
        yy = top + 8
        text(x0 + 8, yy, title, f11b)
        yy += 20
        for k_, v in kv:
            text(x0 + 8, yy, k_, f11)
            yy += para(x0 + 112, yy, v or '', f11b, x1 - x0 - 120)
        return yy + 4

    hl = box(L0, L1, 'KHÁCH HÀNG', kv_l)
    hr = box(R0, R1, 'THÔNG TIN ĐƠN', kv_r)
    rect(L0, top, L1, hl, 1.5)
    rect(R0, top, R1, hr, 1.5)

    # Bảng hàng
    cols = [('STT', 32, 'c'), ('Mã hàng', 82, 'l'), ('Tên hàng', 0, 'l'), ('ĐVT', 40, 'c'), ('Số lượng', 62, 'r'),
            ('Đơn giá\n(chưa VAT)', 78, 'r'), ('Thành tiền', 84, 'r'), ('Ghi chú', 100, 'l')]
    if kg:
        cols = cols[:5] + [('Ghi chú', 180, 'l')]
    fixed = sum(c[1] for c in cols)
    cols[2] = ('Tên hàng', (W - 2 * M) - fixed, 'l')
    xs = [M]
    for c in cols:
        xs.append(xs[-1] + c[1])
    ty = max(hl, hr) + 18

    def row(cells, fonts, fill=None, min_h=0):
        wrapped = [wrap(dr, str(v), fonts[i], S(cols[i][1] - 10)) for i, v in enumerate(cells)]
        h = max(min_h, max(len(w) for w in wrapped) * LH + 12)
        nonlocal ty
        for i in range(len(cols)):
            rect(xs[i], ty, xs[i + 1], ty + h, 1, fill)
            lines = wrapped[i]
            y0 = ty + (h - len(lines) * LH) / 2 + 2
            for j, l in enumerate(lines):
                al = cols[i][2]
                if al == 'c':
                    text((xs[i] + xs[i + 1]) / 2, y0 + j * LH, l, fonts[i], anchor='ma')
                elif al == 'r':
                    text(xs[i + 1] - 5, y0 + j * LH, l, fonts[i], anchor='ra')
                else:
                    text(xs[i] + 5, y0 + j * LH, l, fonts[i])
        ty += h

    nc = len(cols)
    row([c[0] for c in cols], [f11b] * nc, fill=(230, 230, 230), min_h=44)
    for i, it in enumerate(d['items'], 1):
        cells = [i, it['item_code'], it['item_name'], it['uom'], so(it['qty'])]
        cells += [it.get('ghi_chu') or ''] if kg else [so(it['rate']), so(it['amount']), it.get('ghi_chu') or '']
        row(cells, [f11] * nc, min_h=38)
    tong = ['', '', 'Tổng', '', so(sum(it['qty'] for it in d['items']))]
    tong += [''] if kg else ['', so(d['net_total']), '']
    row(tong, [f11, f11, f11b, f11, f11b] + [f11] * (nc - 5))

    # Chân trang
    fy = ty + 14
    left_w = 420
    yl = fy
    if kg:
        left_w = W - 2 * M
    lines = [] if kg else wrap(dr, 'Bằng chữ: ' + bang_chu(d['rounded_total']), f11, S(left_w))
    for l in lines:
        text(M, yl, l, f11)
        yl += LH
    gc = (d.get('crm_ghi_chu_giao') or '').strip()
    if gc:
        yl += 4
        yl += para(M, yl, 'Ghi chú: ' + gc, f11, left_w)
    if kg:
        H = yl + 20
        img.crop((0, 0, W * K, S(H))).save(out)
        return
    rx0, rx1 = W - M - 280, W - M
    text(rx0, fy, 'Cộng tiền hàng', f11); text(rx1, fy, so(d['net_total']), f11, anchor='ra')
    text(rx0, fy + 22, 'Thuế GTGT 8%', f11); text(rx1, fy + 22, so(d['total_taxes_and_charges']), f11, anchor='ra')
    dr.line([S(rx0), S(fy + 42), S(rx1), S(fy + 42)], fill='black', width=S(1))
    text(rx0, fy + 50, 'Tổng thanh toán', f12b); text(rx1, fy + 50, so(d['rounded_total']), f12b, anchor='ra')
    H = max(yl, fy + 72) + 20
    img.crop((0, 0, W * K, S(H))).save(out)


if __name__ == '__main__':
    render(json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2])
