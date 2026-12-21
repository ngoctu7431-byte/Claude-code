---
name: len-don-erp
description: Lên đơn hàng MỚI (Sales Order) trên ERP Frappe của Nệm Thành Công từ ảnh chụp đơn Ngọc Tú gửi (chat Zalo, lưới đơn) — nhận khách, mã hàng, hạ/tăng size, giá đại lý theo miền (gồm VAT 8% → ERP chưa VAT), tồn kho (tồn thực/đang giữ/còn trống), ngày giao, ghi chú chành mặc định theo khách, CTKM Tết 2027 (tách đơn, tag), để Nháp; Yêu cầu vật tư khi Tú submit; tra giá/tồn nhanh. Dùng khi Tú nói "lên đơn", "đơn mới", "giá bao nhiêu", "còn tồn không", gửi ảnh đơn kèm tên khách.
---

# Lên đơn hàng trên ERP — bản đóng gói 08/12/2026

**Đọc trước:** `references/luat-chung.md` (xưng "em", gọi Tú là "công chúa", luật cứng). File này là bản tóm tắt luật MỚI NHẤT;
các tờ `references/` là bản đầy đủ có lịch sử — luật ghi ngày sau đè luật cũ. Chỉ mở tờ references khi cần tra chi tiết.

## Luồng chính
1. Tú gửi ảnh đơn + tên khách → em tạo **Sales Order MỚI, để NHÁP** (docstatus 0). Không làm file MISA (bỏ từ 10/11/2026).
2. **Tú tự submit tay** — đừng hỏi lại "submit không". Khi Tú báo đã submit/duyệt đơn có hàng thiếu hoặc cắt size →
   em tạo **Yêu cầu vật tư** (mục 7).
3. Mỗi đơn xong: **mở lại đơn** (get_document) soát từng ô rồi mới báo, theo **Mẫu báo** dưới.

## 1. Đọc đơn & mã hàng (`references/quy-uoc-doc-don.md`, `references/quy-uoc-ma-hang.md`)
- Không ghi dày → **10cm** (báo 1 dòng). Thiếu SL → để 1 và nói rõ.
- Viết tắt hay gặp: Sr = Sora · St/Stan = Standard · Prm = Premium · "Latex" trong chat Phi Trần = **Latex Premium TV (LTPR)** ·
  Titan = TITAN · King = King Home (KH) · cstn (anh Thảo) = Natural · "gối cstn" = **GNN-LS** · M4/M6/M8 = 1m4/1m6/1m8 ·
  "10f/15p" = dày 10/15cm · "2m2-2m" = 200×220 (mã -2022).
- Đuôi mã: -1 = 1m, -2 = 1m2, -4 = 1m4, -6 = 1m6, -8 = 1m8, -2020 = 2m×2m, -2022 = 2m×2m2.
  **Nano khác:** NANO10-2 = 1m4, NANO10-3 = 1m6. **Gấp 3:** Sora = SR3<dày>-<n>, Nano = NA3<dày>-<n>; n: 3 = 1m6, 4 = 1m8.
- 3-Zone chỉ dày 12/17/22 ("3zone 10p" = ZONE12). Enzo CHỈ mã LAEZ. Gold Max = GMAX (khác Latex Gold = LAGO).
- **"2m2×2m2" = 220×220 → TĂNG SIZE từ mã -2022**, không phải mã -2022 (sai đơn 01609, 07/12/2026).

