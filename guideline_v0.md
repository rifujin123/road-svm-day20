# Guideline v0 · Nhãn phần tử đường trên video

Áp dụng cho 10 clip của nhóm. Cả 5 project CVAT dùng chung [`cvat_labels.json`](cvat_labels.json). Tên lớp, kiểu hình và thuộc tính dưới đây khớp với JSON. Nếu đội cần điều chỉnh theo Road v2.0, cập nhật cả hai file trong cùng commit và thống nhất trước khi gán.

| Lớp | Kiểu hình CVAT | Cách gán | Thuộc tính |
| --- | --- | --- | --- |
| `lane` | `polyline` | Vẽ theo tâm vệt sơn từ gần đến xa. Các đoạn đứt thuộc cùng một vạch giữ cùng track. | `style`, `color` |
| `drivable` | `polygon` | Bao vùng mặt đường xe có thể chạy, bám mép nhìn thấy ở đoạn thiếu vạch. | Không có |
| `traffic_light` | `rectangle` | Vẽ box sát vỏ đầu hoặc cụm đèn tín hiệu. Giữ cùng track khi đèn đổi màu. | `color` |
| `traffic_sign` | `rectangle` | Vẽ box sát mép từng mặt biển giao thông, kể cả biển phụ nhận diện được. | `group` |
| `crosswalk` | `polygon` | Bao vùng vạch sang đường nhận diện được. Các vạch thuộc cùng một lối sang đường dùng cùng track. | Không có |

| Thuộc tính | Giá trị trong CVAT | Theo frame |
| --- | --- | --- |
| `lane.style` | `unknown`, `solid`, `dashed`, `double_solid`, `double_dashed`, `solid_dashed` | Cố định |
| `lane.color` | `unknown`, `white`, `yellow` | Cố định |
| `traffic_light.color` | `unknown`, `red`, `yellow`, `green`, `off` | Có thể đổi (Mutable) |
| `traffic_sign.group` | `unknown`, `prohibition`, `warning`, `mandatory`, `guide`, `supplementary` | Cố định |

Các thuộc tính đều là danh sách chọn với mặc định `unknown`. Chọn giá trị cụ thể khi nhìn rõ. Với đèn, dùng `off` khi thấy rõ đèn đang tắt và dùng `unknown` khi chưa xác định được trạng thái. Nhóm biển lần lượt gồm biển cấm, cảnh báo, hiệu lệnh, chỉ dẫn và biển phụ.

## Năm quy tắc cho track

1. Giữ cùng ID khi theo dõi cùng vạch, vùng, cụm đèn, biển hoặc lối sang đường. Dùng keyframe và kiểm lại frame nội suy.
2. Khi vật bị che nhưng vẫn có đủ căn cứ giữ nhận dạng, giữ ID và bật `occluded` ở các frame bị che phù hợp với guideline lớp.
3. Đánh dấu `outside` khi vật ra khỏi ảnh. Kiểm frame cuối vật còn thấy và frame đầu vật ra ngoài.
4. Mở track mới khi có vật khác hoặc khi không đủ căn cứ nối với track đã mất. Ghi clip và frame vào edge-case log nếu còn phân vân.
5. Chỉ đổi `traffic_light.color` tại frame có bằng chứng đèn thực sự đổi trạng thái. Khi một frame bị chói hoặc bị che, xem các frame liền kề và ghi ca khó nếu vẫn không xác định được.

Vùng bỏ qua gồm chữ giờ, tốc độ, GPS/logo in trên hình, nắp capo và vết bẩn kính. Xe và người được xem là vật che khi chúng che phần tử đường.

## Ca cần thử ở Task 1

- Vạch biến mất sau xe máy, rồi hiện lại ở vị trí thay đổi do góc camera.
- Đèn hoặc bộ đếm mờ/chói khiến một frame có vẻ đổi màu.
- Biển phụ bị che một phần hoặc vùng xe có thể đi trong hẻm thiếu vạch.
