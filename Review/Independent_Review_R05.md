# Rà soát độc lập hồ sơ Air Core Pickup Coil – R05
Ngày: 27/11/2026. Đối tượng: package R04 và tài liệu PDF trong package. Phạm vi: rà soát kỹ thuật, tính toán, thiết kế và chuẩn bị xác nhận phương pháp; không phải nghiệm thu phần cứng.

## Kết quả và quyết định
| ID | Phát hiện | Xử lý | Trạng thái |
|---|---|---|---|
| A01 | MIL trang 31 quy định 1000 vòng, No.38, ống 1-1/4 in, vùng quấn khoảng 5/8 in, tải 1000 Ω, 15000 AT, peak 8/6/4/3 V. Không quy định DCR/L. | Giữ thiết kế; OD là diễn giải kỹ thuật, POM thành dày ưu tiên. | Đã kiểm tra ảnh trang 31 |
| A02 | QB-2 manual PDF tr.6 xác nhận 5 shot, MIN, 0,5 s, 15000 AT, +0,5 V khuyến nghị. | Giữ phân loại nguồn; không coi giới hạn là yêu cầu trực tiếp ASTM. | Đã kiểm tra ảnh trang 6 |
| A03 | L R04 33,138634 mH tái lập bằng dạng Carlson của hỗ cảm; lớp cuối cân giữa cho 33,371092 mH. | Thêm script độc lập, CSV, JSON; lưu ý cùng giả định vòng tròn, không phải độc lập về vật lý. | Đã sửa |
| A04 | Datasheet Elektrisola AWG 38: 1,984–2,237 Ω/m, men Single Build OD 0,107–0,119 mm. 12 tổ hợp hình học cho R25 khoảng 205,7–234,8 Ω chưa tính đầu dây. | Dải sàng lọc sơ bộ 205–240 Ω, ưu tiên dự báo theo Ω/m lô dây. Không dùng 226±12 Ω để loại đầu dò. | Đã sửa |
| A05 | Vị trí tải ở đầu scope có thể khác tải trực tiếp ở đầu cuộn khi xét cáp. R linh kiện khác tải hiệu dụng. | Ưu tiên tải gần đầu dò, đo R/Rin, xác nhận cấu hình cáp. | Đã sửa |
| A06 | Xung yếu hoặc không có xung dễ bị nhầm INVALID nếu trigger dựa trên xung đo. | Mốc ngắt độc lập; giữ shot thấp hợp lệ, đánh giá giới hạn phát hiện. | Đã sửa |
| A07 | Tín hiệu AC thử độ nhạy không đủ xác nhận đáp ứng xung. | Bổ sung dΦ/dt, quy ước peak/RMS, thử xung đơn, độ lặp, quy tắc mục tiêu có U. | Đã sửa |
| A08 | eKalk không truy xuất được; Circuits.dk mô tả bán kính trong, khác định nghĩa Wheeler gốc. | Gắn cảnh báo; dùng Wheeler gốc và Carlson làm tính toán kiểm chứng. | Đã sửa |
| A09 | Lớp lót, hướng quấn, vị trí lớp cuối và độ tròn ảnh hưởng hình học thực. | Bổ sung hướng dẫn và record. | Đã sửa |

## Căn cứ
- MIL-M-6867C §4.3.2.5.1.1 và Table V, trang PDF 31; Magnaflux QB-2 Operating Instructions 2011, trang PDF 5–6, 8. PDF gốc giữ nguyên.
- [Wheeler (1928)](https://www.worldradiohistory.com/Archive-IRE/20s/IRE-1928-10.pdf); [NIST DLMF §19.34](https://dlmf.nist.gov/19.34); [Rosa & Grover](https://nvlpubs.nist.gov/nistpubs/bulletin/08/nbsbulletinv8n1p1_A2b.pdf).
- [Elektrisola NEMA/metric](https://www.elektrisola.com/Attachments/TechnicalDataBySize/ELEKTRISOLA_EnCuWire_NEMAmetric_Datasheet_eng.pdf), trang 1, hàng 38,0; kiểm tra trực tiếp ảnh bảng. Không coi là chứng chỉ lô dây mua.
- [Circuits.dk](https://www.circuits.dk/calculator_multi_layer_aircore.htm); [CalcEngines](https://calcengines.com/electronics/capacitors-inductors/air-core-inductor-calculator/). eKalk chưa truy cập được trong lần này.

## Điểm chưa thể đóng
Chưa đo nguyên mẫu, chưa xác nhận đáp ứng động/độ không đảm bảo đo, chưa có lô dây thực, lực kẹp và cấu hình máy cụ thể, chưa kiểm chứng phạm vi hiệu chuẩn scope/generator tại ngày dùng, chưa xác lập thẩm quyền phê duyệt đơn vị sử dụng hoặc sự chấp thuận OEM/khách hàng. Dải 205–240 Ω và 29,8–36,4 mH chỉ là sàng lọc, không phải dung sai MIL. Mục tiêu ±0,2 V và s≤0,05 V là mục tiêu phát triển chờ phê duyệt. Không sử dụng hồ sơ để cấp kết luận MPI khi chưa xác nhận và phê duyệt.

## Kiểm tra package
- HTML: kiểm tra Chromium với nội dung HTML được nạp trực tiếp (môi trường kiểm tra chặn truy cập file://). Giá trị mặc định, đổi bước quấn, đầu vào sai/quá lớn, reset, zoom, menu mobile: đạt; không lỗi JavaScript, mobile 390 px không tràn ngang trang.
- 88 tham chiếu nội bộ được kiểm tra tồn tại (file/anchor), không trùng ID; CSV có số cột nhất quán. Không khẳng định đã mở trực tiếp mọi PDF bằng link file:// trong Chromium.
- PDF gốc 5/5 khớp từng byte với R04.
