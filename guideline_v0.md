# Guideline v0 · Nhãn phần tử đường trên video

Bản nháp trước khi xem contact sheet. Đối chiếu hình vẽ và bộ thuộc tính với Guideline Road v2.0 của lớp trước khi chốt. Điền số clip thực sự có từng lớp để xác nhận lý do chọn.

| Lớp | Hình và thuộc tính dự kiến | Lý do chọn sơ bộ |
| --- | --- | --- |
| `lane` | Polyline theo tâm vệt sơn từ gần đến xa. `position`, `style`, `color`, `kind` | So độ nhất quán trên đường có vạch rõ và ở đoạn vạch bị che |
| `drivable` | Polygon bao vùng xe đi được khi đường trống. `area_type` | Vẫn có thể gán trong hẻm và nơi thiếu vạch sơn |
| `traffic_light` | Rectangle sát vỏ cụm đèn. `color`, `type`, `facing`, `edge_zone` nếu Road v2.0 yêu cầu | Giao lộ cho phép kiểm tra đổi màu thực và độ ổn định của track |
| `traffic_sign` | Rectangle sát mép từng biển, kể cả biển phụ. `group`, `facing`, `edge_zone` nếu Road v2.0 yêu cầu | Clip nhiều biển cho phép so cách phân nhóm và xử lý biển phụ |

## Năm quy tắc cho track

1. Giữ cùng ID khi theo dõi cùng vạch, vùng, cụm đèn hoặc biển. Dùng keyframe và kiểm lại frame nội suy.
2. Khi vật bị che nhưng vẫn có đủ căn cứ giữ nhận dạng, giữ ID và bật `occluded` ở các frame bị che phù hợp với guideline lớp.
3. Đánh dấu `outside` khi vật ra khỏi ảnh. Kiểm frame cuối vật còn thấy và frame đầu vật ra ngoài.
4. Mở track mới khi có vật khác hoặc khi không đủ căn cứ nối với track đã mất. Ghi clip và frame vào edge-case log nếu còn phân vân.
5. Chỉ đổi thuộc tính động tại frame có bằng chứng thay đổi thật. Khi một frame bị chói hoặc bị che, xem các frame liền kề và ghi ca khó nếu vẫn không xác định được.

Vùng bỏ qua gồm chữ giờ, tốc độ, GPS/logo in trên hình, nắp capo và vết bẩn kính. Xe và người được xem là vật che khi chúng che phần tử đường.

## Ca cần thử ở Task 1

- Vạch biến mất sau xe máy, rồi hiện lại ở vị trí thay đổi do góc camera.
- Đèn hoặc bộ đếm mờ/chói khiến một frame có vẻ đổi màu.
- Biển phụ bị che một phần hoặc vùng xe có thể đi trong hẻm thiếu vạch.
