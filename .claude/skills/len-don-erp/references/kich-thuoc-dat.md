<!-- Chép từ sổ nhớ máy tính ngày 08/12/2026 — bản đầy đủ, có lịch sử luật cũ. Luật mới (ghi ngày sau) đè luật cũ. -->

# Lên đơn có kích thước đặt

## Luật (từ 19/11/2026)

Khách đặt nệm **khác cỡ chuẩn của mã**, kể cả hạ size, tăng size hay cắt riêng, thì làm như sau:

1. Vẫn chọn **mã chuẩn gần nhất**. Ví dụ khách lấy 155 x 190 x 10 thì chọn mã 160x200 dày 10 cm.
2. Trên **chính dòng hàng đó**, tick ô **Kích thước đặt** rồi nhập **Rộng · Dài · Dày (cm)**.
3. **Không** gõ kích thước vào Mô tả dòng. Không gõ "Hạ size …", "Tăng size …", "150x190", "1m55x1m9".
4. **Không** dồn kích thước của nhiều dòng vào ô ghi chú cấp đơn ("Ghi chú giao / kích thước cắt riêng"). Mỗi dòng ghi kích thước của chính dòng đó.

Khi lưu, ERP tự viết dòng đầu mô tả theo mẫu `Kích thước đặt: 155 x 190 x 10 cm`. Kho, Yêu cầu vật tư và Lệnh sản xuất đọc theo mẫu này. Ghi chú khác (ví dụ "bọc túi nilon") được giữ nguyên.

## Cách nhập trên màn hình

1. Mở Đơn bán hàng. Lần đầu sau 19/11 thì bấm **Ctrl+Shift+R** để trình duyệt nạp ô mới.
2. Ở bảng **Mặt hàng**, bấm **bút chì** cuối dòng. Khung "Đang sửa dòng #n" mở ra.
3. Cột phải, dưới **Tên hàng**: tick **Kích thước đặt**.
4. Nhập **Rộng (cm)** và **Dài (cm)**. Ô **Dày (cm)** máy điền sẵn theo mã, đổi nếu khách đặt dày khác.
5. Lưu đơn.

## Cách ghi qua API / MCP (cho Claude / agent)

Bốn ô nằm trên **Sales Order Item** (dòng hàng):

| fieldname | Kiểu | Ý nghĩa |
|---|---|---|
| `ntv_kt_dat` | Check (0/1) | 1 = dòng là kích thước đặt |
| `ntv_kt_rong` | Float | Rộng, cm (cạnh ngắn) |
| `ntv_kt_dai` | Float | Dài, cm (cạnh dài) |
| `ntv_kt_day` | Float | Dày, cm |

Ví dụ một dòng trong `items` khi tạo / sửa đơn:

```json
{"item_code": "SORA10-6", "qty": 1, "ntv_kt_dat": 1, "ntv_kt_rong": 150, "ntv_kt_dai": 190, "ntv_kt_day": 10}
```

- Không gửi `description` chứa kích thước. Để ERP tự viết.
- Dòng cỡ chuẩn thì để `ntv_kt_dat` = 0 (hoặc bỏ qua), không gửi 3 số.
- **Đổi đơn vị trước khi ghi:**
  - mét → cm: 1m55 = 155, 1m9 = 190, 2m2 = 220;
  - mm → cm: 1550 mm = 155.
- **Cỡ chuẩn của mã** nằm trong tên hàng theo thứ tự dày / rộng / dài. Ví dụ "Nệm Foam Việt Nhật Sora (10cm/160cmx200cm)" là dày 10, rộng 160, dài 200.

## ERP chặn lưu khi nào (và cách sửa)

| ERP báo | Nghĩa | Sửa |
|---|---|---|
| "Dòng n (MÃ) ghi kích thước trong mô tả: tick Kích thước đặt và nhập Rộng · Dài · Dày" | Mô tả dòng có kích thước mà chưa tick | Xoá kích thước khỏi mô tả, tick `ntv_kt_dat` = 1, nhập 3 số |
| "Dòng n (MÃ): nhập đủ Rộng · Dài · Dày (cm) của Kích thước đặt" | Đã tick nhưng thiếu số hoặc số ≤ 0 | Nhập đủ 3 số > 0 |
| "Dòng n (MÃ): R x D x Dày cm trùng cỡ chuẩn của mã, bỏ tick Kích thước đặt" | Số nhập bằng đúng cỡ chuẩn của mã (kể cả ghi đảo rộng / dài) | Đây là hàng chuẩn: bỏ tick, xoá 3 số |

Gặp lỗi chặn thì **sửa đúng như câu báo rồi lưu lại**. Không tìm đường vòng, ví dụ ghi kích thước vào ô khác hay viết tắt cho máy không nhận ra.

## Trước khi ghi đơn: hỏi lại khi chưa rõ

- Khách nói kích thước mà không rõ là **dài × rộng** hay **rộng × dài**: lấy cạnh ngắn làm Rộng.
- Thiếu độ dày: dùng độ dày của mã, rồi xác nhận lại với người giao việc.
- Không chắc là cỡ chuẩn hay cỡ đặt: so với cỡ trong tên mã. Khác thì là kích thước đặt.

## Giới hạn đã biết

Nút **"Sửa dòng hàng"** trên đơn **đã xác nhận** không qua bước kiểm. Thêm dòng kích thước đặt bằng nút này vẫn phải tự làm đúng luật trên, máy không nhắc.
