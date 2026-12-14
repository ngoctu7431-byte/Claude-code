# Ghi chú cho Claude

## Quy tắc giá nghiệp vụ (ERP Người Thuần Việt)

### Báo giá cho người dùng luôn là giá ĐÃ GỒM VAT

- Người dùng (xưng "công chúa", gọi Claude là "nô tì") hỏi giá thì **luôn báo giá đã gồm VAT 8%**.
- Quy đổi: `giá có VAT = price_list_rate × 1,08`, làm tròn đến đồng (ví dụ 529.629,63 → 572.000đ).
- Chỉ báo thêm giá chưa VAT khi được hỏi hoặc khi sắp ghi giá vào ERP.

### Cách khách gọi tên hàng

- **"Cstn"** (cao su thiên nhiên) = dòng **Natural**, tên đầy đủ "Nệm Cao Su Thiên Nhiên Việt Nhật Natural", mã `NAxx-y` (ví dụ `NA10-6`).
  Không nhầm với Nano gấp (`NA2xx`, `NA3xx`).
- Cách ghi kích thước: "1m6 x 15p sl 2t" = rộng 160cm × dày 15cm, số lượng 2 tấm (dài mặc định 200cm).

### Nệm gấp 2 / gấp 3 = giá nệm thường cùng loại + 150.000đ

- Giá nệm gấp 2, gấp 3 **luôn bằng giá nệm thường cùng dòng, cùng độ dày, cùng kích thước + 150.000đ (đã gồm VAT)**.
- Áp dụng cho **mọi bảng giá** (đại lý Miền Nam/Trung/Bắc, bán sỉ, Standard Selling…), trừ khi người dùng nói khác.
- Ví dụ: Nệm Sora 10cm 100x200 (`SORA10-1`) = 572.000đ → Nệm Sora 100x200x10 Gấp 3 (`SR310`) = 722.000đ.
- Các dòng đã xác nhận áp dụng:
  - **Sora**: mã gấp 3 là `SR3xx`.
  - **Nano**: mã gấp 2 là `NA2xx`, mã gấp 3 là `NA3xx` (ví dụ `NA310-3` = Nano 160x200x10 Gấp 3).
    Nano gấp ghép với nệm **Nano thường**, không ghép với **Nano Plus** (`NANP…`) vì đó là dòng khác.
    Nano thường có nhiều mã trùng cùng kích thước (`NAN10`, `NANO10`, `NAN10-1` đều là 100x200x10).
    Nếu giá các mã trùng này khác nhau, hỏi lại người dùng nên lấy giá của mã nào.

**Lưu ý VAT:** `price_list_rate` trong ERP lưu giá **chưa VAT 8%** (572.000đ được lưu là 529.629,63).
Khi nhập vào ERP, phần cộng thêm phải quy về chưa VAT: 150.000 / 1,08 = **138.888,89đ**.
Công thức: `giá_gấp (ERP) = (giá_thường_có_VAT + 150.000) / 1,08`.
Đã đối chiếu: Standard Selling của `SR310` = 668.518,52 = 722.000 / 1,08.

**Ghép mã nệm gấp với nệm thường theo tên sản phẩm** (dòng, độ dày, kích thước), không suy theo hậu tố mã:
hậu tố của mã gấp không trùng với mã thường (`SORA10-1` là 100x200 nhưng `SR310-1` là 120x200).

## Lên đơn hàng mới trên ERP

Luật đầy đủ, mới nhất (đóng gói 08/12/2026) nằm ở skill `.claude/skills/len-don-erp/` — đọc `SKILL.md` trước khi lên đơn.
Luật trong skill ghi ngày sau thì đè luật cũ ở file này.
Bảng giá đại lý chuẩn (PDF 08/12/2026): `.claude/skills/len-don-erp/references/du-lieu/bang-gia-pdf-2026-12/`.
Nệm gấp +150.000 áp cho MỌI khách, kể cả anh Hữu Thảo (Miền Nam) — Tú chốt 08/12/2026.

## Tiết kiệm token (Tú chốt 09/12/2026)

- Lưu skill / luật / bảng giá vào kho xong: mở PR rồi **gộp (merge) luôn**. Không theo dõi PR, không hẹn giờ tự kiểm tra lại.
- Mỗi ngày Tú tự mở **một phiên mới** (chọn kho Claude-code) để lên đơn. Khi tin đầu của phiên là việc lên đơn / giá / tồn:
  việc đầu tiên là đặt tên phiên `LÊN ĐƠN dd/MM/yyyy` (giờ Việt Nam, `set_session_title`), rồi `list_sessions` (mine) và
  **archive mọi phiên KHÁC có tên bắt đầu bằng "LÊN ĐƠN"**, bỏ qua phiên đang chạy dở. Báo 1 dòng đã đóng phiên nào. Tú đã đồng ý (09/12/2026).
  Cùng lúc đó gắn tag phiên **"ĐƠN ĐẶT HÀNG"** (`set_session_tags`) để phiên nằm chung nhóm "Phiên tổng ĐƠN ĐẶT HÀNG" (Tú dặn 14/12/2026).
  (Lịch tự mở phiên không dùng được: phiên do lịch mở không có kho, ERP và công cụ đóng phiên.)
- Khởi động phiên: không đọc trước skill hay bảng giá. Chỉ đọc khi có việc, và chỉ mở tờ `references/` cần tra.
- Bảng giá, luật đã lưu trong kho thì không cần Tú gửi lại. Tú chỉ cần gửi ảnh đơn và tên khách.