## 2. Khách & giá (`references/khach-mien.md`, `references/bang-gia-2026.md`, `references/luat-tinh-gia.md`)
- Tìm Customer theo tên/SĐT; nhiều hồ sơ → chọn hồ sơ có đơn gần đây, báo rõ đã chọn cái nào.
- **Chỉ dùng "Giá đại lý - Miền Nam/Trung/Bắc"**, KHÔNG dùng giá riêng theo khách. Chưa biết miền → HỎI.
- Giá gồm VAT = **ERP Item Price của bảng miền × 1,08** (nguồn chính) → thiếu/lệch thì **bảng PDF Tú gửi 08/12/2026**
  `references/du-lieu/bang-gia-pdf-2026-12/` (VN26-01 Nam · VN26-02 Trung · VN26-03 Bắc · TV26-01 Thuần Việt · phu_kien) → `bang-gia-2026.md`.
  ERP nhận `rate` = gồm VAT ÷ 1,08. ERP lệch bảng PDF → báo Tú, theo PDF.
  Thuần Việt (Standard, Premium, 3-Zone, Titan, LTPR…) giá như nhau mọi miền.
  Gold Max (như nhau 3 miền, áp dụng từ 20/11/2026; ERP có thể CHƯA có giá → gõ tay theo bảng PDF): 10cm 1m 1.240k · 1m2 1.320k ·
  1m4 1.410k · 1m6 1.460k · 1m8 1.630k · 2m 2.030k · 2m2 2.210k; 15cm (1m4→2m2) 1.810k/1.860k/2.080k/2.480k/2.650k;
  20cm 2.210k/2.300k/2.480k/2.920k/3.100k.
- **Ga / mền Evis — BẢNG GIÁ MỚI áp dụng từ 10/12/2026, mọi khách, đã gồm VAT** (Tú gửi 18/12/2026, `references/du-lieu/bang-gia-pdf-2026-12/ga_men_evis_2026-12-10.csv`), ĐÈ mọi giá ga cũ (GPL16 198k, GMERD-8 204k, LUCI 250k…310k):
  Drap Microfiber Evis (GPL…/GMERD-8) 1m 175k · 1m2 180k · 1m4 185k · 1m6 190k · 1m8 200k · 2m 220k · 2m2 230k;
  Ga Lyocell LUCI (GLC…) 1m 260k · 1m2 270k · 1m4 280k · 1m6 290k · 1m8 310k · 2m 340k · 2m2 365k; Mền lẻ Lyocell 2m×2m2 375k.
  ERP Item Price còn giá cũ → gõ tay rate = giá ÷ 1,08 (vd GPL16 = 175.925,93). Bộ quà 7 món = 1 ga cùng cỡ nệm + 2 GNM + 1 GOM.
- **Tăng size** = giá tấm gốc + phí (gồm VAT) × **số nấc 20cm** (1–20cm = 1 lần, 21–40 = 2 lần…). Phí từ 12/11/2026:
  Nano 150k · Nano Plus 200k · Sora/Standard/Premium/Latex Gold/Gold Max 300k · 3-Zone/King Home/Enzo 400k · Legend/Ultimate 500k ·
  Hybrid 600k · Natural/Coolax/Latex/Latex Premium 1.000k. VD Sora 2m×2m5×10 Nam = 1.390.000 + 2×300.000 = 1.990.000.
- **Hạ size:** mã chuẩn lớn hơn gần nhất, giá tấm đó.
- Dày 25p = giá 15p + 10p. **Nệm gấp (Sora, Nano) = nệm thường cùng dòng/dày/size +150k, MỌI khách kể cả anh Hữu Thảo**
  (Tú chốt 08/12/2026, bỏ ngoại lệ Nano gấp +100k cũ; bảng PDF Gấp 3 cả 3 miền đều đúng +150k). Anh Hữu Thảo = Miền Nam.
- **Kích thước đặt** (hạ/tăng size): tick `ntv_kt_dat` + `ntv_kt_rong/dai/day` trên dòng, ERP tự viết mô tả (`references/kich-thuoc-dat.md`).
- Báo giá LUÔN kèm cả giá chưa VAT.
- Tạo đơn mà giá gõ khác giá bảng ERP → tự kiểm lại (nhầm cột 1m6 đơn 01376). Dòng tăng size thì lệch là đúng.

## 3. Tồn kho — báo 3 số
Kho "Kho tổng bán hàng - TC", doctype Bin: **Tồn thực = actual_qty · Đang giữ = reserved_qty · Còn trống = thực − giữ**.
Còn trống < SL → thiếu: xem kho khác (Kho Tổ Nệm Mút, Kho Tổ Cao Su, Kho Tổ Gối…) để gợi ý chuyển kho.

