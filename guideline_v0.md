# Guideline v0 · Nhãn phần tử đường trên video

**Phụ trách theo phân công:** `quangts2531`. **Trạng thái:** bản v0 để nhóm rà soát. Bộ dữ liệu đang dùng gồm 10 clip × 20 JPG. Hai clip overlap theo `sources.csv` là `c01` (giao lộ đêm có đèn) và `c03` (giao lộ ban ngày, vạch mờ và xe máy che vùng vạch).

**Lý do chọn 5 lớp:** `lane` và `drivable` thể hiện biên không gian xe chạy; `traffic_light` và `traffic_sign` thể hiện tín hiệu điều khiển giao thông; `crosswalk` thể hiện vùng qua đường thường bị phương tiện che. Năm lớp này xuất hiện hoặc cần đánh giá trong các cảnh đã chọn và phù hợp phạm vi phần tử đường của lab.

| Lớp | Hình và thuộc tính | Quy tắc vẽ |
| --- | --- | --- |
| `lane` | Polyline, `style`, `color` | Bám tim vệt sơn phân làn. Giữ chung ID cho các đoạn đứt của cùng vạch và giữ thứ tự điểm từ gần tới xa. |
| `drivable` | Polygon | Bám mép mặt đường thấy được, dừng tại lề, dải phân cách và vùng gạch chéo. Cảnh hẻm thiếu vạch dùng mép mặt đường nhìn rõ. |
| `traffic_light` | Rectangle, `color` động | Ôm đầu đèn thực, tách từng đầu đèn nhận diện được. Giữ ID khi đèn đổi màu thật. |
| `traffic_sign` | Rectangle, `group` | Ôm sát từng mặt biển, tách biển phụ. Chọn nhóm khi đủ dấu hiệu nhận diện. |
| `crosswalk` | Polygon | Bao vùng sọc cùng một lối sang đường. Dừng tại giới hạn còn nhận diện được. |

**Vòng đời track.** Bắt đầu ở frame đầu đủ bằng chứng nhận ra đối tượng. Đánh dấu `occluded` khi còn nhận ra vật bị che một phần và `outside` ở frame đầu vật mất hẳn. Nối lại cùng ID nếu chắc chắn cùng vật. Đặt keyframe trước/sau biến động và rà nội suy. Thuộc tính động chỉ đổi khi nhiều frame hoặc hình rõ cho thấy sự thay đổi thực. Dùng `unknown` khi nhận ra lớp nhưng chưa rõ thuộc tính. `off` cần bằng chứng đèn tắt.

**Vùng ngoài phạm vi.** Người, phương tiện, đèn pha, phản quang, chữ và GPS chèn, gương và thân xe quay, bảng quảng cáo, vạch dừng và mũi tên mặt đường. Giữ phương tiện như bằng chứng che khuất. Ghi ca mơ hồ vào `edge_cases.csv`.

**Ba frame dùng để thử quy tắc.** `c01/011`: tách đầu đèn khỏi bộ đếm và phản quang. `c02/016`: kiểm ID vạch khi lộ dần sau xe buýt. `c08/011`: dừng `drivable` trước vùng sơn gạch chéo và gán riêng từng mặt biển.

Dùng [bộ nhãn chung](cvat_labels.json) khi nhập vào CVAT. JPG `001` tương ứng frame XML `0`. Lớp và thuộc tính trong gói cục bộ theo JSON hiện có và chờ đối chiếu bản Road v2.0 của lớp trước khi chốt.
