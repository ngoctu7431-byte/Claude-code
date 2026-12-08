<!-- Chép từ sổ nhớ máy tính ngày 08/12/2026 — bản đầy đủ, có lịch sử luật cũ. Luật mới (ghi ngày sau) đè luật cũ. -->

**Việc (chốt 30/09/2026):** anh Tú chụp/gửi file đơn → em xuất **giá đại lý chính xác từng sản phẩm**.
Số liệu: [[bang-gia-dai-ly-2026-du-lieu]] (chép từ PDF ở `D:\Ngọc Tú\WORKING\Sản phẩm\Bảng giá\Bảng giá cho Claude\`
— thư mục anh giao riêng cho Claude; PDF là bản gốc, lệch thì PDF thắng).

Chọn bảng:
1. Hàng **Thuần Việt** (Loxo Cloudy, Hybrid/Hybrid Plus, Green Tea, President, Titan Gray, Latex Premium,
   Legend, 3'Zone, Foam Premium, Standard, Topper Trà xanh) → **một bảng chung cho mọi miền**.
2. Hàng **Việt Nhật** (Sora, Nano, Nano Plus, Latex Gold, Enzo, Natural, Ultimate, Coolax) → bảng **theo miền
   của khách**: Nam / Bắc / Trung. Giai đoạn đầu: **dùng miền anh báo**, đối chiếu ERP và báo khớp/lệch —
   quy trình ở [[khach-hang-mien-bang-gia]]. Không đoán miền theo địa chỉ.
3. **King Home** → bảng King Home riêng.
4. Sản phẩm/size không có trong bảng ("—"), hoặc tên mơ hồ → hỏi, không nội suy.

**Ảnh lưới MISA có dòng tổng số lượng (vd "11,00") → cộng SL các dòng mình đọc, phải KHỚP con số đó rồi mới báo giá**
(sai 08/10/2026: em đọc ra 9 tấm, ảnh ghi 11 — KH12-6 và KH17-6 mỗi dòng là 2 chứ không phải 1; Tú bắt lỗi). Lệch →
đọc lại từng ô số lượng; vẫn không ra → nói rõ lệch với Tú, đừng báo tổng.

**MỌI lần báo giá đơn (kể cả Tú chỉ ghi "giá miền X" / "giá anh Thảo") → báo CẢ GIÁ LẪN TỒN trong một bảng**
(chốt 12/10/2026 cho "check"; Tú nhắc 14/10/2026 "sao ko check tồn cho t" khi chỉ xin giá → áp cho mọi lần).
Ngoại lệ duy nhất: câu hỏi chỉ quy đổi số (vd "160k chưa thuế là bao nhiêu").
Tồn: ERP doctype `Bin` (list_documents lọc `item_code`), cột chính = **Kho tổng bán hàng - TC**: "còn bán được" =
`projected_qty` (tồn thực − đã giữ cho đơn khác); kho khác (Tổ Nệm Mút, Tổ Cao Su) ghi phụ; bỏ qua Kho bảo hành.
Hết hàng → kèm các size/độ dày cùng dòng còn tồn để Tú gợi ý khách. Ghi ngày lấy số tồn.

Cách báo giá:
- Giá trong bảng **ĐÃ GỒM VAT 8%**. Kiểm trên ERP 30/09/2026: Item Price "Giá đại lý - Miền Nam/Bắc/Trung"
  = giá PDF ÷ 1,08 (vd Sora 15cm 1m6: 1.106.000 / 1.264.000 / 1.185.000 → 1.024.074 / 1.170.370 / 1.097.222).
  Báo theo bảng: Sản phẩm | Size | SL | Đơn giá (gồm VAT) | Thành tiền; kèm cột chưa VAT (÷1,08) khi lên ERP
  hoặc so với đơn MISA (đơn giá MISA là giá chưa VAT).
- **Size đặt nằm GIỮA 2 size chuẩn (vd rộng 1m65 = giữa 1m6 và 1m8) → lấy tấm chuẩn LỚN HƠN kế tiếp rồi HẠ SIZE**,
  tính giá tấm lớn, không phí (Tú sửa 02/11/2026: Latex Gold 165×195×10 = LAGO10-8 hạ size, KHÔNG phải LAGO10-6 +
  phí tăng size). Hạ size thì ghi chú "Hạ size R×D×dày".
- **PHÍ TĂNG SIZE ĐỔI TỪ 12/11/2026** (Nano 150k, Sora/Premium/Latex Gold 300k, Natural 1.000k… — xem mục D sổ số liệu).
  Các ví dụ 285.000 bên dưới là mức CŨ, chỉ để hiểu cách tính; tính đơn mới thì lấy mức mới.
- **Phí tăng size** (mục D của sổ số liệu, **đã gồm VAT** — anh xác nhận 30/09/2026) chỉ dùng khi size khách đặt
  VƯỢT size lớn nhất trong bảng (không còn tấm chuẩn lớn hơn để hạ), ghi riêng một dòng.
- Nệm có quà gối (President, Titan Gray, Latex Premium, Legend) → ghi kèm số gối tặng.
- Quy cách viết tắt trong chat: "1m6 x 15p" = rộng 160 × dày 15cm; "sl 10t" = 10 tấm; "Prm1815" = Foam
  Premium Thuần Việt 1m8 dày 15cm; "Standrad" = Standard; "Lò xo cloudy" = Loxo Cloudy 28cm.
- **Nệm gấp 2 / gấp 3 (vd Sora gấp: mã SR2…, SR3…; Nano gấp 3 Na3…) = giá nệm thường cùng dòng, cùng size, cùng
  dày (theo miền) + 150.000** (đã gồm VAT; Tú chốt 05/10/2026).
  ~~**Ngoại lệ khách Nguyễn Hữu Thảo** (Tú chốt 08/10/2026): Sora gấp **+150.000**, **Nano gấp +100.000**.~~
  **BỎ ngoại lệ — Tú chốt 08/12/2026: "Anh Hữu Thảo là miền Nam thì cứ đúng bảng giá này thôi, đồng giá +150k hết"** → Sora gấp và Nano gấp đều +150.000 như mọi đại lý, theo bảng Miền Nam VN26-01. Mọi đại lý
  khác: Sora gấp và Nano gấp đều +150.000. Vd Sora 10cm 1m miền Nam 572.000 → SR3 10cm 1m =
  722.000. Mã MISA gấp dùng đuôi kiểu Nano: không đuôi = 1m (SR310 = Sora gấp 3 100×200×10), -1 = 1m2, -2 = 1m4,
  -3 = 1m6 (SR210-3 = Sora gấp 2 160×200×10), -4 = 1m8, -6 = 2m2 (đối chiếu ERP 19/10/2026).
- Viết tắt Tú xác nhận 05/10/2026 (đơn Hoàng My): "Hb8" = **Hybrid 20cm** 1m8 (không phải Hybrid Plus), "Tt1810" =
  **Titan** 1m8 10cm, "Prm" = Foam Premium, "St" = Standard, "Sr" = Sora, "20 nằm cao su" = 20 gối nằm cao su 45×65.
- **Chiều dài vượt 2m (vd 180×260) → lấy tấm 2m2 (200×220) làm gốc, cộng phí tăng size theo phần dài vượt 220cm
  (mỗi 1–20cm = 1 lần)**, dù chiều rộng khách đặt nhỏ hơn 200 (Tú chốt 20/10/2026, BỎ luật "chọn cách rẻ hơn" ngày
  17/10/2026). Vd Sora 180×260×10 miền Nam = 1.390.000 + 2 × 285.000 = 1.960.000; mã MISA SORA10-2022 + ghi chú
  "Tăng size 180cm x 260cm x 10cm". Tú xác nhận lại 09/11/2026 với Sora 200×250×10 miền Nam = 1.390.000 + 2 × 285.000 = 1.960.000.
  **Ngoại lệ Tú chốt 02/11/2026: dài 210/220 (chỉ vượt 2m tối đa 20cm) → lấy tấm CÙNG RỘNG dài 2m + 1 lần phí tăng
  size**, KHÔNG lấy tấm 2m2 hạ xuống. Vd Sora 100×210×10 / 100×220×10 miền Nam = SORA10-1 572.000 + 285.000 =
  857.000. Dài vượt 220 (như 180×260) vẫn theo luật 2m2 ở trên — gặp ca lưng chừng khác thì hỏi Tú.
- **Độ dày vượt bảng (vd Sora 30cm — Sora chỉ có 10/15/20) = cộng giá 2 tấm cùng dòng, cùng size, có độ dày cộng lại
  bằng độ dày khách đặt** (Tú chốt 14/10/2026: Sora 1m×2m×30p = giá Sora 100×200×10 + Sora 100×200×20, theo miền
  khách). **Tú chốt thêm 09/11/2026: Latex Gold 1m8 × 25p = giá LAGO10-8 + LAGO15-8 (miền Nam 1.454.000 + 1.819.000 = 3.273.000)**; ERP có mã LAGO25-8 nhưng chưa gắn giá và thường không có tồn. Cách ghép khác (vd 15+15) hay dòng hàng khác → hỏi Tú trước khi áp.
- **"p" / "f" sau số = "phân" = cm độ dày** (anh chốt 02/10/2026): "10f", "10p", "10 phân" đều = dày 10cm.
- **Khách không ghi độ dày → mặc định 10cm** (anh chốt 01/10/2026; vd "Cstn Titan M8" = Titan 10cm 1m8).
  "Cstn" = cao su thiên nhiên; "M8" = 1m8.
- **1 thùng gối latex = 10 gối nằm cao su 45×65** (anh chốt 30/09/2026).
- Chat ghi độ dày không có trong bảng (vd "3 zone 20p" — 3'Zone chỉ có 12/17/22) hoặc chỉ ghi "Latex" (có thể là
  Latex Premium TV / Latex Gold VN / Natural VN) → **hỏi anh**, kèm giá các phương án. Lần 30/09/2026 đơn Quang Đạt:
  anh chốt 3 zone 20p = **22cm**, "Latex" = **Latex Premium Thuần Việt** — lần sau khách đó ghi y vậy thì gợi ý
  theo lần trước nhưng vẫn nói rõ để anh gật.
- Bảng giá mới ban hành → anh bỏ file vào thư mục trên, em chép lại sổ số liệu và ghi ngày áp dụng.

**Why:** anh Tú giao thư mục bảng giá cho Claude làm tài liệu riêng, muốn gửi đơn là ra giá ngay, không phải
nhắc lại khách nào dùng bảng miền nào.
**How to apply:** mọi lần anh gửi đơn/ảnh đơn để xin giá, check giá, hoặc lên Sales Order cho đại lý.

Nguồn cũ (dự phòng): Google Sheet "BẢNG GIÁ ĐL NỆM THÀNH CÔNG của tú 2026" id
`1gUa0YXPlhqZIN2Z1nbXwow0Wm6t7RRJh9HfkB_DI2Ik` — không có King Home. Liên quan: [[erp-sales-order-entry-rules]]


## Bổ sung 11/11/2026 (phiên Claude Code)
- **Bảng ERP "Giá bán sỉ - Thuần Việt" KHÔNG phải giá đại lý** (vd STD10-6: 925.926 chưa VAT, còn bảng GLOBAL 1.597.200 gồm VAT
  = "Giá đại lý - Miền Nam/Trung/Bắc" 1.478.889). Đối chiếu Thuần Việt bằng bảng "Giá đại lý - Miền …".
- Ca chưa chốt: đơn anh Thảo 08/11/2026 Sora 20cm **156×208** — theo luật 02/11 (dài ≤220 → cùng rộng dài 2m + 1 phí) sẽ là
  SORA20-6 1.406.000 + 285.000 = 1.691.000, nhưng Tú bảo "đơn này cứ cho giá tấm 220" (SORA20-2022 1.990.000, không phí) và nói
  "phần này t chưa chốt". Gặp lại ca hẹp hơn chuẩn + dài 201–220 → HỎI Tú.

- **Báo giá cho Tú LUÔN đưa 2 con số: giá GỒM VAT và giá CHƯA VAT** (= gồm VAT ÷ 1,08, ghi 2 số lẻ như ERP, vd 4.006.000 → 3.709.259,26). Áp dụng cả câu hỏi giá lẻ một mã lẫn bảng báo đơn lên ERP (thêm cột "Giá chưa VAT"). Tú dặn 25/11/2026.


## Bổ sung 08/12/2026 (phiên cloud)
- Tú gửi 4 PDF bảng giá đại lý: VN-01 = Miền Nam, VN-02 = Miền Trung, VN-03 = Miền Bắc, Thuần Việt 01.12.26 (mọi miền). Đã tách ra CSV ở `du-lieu/bang-gia-pdf-2026-12/` — đây là bảng giá chuẩn để lên đơn.
- Nệm gấp +150.000 cho MỌI khách, kể cả anh Hữu Thảo (Miền Nam). Bảng PDF đã có sẵn trang Sora Gấp 3 / Nano Gấp 3, khớp đúng +150.000.