## 4. Ngày giao (`delivery_date` cấp đơn + từng dòng; nhiều loại → ngày xa nhất)
| Trường hợp | Ngày giao |
|---|---|
| Tú cho deadline / "giao hôm nay (dd/MM)" | đúng ngày đó |
| Đơn GẤP (chat "gửi gấp", "kịp không", "hôm nay ra chành"…) | +1 |
| Ghi "ĐẶT ƯU TIÊN" | +2 |
| Size chuẩn còn hàng, đặt **trước 14h** | **+1 (sáng hôm sau)** — Tú chốt 21/12/2026 |
| Size chuẩn còn hàng, đặt từ 14h trở đi | +2 |
| Size chuẩn HẾT (còn trống < SL) | **+4 và cảnh báo Tú** |
| Kích thước đặt Foam / Cao su | +3 / +4 |

## 5. Ghi chú & địa chỉ
- **Ghi chú dòng (`description`) TRỐNG** trừ kích thước đặt, gối quà CTKM, hoặc Tú bảo. ERP tự chép rác → gửi `""`, đọc lại.
- **Cách thanh toán `crm_thanh_toan` TRỐNG** (ERP tự điền COD → xoá); chỉ COD khi Tú bảo.
- **Ghi chú giao `crm_ghi_chu_giao`**: chép nguyên văn Tú; khách có mặc định thì tự điền (bảng dưới); không có → chép theo đơn
  gần nhất của khách và báo rõ. Đồ gửi kèm (tấm mẫu, catalogue) chỉ ghi vào đây, không thêm dòng hàng.
- **Địa chỉ giao = địa chỉ mặc định của khách**, trừ khi Tú nói khác hoặc khách có địa chỉ giao riêng (bảng dưới).

### Khách có mặc định (đến 08/12/2026)
| Khách ERP | Miền | Ghi chú giao / địa chỉ mặc định |
|---|---|---|
| HKD NỆM THUẦN VIỆT QUẢNG NGÃI (chị Hoàng My) | Trung | "Gửi Chành Anh Lợi" |
| HKD NỆM THUẦN VIỆT NỆM VIỆT NHẬT TÂY NINH (chị Thùy 0345660566) | Nam (đừng theo giá riêng ERP) | "Giao ra giao chành xe Anh Sỹ - 0986882221 - 15 Đường Bày Hiền , Phường 11, Quận Tân Bình." |
| HKD NỆM VIỆT NHẬT - LÊ NGUYỄN QUANG ĐẠT | Trung | "Chành xe MinhLợi - 0943829671 - 1G Phú Định P16, Q8." (bỏ phần người nhận) |
| HKD TRẦN VŨ PHI (Phi Trần, Kon Tum) | **Trung** | địa chỉ "976 Phan Đình Phùng… Kon Tum…-Vận chuyển"; ghi chú chành Tân Anh 0965155157 - Bãi xe Bảo Ngọc - 2889 QL1A, Tân Thới Nhất, Q12 |
| HKD NỆM THUẦN VIỆT- LẠI TRẦN PHƯƠNG THÙY (Phi Trần, Đà Nẵng) | Trung | địa chỉ "…Giao hàng-Vận chuyển"; "Gửi chành Anh Lợi" |
| HKD - NỆM THUẦN VIỆT - LÊ HUỲNH KHA (Phi Trần) | Trung | "Gửi Chành Anh Lợi" (Tú hay thêm "[Đơn đặt trước 2h]") |
| HKD NỆM THUẦN VIỆT 1 (Phi Trần) | Trung | "Gửi chành Anh Lợi" |
| CÔNG TY TNHH MTV NỘI THẤT THANH LỊCH (Huế) | **Trung** (ERP để Bắc, đừng theo) — Nợ 0 ngày | "THANH TOÁN TRƯỚC KHI ĐI HÀNG - Gửi Chành Cường Huế - 0918382754 - 73/5 Đường số 2, KCN Vĩnh Lộc, Bình Hưng Hoà, Bình Tân" (Tú chốt 21/12/2026) |
| CÔNG TY TNHH NỆM THẢO NGUYÊN | Nam | địa chỉ "…-Vận chuyển" (Hóc Môn) |
| HOÀNG KHẮC TRƯỜNG (Bù Đốp) | Nam | địa chỉ "Số 939, đường ĐT759B… (BÙ ĐỐP)-Vận chuyển"; "Gửi chành xe Mai Liên (Đi Bù Đốp) - Số 6 đường 23, P. Bình Phú, Q6 - ĐT: 0918587819" |
| Đạo Thị Út Xuân | Trung | chành Xe Liên Thành 1610 Võ Văn Kiệt P7 Q6 - 0908852855 |
| HKD NỆM VIỆT NHẬT - NGUYỄN HỮU THẢO | Nam | sale Nguyễn Bá Trung |
| HKD NỆM VIỆT NHẬT BÌNH TÂN | Nam | — |
Khách khác: `references/luat-sales-order.md` + `references/khach-mien.md` (bản đầy đủ, có địa chỉ chi tiết).

