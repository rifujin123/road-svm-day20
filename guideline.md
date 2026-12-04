# Guideline gán nhãn giao thông · v0

**Người chốt: `quangts2531`.** Dùng chung cho 10 clip trong `frames/`. Hai clip đo đồng thuận là `c01` và `c03`. Mỗi người nạp cùng [`cvat_labels.json`](cvat_labels.json) vào project riêng theo [hướng dẫn CVAT](PHAN_CONG.md#3-tạo-task-và-gán-nhãn-trên-cvat).

## 1. Nhãn và thuộc tính

Nhóm đề xuất 5 lớp bên dưới dựa trên các cảnh đã xem. Trước khi tạo task chính thức, trưởng nhóm đối chiếu **kiểu hình, thuộc tính bắt buộc và giá trị cho phép** trong JSON với Road v2.0 của lớp. File HTML chỉ nêu tên các thuộc tính chính. Các giá trị trong JSON là đề xuất ban đầu của nhóm. Nếu cần đổi, cập nhật file chung và nạp cùng phiên bản vào cả 5 project trước khi gán vòng 1.

| Nhãn | Hình trên CVAT | Vẽ gì | Thuộc tính |
|---|---|---|---|
| `lane` | **Polyline** | Vẽ theo tim nét sơn của từng vạch phân làn thấy được. Các đoạn đứt có cùng hướng và cùng vạch giữ một track. Đặt điểm theo cùng chiều giữa các keyframe, từ gần camera ra xa nếu phù hợp. | `style`, `color` theo Road v2.0. |
| `drivable` | **Polygon** | Bao vùng mặt đường có thể xe chạy theo ranh nhìn thấy. Dừng tại lề, dải phân cách hoặc vùng sơn gạch chéo theo Road v2.0. Trên đường không vạch, bám mép mặt đường quan sát được. | Theo cấu hình của lớp. |
| `traffic_light` | **Rectangle** | Ôm sát phần đầu/cụm đèn nhận diện được. Giữ chung một track khi đèn đổi màu. Tách các đầu đèn điều khiển khác nhau nếu nhìn rõ. | `color` theo Road v2.0. Bật **Mutable** trong CVAT. |
| `traffic_sign` | **Rectangle** | Ôm sát mặt từng biển giao thông. Gán nhóm khi nhận diện được dấu hiệu theo Road v2.0. | `group` theo Road v2.0. |
| `crosswalk` | **Polygon** đề xuất | Bao phần vùng vạch qua đường nhận diện được. Một cụm vạch cùng lối qua đường dùng một track theo cách biểu diễn nhóm đã thống nhất. | Theo cấu hình của lớp. |

Trong cấu hình đề xuất, `unknown` là giá trị mặc định khi nhìn ra đối tượng nhưng chưa đủ thông tin để xác định thuộc tính. Chọn một giá trị cụ thể khi nhìn rõ. Với đèn, `off` dùng khi xác nhận đèn đang tắt, còn `unknown` dùng khi màu không đọc được. Các nhóm biển trong JSON gồm biển cấm (`prohibition`), cảnh báo (`warning`), hiệu lệnh (`mandatory`), chỉ dẫn (`guide`) và biển phụ (`supplementary`). Dùng tên giá trị thống nhất từ JSON đã chốt, tránh gõ biến thể giữa các project.

Phạm vi bài này là phần tử đường. Bỏ qua người, phương tiện, bảng hiệu cửa hàng, phản chiếu, chữ giờ/tốc độ/GPS chèn trên video, gương và phần thân xe quay. Vạch dừng, mũi tên mặt đường, chữ mặt đường và mép đường chỉ có nhãn riêng nếu được đưa vào bộ lớp đã chốt.

## 2. Quy tắc gán theo thời gian

1. **Bắt đầu track** ở frame đầu tiên có đủ bằng chứng nhận diện vật. Chọn nhãn và kiểu hình phù hợp, rồi chọn **Track** trong CVAT.
2. **Giữ ID cho cùng một vật** khi đi qua các frame hoặc bị che tạm thời. Khi còn nhận ra vật nhưng bị che một phần, đánh dấu **Occluded**. Khi mất hẳn khỏi hình, đánh dấu **Outside** tại frame đầu tiên không nhìn thấy. Nếu xuất hiện lại và xác định được là cùng vật, tiếp tục ID cũ. Nếu không đủ căn cứ, mở track mới và ghi ca khó.
3. **Đặt keyframe khi hình thay đổi đáng kể**, ví dụ vạch bắt đầu bị che hoặc biển sắp ra mép ảnh. Rà frame nội suy ở giữa. Với polygon, giữ thứ tự đỉnh và chiều vẽ nhất quán để biên không giật.
4. **Đổi thuộc tính đúng lúc.** Đổi `traffic_light.color` ở frame đầu tiên thấy đèn thực sự đổi màu. Ánh lóa hoặc mất nét ngắn được ghi là ca khó nếu cách xử lý chưa rõ. Giữ `traffic_sign.group` và thuộc tính ổn định của vạch nhất quán cho cùng track, trừ khi sửa một giá trị sai.
5. **Dừng khi hết bằng chứng.** Nếu đèn hoặc biển quá mờ để khẳng định lớp, bỏ frame/vật đó theo Road v2.0 và ghi lý do ở trường hợp có thể gây bất đồng. Nếu nhận ra lớp nhưng thuộc tính chưa rõ, dùng giá trị không xác định đã được lớp chấp nhận. Tránh kéo dài box hoặc polygon qua phần bị che hoàn toàn.

## 3. Ca cần thống nhất trên bộ frame này

| Clip | Tình huống | Áp dụng v0 |
|---|---|---|
| `c01` | Giao lộ đêm có phản quang xanh/đỏ trên mặt đường. | Vẽ box trên đầu đèn thật. Kiểm frame kề nhau trước khi đánh dấu đèn đổi màu. |
| `c03` | Vạch mờ có xe máy đi qua và có nhiều loại vạch tại giao lộ. | Khi nhận diện được, phân biệt vạch qua đường với vạch làn hoặc vạch dừng. Giữ ID nếu cùng vạch hiện lại sau xe. Ghi ca nào chưa đủ bằng chứng. |
| `c02` | Xe buýt che phần bên phải rồi ra khỏi cảnh. | Tạo keyframe trước và sau lúc che. Chỉ nối lại vạch cùng ID khi thấy hai phần khớp về vị trí và hướng. |
| `c04`, `c05` | Đường không vạch rõ, một clip quay ban đêm. | Vẽ `drivable` từ phần mặt đường nhận diện được. Loại gương, thân xe và chữ chèn khỏi biên. |
| `c08`, `c09` | Biển chỉ hướng ở xa và vùng gạch chéo gần nhánh rẽ. | Kiểm biển theo danh mục lớp. Ghi ca khó ở biên vùng xe chạy và che GPS nếu đưa frame `c09` vào tài liệu nhóm. |

## 4. Chốt trước khi gán chính thức

- Ba annotator gán thử **3 frame khác nhau**, mỗi người một frame. Có thể dùng `c02/014`, `c06/007` và `c08/014` để thử vạch, box và polygon trên clip riêng.
- Trưởng nhóm chốt bộ lớp, trường thuộc tính, giá trị cho phép và cách xử lý che khuất. Data lead dùng đúng cấu hình đó khi tạo các task.
- Trong vòng 1, ghi ca chưa rõ theo mẫu **clip, frame, lớp, cách hiểu và câu hỏi** trong `edge_cases.csv`. Ba bản của mỗi clip chung được lưu riêng đến khi có kết quả đồng thuận v0.
- Chỉ cập nhật v1 sau khi coach duyệt đề xuất. Ghi mã form và các track bị ảnh hưởng trong `changelog.md`. Giữ riêng bản v0 và xuất `guideline_v0.pdf`, `guideline_v1.pdf` cho gói nộp.
