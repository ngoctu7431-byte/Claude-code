<!-- Chép từ sổ nhớ máy tính ngày 08/12/2026 — bản đầy đủ, có lịch sử luật cũ. Luật mới (ghi ngày sau) đè luật cũ. -->

Chỉ ảnh hưởng hàng **Việt Nhật** (Thuần Việt dùng chung một bảng). Cách dùng: [[kiem-gia-don-hang-theo-bang-gia]].

**Giai đoạn đầu (chốt 30/09/2026): miền do anh Tú báo là chuẩn — ERP chỉ để đối chiếu.**
Anh chưa chắc miền gán trên ERP có đúng không. Nên mỗi lần anh gửi đơn kèm miền:
1. Dùng **miền anh báo** để lấy giá, kể cả khi ERP ghi khác.
2. Tra ERP ngay: Customer `default_price_list` ("Giá đại lý - Miền Nam/Bắc/Trung"), tìm bằng
   `mcp__0f3084c7-...__list_documents` (doctype Customer, lọc `customer_name` like). Ngày 30/09/2026 có 133 khách đã gán.
3. **Báo anh một dòng ngay trong câu trả lời**: ERP ghi miền gì → ✅ khớp / ❌ lệch (ERP ghi X, anh báo Y) /
   ⚠️ ERP chưa gán / ⚠️ không tìm thấy khách. Lệch thì **anh tự sửa ERP** — em không tự sửa Customer.
4. Ghi/cập nhật dòng khách vào sổ bên dưới (miền anh báo + kết quả đối chiếu ERP + ngày).
Anh quên báo miền → tra sổ này trước; khách có trong sổ thì dùng luôn nhưng nói rõ "theo sổ, ghi ngày …";
không có trong sổ → hỏi anh, **không** tự lấy miền trên ERP.
Khi nào anh bảo "ERP đã chuẩn" thì mới chuyển sang tra ERP trước.

**Why:** hai bên mới làm task này, anh cần thấy chỗ ERP gán sai miền để sửa dần.

Cẩn thận: ERP có khách **trùng tên nhưng khác miền** (30/09/2026): "HỘ KINH DOANH TRẦN NHÃ PHƯƠNG" = Bắc,
"… - 1" = Trung; "Nguyễn Quốc Linh" = Nam, "… - 1" = Trung. Gặp tên trùng → hỏi anh là khách nào.
Tên Zalo có thể khác tên ERP — ghi cả hai khi biết.