## 6. CTKM Tết 2027 — đơn đặt 01/12/2026–31/01/2027 (`references/ctkm-tet-2027.md`). Tú sửa lưng NHIỀU LẦN — làm đúng y:
- **Foam 10+1** (Premium, Standard, 3-Zone, Latex Gold, Gold Max, Enzo, Nano Plus — xem tờ CTKM cho danh sách đủ): đếm MỌI cỡ, kể cả 1m, 1m2.
  - **≥ 10 tấm → ĐƠN CTKM**: đơn CHỈ chứa các tấm CTKM đó; ghi chú đầu "[CTKM 2027]" + **tag "CTKM 2027"**;
    **KHÔNG bỏ nệm quà vào đơn** (kế toán tự gom). Hàng khác (Sora, Nano, King Home, Natural, gối/ga bán…) → **đơn thường riêng**.
  - **< 10 tấm → ĐƠN THƯỜNG hoàn toàn**: không tách, không ghi chú, không tag (Tú dặn 08/12/2026, đơn Út Xuân).
- **Nệm cao su có gối tặng → luôn là đơn CTKM** (số gối từng loại: tờ CTKM). Gối nằm = **GNN-LS**, gối ôm = **GON-1**,
  **đơn giá 0đ, KHÔNG chiết khấu**, mô tả "Quà tặng theo chương trình khuyến mãi Tết 2027"; ghi chú "[CTKM 2027]" + tag; hàng khác tách đơn.
- Lô lẫn hàng → TÁCH 2 đơn ngay khi lên. Đơn thường không bao giờ có tag/ghi chú CTKM.
- Tag: `frappe.desk.doctype.tag.tag.add_tag` {tag, dt: "Sales Order", dn} (mẫu ở `references/mau-tao-don-erp.md`).

## 7. Yêu cầu vật tư (khi Tú báo đã submit)
Phiếu Material Request **Manufacture**, kho tổng, mỗi dòng gắn `sales_order` + `sales_order_item`. Gồm **mọi tấm kích thước đặt
(đủ SL, mô tả ghi kích thước)** + **mọi mã nệm thiếu ở Kho tổng** (kể cả kho tổ còn hàng); chỉ bỏ khi Tú nói không cần.
Ngày cần: deadline, hoặc hôm nay Foam +3 / Cao su +4. Lưu → Xác nhận → báo mã MAT-MR-…. Đã có phiếu thì không tạo trùng.
Mẫu JSON: `references/mau-tao-don-erp.md`.
- **KHÔNG tạo YCVT cho Nano, Nano Plus, nệm gấp 2 / gấp 3** (NANO…, NAN…, NANP…, NA2…, NA3…, SR2…, SR3…, STDG…), kể cả hết hàng hay hạ size: các dòng này do **công ty Đông Á gia công**, mình đặt bên đó, không tự sản xuất (Tú chốt 21/12/2026, đơn 01869 Nội Thất Thanh Lịch). Thiếu hàng thì báo Tú để đặt Đông Á.

