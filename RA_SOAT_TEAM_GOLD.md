# Rà hai ứng viên nhãn chuẩn c01/c03

Đã xem ảnh chồng nhãn của từng ứng viên trên tất cả 20 frame/clip, theo thứ tự từ XML 0 đến 19, ở kích thước 800 × 450 mỗi ảnh. Xem thêm crop 20 frame gốc cho c01 đèn ID 1, biển ID 4 và c03 biển ID 5. Overlay lưu trong `raw/`, không chia sẻ công khai vì có thể chứa người/biển số. Việc xem tổng quan không thay thế kiểm chi tiết từng đường biên hay xác nhận độc lập bởi con người.

## Đã sửa c03 track 5

Track `traffic_sign` ID 5 ở bản ann1 ban đầu bám vào người/xe thay vì biển cấm đỗ gần đó; đồng thời track chỉ xuất hiện từ frame 10. Biển cấm đỗ nhận diện được trên ảnh từ frame 0 tới 19. Đã chỉnh riêng ứng viên: 20 box bám biển và `group=prohibition`, mỗi box là keyframe. Dùng thành phần màu xanh HSV trên vùng ảnh gần biển, nới 3 px và xem crop overlay từng frame; lưu tọa độ trong `cvat_export/team_gold_candidate/sign_c03_correction.json`. Khung là xấp xỉ trên vật nhỏ, cần rà sát biên ở độ phân giải gốc trước khi tuyên bố chuẩn cuối. XML ann1 official không bị thay đổi.

## Những điểm đã quan sát và còn cần xem

- c01 crosswalk ID 5 từ ann2 ban đầu xuất hiện từ frame 5 đến cuối. Rà ảnh gốc thấy phần vạch đã nhận ra từ frame 4, bị ô tô/xe máy che một phần; đã bổ sung polygon frame 4 và đánh dấu occluded. Biên là xấp xỉ, cần kiểm chéo.
- c01 đèn ID 1 chứa vùng sáng phía trên và đèn xanh phía dưới; chưa xác định chắc vùng sáng trên là phần đầu đèn hay bộ đếm. Nếu là bộ đếm, box hiện rộng quá phạm vi guideline; cần đối chiếu footage gốc/coach.
- c03 crosswalk ID 1 còn hiển thị đến frame 12, frame 13 outside; ảnh frame 12 còn phần sọc ở đáy khung, frame 13 không còn nhận ra vạch.
- c03 ID 3/4 là đèn, lần lượt ra khỏi khung về phải và phía trên; cần rà lại thời điểm outside và hình box trên ảnh gốc.
- Ranh `drivable` ở hai clip, sự đầy đủ của các vật nhỏ và trạng thái che khuất vẫn cần kiểm riêng; không thể kết luận mọi nhãn đạt chỉ qua ảnh thu nhỏ.

Ứng viên vẫn chưa phải hai bản team-gold đã được chốt. Các file metadata vẫn giữ tên task nguồn; manifest ghi hash và các thành phần tạo bản ứng viên.


## Rà chi tiết bổ sung

- `c03` track 1 crosswalk: xem overlay ảnh gốc frame 7–12; ở frame 7–10 mép gần polygon cắt một phần đầu vạch đang thấy. Đã dịch mép gần theo ảnh, giữ `occluded=1` đã có tại frame 7–11 khi xe máy che một phần, và đánh dấu keyframe. Chi tiết trước/sau cùng hash tại `cvat_export/team_gold_candidate/crosswalk_c03_correction.json`. Frame 12–13 được giữ nguyên; tiếp tục đối chiếu nội suy khi import.
- `c01` track 5 crosswalk: đối chiếu frame 14–19. Đã đánh dấu `occluded=1` frame 18–19 khi xe máy che một phần; log `crosswalk_c01_occlusion.json`.
- Polygon của cả hai XML đều hợp lệ theo phép kiểm hình học. Đây là kiểm tra mẫu và cấu trúc, chưa đảm bảo không bỏ sót vật nhỏ. Đèn `c01` ID 1 còn lóa, không tự kết luận vùng trên là bộ đếm. Ứng viên chưa được tuyên bố gold hoàn chỉnh.

- Lưu frame 3, 4, 6 của crosswalk c03 thành keyframe sau khi xem overlay vì các polygon lân cận có số đỉnh khác nhau; tọa độ không đổi, xem `crosswalk_c03_keyframes.json`. Đã có phép thử roundtrip CVAT trước lần rà mới; cần chạy lại vì c01 vừa thay đổi.

- Kiểm tra tĩnh hai XML: trong các đoạn keyframe polygon/polyline và box không có outside, không phát hiện frame trung gian sai tuyến tính trên 1 px hay số đỉnh khác nhau. Đây là kiểm tra giả định nội suy tuyến tính, không thay thế thử nhập lại CVAT.


## Rà độc lập bổ sung

- c01 track 3: ảnh gốc frame 12 đèn bị người đi xe che kín; đánh dấu outside ngay frame 12 thay vì giữ box trên vật che. Frame 13 chỉ thấy lóe xanh sát mép, chưa đủ thấy thân đèn, giữ outside. Nhật ký `light_c01_outside_correction.json`.
- c01 track 5: bổ sung frame 4 dựa trên sọc đã thấy một phần, đánh dấu occluded do xe che; biên lấy theo ảnh và frame kế, cần kiểm chéo. Nhật ký `crosswalk_c01_frame4.json`. Ảnh overlay cục bộ `raw/c01_frame4_crosswalk_final.jpg` chứa phương tiện và cần che trước khi chia sẻ.
- Đã rà chuỗi đèn/biển c01 và c03 bằng crop từng frame. Riêng đèn c01 track 1 có vùng sáng hình chữ số ở phía trên nhưng vỏ bị cháy sáng, chưa xác định chính xác đường biên giữa bộ đếm và cụm đèn; không tự cắt dựa trên suy đoán. c03 track 4 frame 1 còn mảnh sát mép trên, cần giữ lưu ý khi kiểm CVAT.
- Mọi thay đổi là trên ứng viên, không đổi bản official hoặc bản độc lập. Phải chạy lại import/export CVAT đối với hash c01 sau lần chỉnh này; không dùng kết quả roundtrip cũ để xác nhận bản mới.


## Kiểm độc lập c03 track 4 frame 1

Ảnh gốc frame XML 1 chỉ còn một dải đáy cụm đèn sát mép trên, cao vài pixel. Từ frame 0 có thể liên hệ với cụm đèn, nhưng không còn phân biệt chắc ranh từng đầu và màu; box hiện `y=0..17` bao khá nhiều trời. Frame 2 cụm đã ra khỏi ảnh. Giữ nguyên ứng viên và đánh dấu điểm này **pending** để thống nhất quy ước: giữ phần vỏ còn thấy hay đặt outside khi không còn nhận dạng riêng đầu đèn. Ảnh phóng to cục bộ `raw/c03_frame1_edge_check.png`; không tự cắt box hoặc đổi outside khi chưa đủ bằng chứng.
