# Dữ liệu bảng giá dạng bảng (tách từ "BẢNG GIÁ ĐL NỆM VIỆT NHẬT 2026.xlsx", Tú gửi 08/11/2026)
> ✅ 08/12/2026 (cloud): bảng giá chuẩn MỚI ở `bang-gia-pdf-2026-12/` (tách từ PDF Tú gửi, có Gold Max + Gấp 3) — dùng thư mục đó trước.
> ⚠️ 08/12/2026: các file VN_/TV_ là bản 08/11/2026 — CHƯA có Gold Max và có thể cũ. Nguồn giá ưu tiên: ERP Item Price "Giá đại lý - Miền X" × 1,08 → `references/bang-gia-2026.md` → CSV.

Giá ĐÃ GỒM VAT 8%. Nguồn chính vẫn là `references/bang-gia-2026.md`; mấy file này để tra nhanh / đối chiếu.
Lệch nhau → tin bang-gia-2026.md + ERP "Giá đại lý - Miền …", rồi hỏi Tú.

| File | Nội dung |
|---|---|
| VN_mien_nam.csv / VN_mien_trung.csv / VN_mien_bac.csv | Việt Nhật – giá đại lý theo miền (Nam/Trung từ 10/06/2026, Bắc từ 10/08/2026) |
| TV_global.csv | Thuần Việt – tab "BẢNG GIÁ ĐẠI LÝ - Thuần Việt GLOBAL 2026" (BẢNG CHÍNH, mọi miền) |
| TV_moi_mien.csv | Thuần Việt bản cũ 01/04/2026 (chỉ tham khảo: Ga/Mền Micro Fiber, Tencel, Topper trà xanh) |
| VN_gia_ban_le.csv | Việt Nhật – giá bán lẻ |
| phi_tang_size.csv | Phí tăng size MỚI từ 12/11/2026 (gồm VAT), mỗi nấc 20cm tính 1 lần |

Cột: ten_san_pham, do_day, bien_the, gia_niem_yet, chiet_khau, gia, qua_tang.
Đối chiếu ERP: "Giá đại lý - Miền X" = giá file ÷ 1,08. KHÔNG dùng ERP "Giá bán sỉ - Thuần Việt" (giá sỉ, thấp hơn).
