# Air Core Pickup Coil – Quick Break MPI | R12-Web

Mở `index.html` trên GitHub Pages hoặc giải nén toàn bộ gói để đọc ngoại tuyến. R07 kế thừa R06 sửa giao diện, nhập số thập phân, thông báo lỗi và phóng sơ đồ; giữ nguyên thiết kế, dung sai và mô hình R05.

Bản công khai không chứa chứng chỉ nội bộ, URL Drive ASTM hoặc bản sao ba PDF Magnaflux/ASNT. Tra tài liệu lịch sử tại thư viện nhà phát hành theo trích dẫn; không coi tài liệu đời mới là cùng revision. MIL-M-6867C là căn cứ kỹ thuật lịch sử đã bị hủy bỏ. Các phiếu trống và công cụ tính không phải phê duyệt phương pháp.

Kiểm tra `SHA256SUMS.txt` trước triển khai. Thay cây tệp hiện hành theo đúng gói này; không chỉ ghi đè các file mới. Các blob cũ trên lịch sử Git có thể còn truy cập, việc xử lý lịch sử cần quyết định riêng của chủ repository.

R07 chỉ sửa nhận diện revision ở tiêu đề, banner, footer, hướng dẫn chia sẻ và README; thiết kế R05 và mã tính/CSS R06 giữ nguyên. Bản ứng viên chưa được Work nghiệm thu độc lập hoặc phê duyệt phát hành.

R08 bổ sung tám thông số đầu vào, revision và cảnh báo vào nội dung sao chép; tách thông báo sao chép khỏi cảnh báo mô hình. Không đổi công thức, dung sai, miền nhập hay CSS. R08 là ứng viên chưa phê duyệt.

R09 ứng viên: bổ sung trường hợp TBS2202B ở mục 7 và 10, không đổi thiết kế R05. Không chứa số serial, dữ liệu hay link CCHC nội bộ. Chưa nghiệm thu, chưa triển khai.

R10 sửa lỗi Chromium bỏ dấu phẩy thập phân bằng ô text có parser riêng; cả tám trường giữ giới hạn R05. Chấp nhận dấu chấm hoặc phẩy thập phân, không hỗ trợ dấu nhóm hàng nghìn hoặc ký hiệu mũ. Dữ liệu sai khóa sao chép; kết quả copy dùng dấu chấm. R09 bổ sung TBS2202B được giữ nguyên. R10 chưa phê duyệt triển khai.

R11: số vòng chỉ nhận chữ số; bảy ô còn lại giữ quy tắc thập phân R10 và hiển thị giá trị diễn giải không nhóm hàng nghìn. Không thay đổi công thức, dung sai, giới hạn hoặc TBS2202B.

R12: input ambiguity, exact decimal floor, single-layer occupied width, nonzero display. Nominal R05 unchanged.
