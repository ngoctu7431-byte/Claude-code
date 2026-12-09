# Mẫu tạo Sales Order Nháp trên ERP (chạy được 10/11/2026)

Connector ERP Frappe: dùng các tool `list_documents`, `get_document`, `create_document`, `update_document`
(bản connector đặt tên kiểu `mcp__…__create_document`). Tool `mcp__frappe__list_documents` (bản khác) **bỏ qua
filters** → không dùng để lọc.

## Dữ liệu mẫu (đơn thật SAL-ORD-2026-01141, Enzo hạ size, miền Trung, gửi chành)
```json
{
  "company": "Nệm Thành Công",
  "naming_series": "SAL-ORD-.YYYY.-",
  "order_type": "Sales",
  "customer": "HỘ KINH DOANH NỆM THUẦN VIỆT QUẢNG NGÃI",
  "transaction_date": "2026-11-10",
  "delivery_date": "2026-11-13",
  "set_warehouse": "Kho tổng bán hàng - TC",
  "currency": "VND", "conversion_rate": 1,
  "selling_price_list": "Giá đại lý - Miền Trung", "plc_conversion_rate": 1,
  "crm_ghi_chu_giao": "Gửi chành anh Tiến Lợi",
  "crm_thanh_toan": "",
  "taxes": [{"charge_type": "On Net Total", "account_head": "VAT - TC", "description": "VAT @ 8.0", "rate": 8, "cost_center": "Main - TC"}],
  "sales_team": [{"sales_person": "Trần Ngọc Tú", "allocated_percentage": 100}],
  "items": [{
    "item_code": "LAEZ10-4", "qty": 1, "uom": "Tấm", "stock_uom": "Tấm", "conversion_factor": 1,
    "rate": 2574074.07, "description": "Hạ size 140cm x 190cm x 10cm",
    "warehouse": "Kho tổng bán hàng - TC", "delivery_date": "2026-11-13"
  }]
}
```
- `sales_team` trong mẫu chỉ là ví dụ của đơn 01141 — mỗi đơn lấy người bán theo hồ sơ khách / đơn cũ; chưa rõ → HỎI Tú.
- Gọi `create_document` với `validate_only: true` trước; qua rồi mới tạo thật với `submit: false`.
- Gối/ga: `uom`/`stock_uom` = "Cái"/"Bộ" theo Item (xem Item nếu không chắc).

## Bẫy đã dính
- Thiếu `conversion_factor` trên dòng → lỗi "Hàng 1: Hệ số chuyển đổi là bắt buộc".
- `crm_thanh_toan` bị ERP tự điền "COD kiểm hàng" → phải gửi `""`; tạo xong đọc lại, còn chữ COD thì
  `update_document {"crm_thanh_toan": ""}`.
- Thuế: chỉ thêm dòng `taxes` thủ công như trên (không dùng template `taxes_and_charges`).
- Không đọc được doctype `Sales Order Item` (thiếu quyền) → soát dòng hàng bằng `get_document` Sales Order.
- Sửa ngày giao: `update_document` với `delivery_date` cấp đơn + `items: [{"name": "<tên dòng>", "delivery_date": …}]`
  (lấy tên dòng từ `get_document`).
- Tổng tiền ERP (grand_total) phải bằng giá bảng gồm VAT; lệch vài đồng do làm tròn thì để nguyên.
- Khách có địa chỉ/liên hệ mặc định thì ERP tự điền; không cần gửi `customer_address`, `contact_person`.
- **Dòng gối tặng CTKM — LUẬT MỚI từ 04/12/2026 (đè luật 198.000 + CK 100% cũ):** mã gối Evis **GNN-LS** (gối nằm CS) / **GON-1** (gối ôm CS),
  **đơn giá 0đ, KHÔNG chiết khấu** (`price_list_rate: 0, rate: 0, discount_percentage: 0`), description =
  **"Quà tặng theo chương trình khuyến mãi Tết 2027"**. ERP đè giá bảng khi tạo → tạo xong `update_document` dòng đó rồi đọc lại tổng.
  Số gối/tấm: xem `references/ctkm-tet-2027.md`.
- **Tag đơn CTKM:** `call_method` `frappe.desk.doctype.tag.tag.add_tag` với `{"tag": "CTKM 2027", "dt": "Sales Order", "dn": "<mã đơn>"}`
  (gỡ: `remove_tag` cùng tham số). Tag có sẵn, kế toán dùng để gom quà.
- **Kích thước đặt (hạ/tăng size) từ 19/11/2026:** tick `ntv_kt_dat: 1` + `ntv_kt_rong`, `ntv_kt_dai`, `ntv_kt_day` (cm) trên dòng —
  ERP tự ghi mô tả "Kích thước đặt…"/"Hạ size…", để nguyên. Chi tiết `references/kich-thuoc-dat.md`.

## Bổ sung 11/11/2026 (phiên Claude Code)
- Connector ERP KHÔNG huỷ / sửa được đơn đã gửi kho (submit): `update_document` báo "Cannot modify submitted document",
  `run_workflow` báo "No workflow configured for Sales Order". Đơn đã submit cần đổi mã → Tú tự huỷ trên app; em chỉ lên
  đơn Nháp thay thế (vd 01170 → Nháp 01180, đổi gối GCS-VN → GNN-LS, 11/11/2026).

## Yêu cầu vật tư hàng hóa (Material Request) — sau khi Tú duyệt submit (16/11/2026)
Submit đơn: `update_document` Sales Order `{"docstatus": 1}` (hoặc `submit_document`) → `get_document` lấy `name` từng dòng.
Kiểm trùng: `list_documents` Material Request lọc `[["Material Request Item","sales_order","=","SAL-ORD-…"],["docstatus","<",2]]` — có rồi thì thôi.
```json
{
  "material_request_type": "Manufacture",
  "company": "Nệm Thành Công",
  "transaction_date": "2026-11-16",
  "schedule_date": "2026-11-19",
  "set_warehouse": "Kho tổng bán hàng - TC",
  "items": [{
    "item_code": "SR310-6", "qty": 1, "uom": "Tấm", "stock_uom": "Tấm", "conversion_factor": 1,
    "warehouse": "Kho tổng bán hàng - TC", "schedule_date": "2026-11-19",
    "sales_order": "SAL-ORD-2026-01256", "sales_order_item": "<name dòng đơn>", "description": ""
  }]
}
```
`create_document` (doctype "Material Request") → `update_document {"docstatus": 1}` (Xác nhận) → `get_document` đọc lại: docstatus 1, mục đích Manufacture, ngày cần, sales_order từng dòng → báo Tú mã MAT-MR-….