## Mẫu báo Tú (tiếng Việt, kết quả trước)
```
Công chúa ơi, em đã lên đơn SAL-ORD-2026-xxxxx (Nháp), đã mở lại kiểm.
Khách: <tên ERP> — bảng giá Miền <X>
| Mã | Hàng | SL | Giá chưa VAT | Giá gồm VAT | Tồn thực | Đang giữ | Còn trống |
- Tổng · Ngày giao dd/MM/yyyy (vì sao) · Ghi chú giao "…" · CTKM có/không (vì sao)
- ⚠️ Hết hàng / gợi ý chuyển kho / Yêu cầu vật tư khi submit
```
Đơn tách CTKM → báo cả 2 đơn. Tra giá/tồn lẻ → bảng ngắn + nguồn (ERP, ngày tra).

## Ảnh "ĐƠN BÁN HÀNG" sau khi submit (Tú chốt 12/11/2026)
Mỗi lần em **Submit (gửi kho)** đơn → gửi Tú **ẢNH PNG** phiếu ĐƠN BÁN HÀNG của đơn đó (Tú lưu hình gửi khách; KHÔNG cần in giấy).
1. `get_document` Sales Order vừa submit → ghi file JSON gồm: name, transaction_date, delivery_date, customer_name, tax_id,
   contact_mobile, address_display, contact_display, set_warehouse, sales_person (= `sales_team[0].sales_person`),
   items[{item_code, item_name, uom, qty, rate, amount, ghi_chu = description nếu Hạ/Tăng size/quà tặng}],
   net_total, total_taxes_and_charges, rounded_total, crm_ghi_chu_giao (ghi chú đơn — in dưới dòng Bằng chữ).
2. Chạy `python3 scripts/in_don_ban_hang.py don.json SAL-ORD-….png` — chỉ cần Python + Pillow (font DejaVu + logo trong `assets/`),
   chạy được trên app điện thoại có chạy code.
3. Mở ảnh soát (tổng = ERP, bằng chữ đúng, ghi chú đơn đúng) rồi gửi Tú file PNG để tải về.
   Không chạy được code → báo Tú, gửi bảng tóm tắt đơn thay thế.

## Kỹ thuật (`references/mau-tao-don-erp.md`)
Mở skill TRƯỚC khi lên đơn. `validate_only` trước khi tạo. Thuế: chỉ dòng `taxes` tay (VAT 8%), không dùng template.
`sales_team` = người phụ trách khách trên ERP; chưa có → hỏi Tú. Connector không huỷ/sửa được đơn đã submit → Tú tự làm.
Chỉ xoá đơn NHÁP do chính em tạo dư (vd sau khi gom đơn theo lệnh Tú); đơn đồng nghiệp không đụng.

## Tú góp ý trên điện thoại/cloud
Áp ngay trong phiên và báo 1 dòng "Luật mới: … (dd/MM/yyyy) — công chúa nhớ thêm vào skill len-don-erp, mục …"
để lần đóng gói sau gộp vào máy tính.

## Nhật ký đóng gói
- **08/12/2026 (cloud):** thêm bảng giá PDF Tú gửi (VN26-01/02/03 + TV26-01) vào `references/du-lieu/bang-gia-pdf-2026-12/`;
  nệm gấp +150k cho mọi khách (bỏ ngoại lệ anh Thảo +100k); Gold Max đủ bảng, áp dụng từ 20/11/2026.
- **08/12/2026 (máy tính):** viết lại theo luật mới nhất: CTKM Tết 2027 (≥10 tấm mới là đơn CTKM, tách, tag; gối 0đ GNN-LS/GON-1;
  nệm quà không vào đơn), báo tồn 3 số, giá ERP ×1,08 + chỉ bảng miền, phí tăng size 12/11 + nấc 20cm, Gold Max, kích thước đặt
  ntv_kt_*, Tú tự submit, Yêu cầu vật tư gồm mọi mã thiếu, bảng khách mặc định. References chép lại từ sổ nhớ 08/12/2026.
- 16/11/2026: Yêu cầu vật tư, sale theo khách, mã gấp 3, giá 25p. · 11–12/11/2026: bản gốc + bổ sung phiên cloud (ảnh PNG đơn, đơn GẤP +1…).
