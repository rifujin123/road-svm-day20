# Rà độc lập annotation clip riêng

Phạm vi: xem 76 crop có box `traffic_light`/`traffic_sign`, được chọn ở frame XML 0, 5, 10, 15 của c02/c06/c08/c09/c10. Crop giữ box đỏ; xem tổng quan không đồng nghĩa kiểm chứng đầy đủ ID, outside và toàn bộ clip. Đã xem riêng các chuỗi crop frame 0–19 cho 5 track: c08 ID 4, 5, 6 và c10 ID 1, 2, cùng các ảnh gốc c08/017–020 và c10/016–018.

## Mẫu có thể xác nhận một phần

20 mẫu trong `ket_qua/qc_agent_box_mau.csv` gồm 4 frame cho mỗi track nêu trên. Ở các frame này, box bao đúng loại đối tượng quan sát được; thuộc tính c08 ID 4/5 `guide`, ID 6 `prohibition`, c10 ID 1 `prohibition`, ID 2 `warning` phù hợp với biển nhìn thấy. Đây **chỉ là kiểm loại vật và hình ở frame mẫu**, không tính là 20 mẫu QC đầy đủ. Không kết luận đại diện toàn bộ clip.

## Vấn đề cần sửa / đối chiếu

- c10 track 1, frame XML 7–9 (ảnh 008–010): box lệch lên/phải so với biển cấm, bao một phần biển; frame 12–13 (ảnh 013–014) cũng lệch và cắt mép trên của biển. Theo guideline box cần ôm mặt biển. Cần rà và chỉnh lại từng frame liên quan trong CVAT.
- c10 track 2, frame XML 7–9 và 12–13: box lệch so với biển tam giác cảnh báo, có phần biển ngoài box và phần nền trong box. Cần rà và chỉnh lại các frame.
- c08 track 6 frame XML 14 (ảnh 015): box lệch sang phải và cắt phần bên trái của biển cấm. Cần chỉnh, rà các frame kề.
- Các crop nhỏ/lóa ở c06 và c09 còn cần xem ảnh gốc/video để xác định độ khít, thuộc tính và trạng thái; không mặc định đạt.

Các nhận xét trên là đánh giá độc lập của agent, không giả danh thành viên nhóm. Sau khi lập báo cáo đã sửa 11 box trên bản working: c10 track 1/2 frame 7, 8, 9, 12, 13 và c08 track 6 frame 14. Tọa độ trước/sau tại `ket_qua/qc_agent_box_edits.json`; đặt các box sửa là keyframe, đối chiếu overlay đỏ/xanh với ảnh gốc. Không thay đổi XML nguồn. Cần QC toàn clip sau sửa. Số mẫu được xác nhận QC toàn diện: **0**, do chưa hoàn thành kiểm tra tất cả tiêu chí; không dùng 20 mẫu rà một phần làm mẫu đạt chuẩn ≥60.