Sổ bổ sung:
| Khách (tên ERP / tên hay gọi) | Nơi | Miền anh báo | ERP ghi | Khớp? | Ghi ngày | Nguồn |
|---|---|---|---|---|---|---|
| HỘ KINH DOANH NỆM THUẦN VIỆT 1 (MST 054082011296, 201 Trần Hưng Đạo, P. Tuy Hòa, Đắk Lắk; đi chành xe Tiến Lợi) | Tuy Hòa, Đắk Lắk | Trung | Trung | ✅ | 02/11/2026 | kiểm ĐH03549 |
| HỘ KINH DOANH NỆM VIỆT NHẬT BÌNH TÂN / Zalo "Mỹ Trường Bán Nệm-Bình Tân" (tin ghi "655 KDV" = 655 Kinh Dương Vương, An Lạc; Tú gọi "đại lý BÌNH TÂN") | Bình Tân, HCM | Nam | Nam | ✅ | 10/11/2026 | lên đơn ERP 01140, 01149 |
| Zalo "Nội Thất - Quyên" — có thể là HỘ KINH DOANH NGUYỄN THỊ KIM QUYÊN (chưa xác nhận) | — | Nam | Nam (nếu đúng khách) | ✅? | 04/11/2026 | báo giá đơn Zalo |
| Bá Trung | Đà Nẵng | Trung | chưa tra | — | 28/09/2026 | kiểm đơn ĐH03108 |
| MAI THỊ KIM NGÂN (A. Tài Việt Nhật - 0708885677) / "Mai Thị Kim Ngân" | — | Nam | "Giá riêng theo khách - TC" (có 21 giá riêng từ 08/09/2026, vd NA10-8 4.937.500 chưa VAT, thấp hơn bảng Nam) | ⚠️ không phải bảng miền | 30/09/2026 | báo giá đơn ảnh |
| HỘ KINH DOANH 608 AN PHÁT (?) / chat "608 An Lộc Phát" | — | Bắc | chưa gán | ⚠️ ERP chưa gán; tên ERP thiếu chữ "Lộc" — chưa xác nhận cùng khách | 30/09/2026 | báo giá đơn chat |
| Zalo "Nệm Việt Nhật Buôn Ma Thuột Đắk Lắk" (tên ERP chưa rõ) | Buôn Ma Thuột, Đắk Lắk | Trung | chưa tra | — | 26/10/2026 | báo giá đơn Zalo 26/10 |
| Zalo "Tiên Nguyễn" (tên ERP chưa rõ) | — | Trung | chưa tra | — | 16/10/2026 | báo giá đơn Grey + TV latex |
| CÔNG TY TNHH NỆM THẢO NGUYÊN (MST 0318844615, Bà Điểm HCM; đơn ĐH03221 tính giá Nam) — ⚠️ khác "Hộ Kinh Doanh Nệm Thảo Nguyên" (066302012102, ERP "Giá riêng theo khách") | HCM | Nam (theo ERP + ĐH03221, Tú chưa nói miền) | Nam | ✅ | 12/10/2026 | báo giá |
| Nguyễn Thị Thu Hương (MISA mã 083185020028, Bình Đại, Vĩnh Long; gửi chành Tám Lệ) | Vĩnh Long | Trung | không tìm thấy trên ERP (tên/MST) | ⚠️ | 08/10/2026 | ĐH03269 |
| Nguyễn Quốc Linh (ERP "Nguyễn Quốc Linh", giao 2583 Quang Trung Hoài Nhơn – Bình Định, đặt qua Zalo "Phi Trần") | Bình Định | Trung (Tú nói 13/11/2026) | Nam ⚠️ lệch | — | 13/11/2026 | lên đơn 01200 |
| HỘ KINH DOANH HUỲNH THẾ HẬU / Zalo "Phi Trần" | — | Trung | Trung | ✅ | 02/10/2026 | báo giá đơn Zalo |
| Nguyễn Hồng Thắng (MISA mã 049098010826, tên MISA "HỘ KINH DOANH NỆM VIỆT NHẬT - NỆM THUẦN VIỆT"; Zalo "Nệm Thuần Việt - Việt Nhật (Ng Hồng Thắng)") — **mặc định "Gửi chành anh Tèo"** (Tú chốt 16/11/2026); "Green premier" = **PMIX20-…** (không dùng GR20-…, chưa có giá) | Pleiku, Gia Lai | Trung | Trung | ✅ | 01/10/2026 | lên ĐH MISA; đơn ERP 01259 (16/11/2026) |
| HỘ KINH DOANH NỆM THUẦN VIỆT QUẢNG NGÃI (Hoàng My) — **mặc định "Gửi chành Anh Lợi"** (đơn 01243, 01258 ngày 16/11/2026) | Quảng Ngãi | Trung | Trung | ✅ | 16/11/2026 | lên đơn ERP |
| Hoàng My – đại lý Quảng Ngãi (Zalo "Nệm Thuần Việt - Hoàng My (Quảng Ngãi)"; ERP có "HỘ KINH DOANH NỆM THUẦN VIỆT QUẢNG NGÃI"; MISA mã 051302000333, người nhận Nguyễn Hoàng Thảo My) | Quảng Ngãi | Trung | Trung | ✅ | 01/10/2026 | lên ĐH MISA |
| HUỲNH TẤN NHÂN (ERP có 2 bản: "HUỲNH TẤN NHÂN" và "HỘ KINH DOANH NỆM VIỆT NHẬT - HUỲNH TẤN NHÂN", cùng SĐT 0967954750) / Zalo "Nệm Việt Nhật - Nệm Thuần Việt - Cần Đước", chat ghi "21 cần đước" | Cần Đước | Nam | Nam (cả 2) | ✅ | 01/10/2026 | lên ĐH MISA thử |
| HỘ KINH DOANH NỆM VIỆT NHẬT - LÊ NGUYỄN QUANG ĐẠT / Zalo "Nệm Thuần Việt - Việt Nhật (Quang Đạt)" | — | Trung | Trung | ✅ | 30/09/2026 | báo giá đơn Zalo |
| HỘ KINH DOANH NỆM VIỆT NHẬT - NGUYỄN HỮU THẢO / Zalo "Nệm Thắng Lợi - Chính Hãng - Anh Hữu Thảo" — **Nano gấp chỉ +100.000** (Sora gấp +150.000), chốt 08/10/2026 — tức giá = Nano THƯỜNG cùng size +100k, KHÔNG lấy bảng PDF Nano Gấp 3 (bảng đó = Nano +150k); phiếu MAT-DN-01151-1 NA310 2m2 tính 1.886k = +150k, đúng phải 1.836k (28/11/2026); **chỉ mua hàng Việt Nhật → "Cstn" = Natural (NA…)**, chốt 18/10/2026; **sales_team = Nguyễn Bá Trung**, **gối nằm cstn = GNN-LS** (chốt 11/11/2026) | — | Nam | Nam | ✅ | 30/09/2026 | báo giá đơn Zalo |
| HỘ KINH DOANH NGUYỄN THỊ NGA (TDP 10 Phú Thiện, Gia Lai; đi chành anh Tèo/Bảo An Phát) | Phú Thiện, Gia Lai | Trung | "Giá riêng theo khách - TC" | ❌ lệch (ERP không gán bảng miền) | 11/11/2026 | lên đơn ERP 01156 |
| **HOÀNG KHẮC TRƯỜNG** (MISA 070208001678, SĐT 0827121314, Tổ 8 Ấp 3 Thanh Hòa, Bù Đốp; tạo trên ERP 01/12/2026, nhân viên Diệu Vân — KHÁC Dương Minh Thuận 070208010492 dù cùng vùng/địa chỉ giao) · giao địa chỉ "Số 939, đường ĐT759B… (BÙ ĐỐP)-Vận chuyển" · **Ghi chú MẶC ĐỊNH (Tú chốt 01/12/2026): "Gửi chành xe Chị Liên (Đi Bù Đốp)-0918587819"** · Tú đưa MÃ MISA mà ERP không có → TÌM TÊN TRÊN MISA rồi hỏi, đừng tự gán khách cùng địa chỉ (sai đơn 01503) | Bù Đốp, Đồng Nai | Nam | Giá đại lý - Miền Nam | ✅ |
| HỘ KINH DOANH PHAN LIÊM (anh Duy Vũ, Zalo "Trần Duy Vũ") · **giao mặc định "HỘ KINH DOANH PHAN LIÊM-Vận chuyển" = 100-106 Nguyễn Thành Hãn, Nam Phước, Duy Xuyên - 0867599272 (Tú 02/12/2026)** · ghi chú chành để trống | Duy Xuyên, Quảng Nam (Đà Nẵng) | Trung | Giá đại lý - Miền Trung | ✅ |
| Tôn Nữ Thị Tuyết / Cửa hàng Sương Tuyết (325/36 Hùng Vương, Thanh Khê, Đà Nẵng; đi chành anh Lợi; Zalo nhắn qua "Ha Tien", "Nguyễn Công Thành") | Đà Nẵng | Nam | chưa gán | ⚠️ ERP chưa gán bảng giá | 11/11/2026 | lên đơn ERP 01158 |
| **Y HÀ KPƠK** (Tú gọi "Y Hà KPO"; 137 Hà Huy Tập, P. Buôn Ma Thuột, Đắk Lắk) / Zalo "Nệm Việt Nhật Buôn Ma Thuột Đắk Lắk"; đi chành Anh Tèo  — **ĐỊA CHỈ GIAO MẶC ĐỊNH = 137 Hà Huy Tập ("Y HÀ KPƠK-Thanh toán"); "Đại lý Tám Lành, Ea Phê-Vận chuyển" CHỈ dùng khi Tú bảo (02/12/2026)** | Buôn Ma Thuột, Đắk Lắk | Trung | Trung (em gán theo lệnh Tú 12/11/2026) | ✅ | 12/11/2026 | lên đơn ERP 01189 (sales Trần Ngọc Tú do Tú chọn cho đơn này). **Mã MISA đúng = 0901939828**; 12/11/2026 em lỡ để ô hs_ma_misa = 066191003861 (mã của BÙI THỊ LÝ) → phiếu MAT-DN-2026-01136 sang MISA sai mã (Tú bắt 17/11/2026); ERP chặn em sửa, phải nhờ kế toán |
| Trương Thị Hạnh (ERP mã khách "Trương Thị Hạnh", tên hiển thị HỘ KINH DOANH NỆM ĐÀ THÀNH - HUẾ, MISA 045189004155; ERP còn 1 hồ sơ trùng tên KHÔNG mã MISA — đừng dùng) / Zalo "Hạnh Nệm Đà Thành - Huế"; nhận 208 Phạm Văn Đồng - Mỹ Thượng - Huế 0911396869; **Gửi chành anh Lợi**; sale Phạm Thị Diệu Vân | Huế | Trung | Bắc | ❌ lệch | 18/11/2026 | lên đơn ERP 01290 |
| MAI THỊ KIM NGÂN (A. Tài Việt Nhật - 0708885677) (Phú Ngọc, Đồng Nai; nhận ở Bảo Lộc; hay gửi chành Út Nhã hoặc ship vô lấy); sale Nguyễn Bá Trung; **ga 1m8 = GMERD-8** (GPL18 không có hàng) | Đồng Nai / Bảo Lộc | Nam (Tú chốt 19/11/2026) | "Giá riêng theo khách - TC" (Natural 1m8 dày 10cm 5.332.500) | ❌ lệch — Tú chọn miền Nam | 19/11/2026 | lên đơn ERP 01206, 01300 |
| HỘ KINH DOANH NỆM THUẦN VIỆT - ĐẠI LÝ CẦN ĐƯỚC (MISA 080199001079, SĐT 0967954750 — trùng SĐT 2 hồ sơ Huỳnh Tấn Nhân; đơn gần đây đều ở hồ sơ này) — **chành: BOOKSHIP gửi Chành xe Hùng Cần Đước, Số 8 Bãi Sậy, P.13, Q.5, 0917207201** (Tú ghi đơn 01318-2) | Cần Đước | Nam | Nam | ✅ | 20/11/2026 | lên đơn ERP 01318 |
| **HỘ KINH DOANH VẬT LIỆU XÂY DỰNG NGUYÊN** (khách mới, em tạo 20/11/2026 từ Giấy CN ĐKHKD; MST = mã MISA 042181017867; TDP 2B, P. Tân Lập, Đắk Lắk; 0943249075; chủ hộ Võ Thị Hằng?) — **khách của Diệu Vân** (Tú sửa 20/11/2026: nhóm KHÁCH SỈ DIỆU VÂN, Team Quang Công (B2B)) | Tân Lập, Đắk Lắk | Trung | Trung | ✅ | 20/11/2026 | lên đơn ERP 01321 (40 tấm Nano + Gold Max) |

**Tú chốt 27/11/2026:** lên đơn CHỈ dùng 1 trong 3 bảng miền Nam/Trung/Bắc, không dùng "Giá riêng theo khách"; cột "ERP default_price_list" chỉ để tham khảo. Khách chưa có miền trong sổ này → hỏi Tú, rồi ghi miền vào sổ.
| HỘ KINH DOANH NỆM THUẦN VIỆT- LẠI TRẦN PHƯƠNG THÙY (Đà Nẵng; đặt qua Zalo "Phi Trần") — **ĐỊA CHỈ GIAO MẶC ĐỊNH = "Lại Trần Phương Thùy - Giao hàng-Vận chuyển" (441-443 Nguyễn Hữu Thọ, Cẩm Lệ, Đà Nẵng), Tú chốt 04/12/2026**; địa chỉ Điện Bàn ("-Vận chuyển") chỉ dùng khi Tú bảo | Đà Nẵng | Trung (em chọn theo vùng ERP 04/12/2026, chờ Tú xác nhận) | chưa gán | ⚠️ ERP chưa gán bảng giá | 04/12/2026 | đơn 01571 |
