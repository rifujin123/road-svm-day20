# Rà clip riêng c08 và c10

Đã xem ảnh crop có annotation tại 20 frame của 5 track: c08 biển chỉ dẫn ID 4/5, biển cấm ID 6; c10 biển cấm ID 1, biển cảnh báo ID 2. Đối chiếu loại biển, nhóm thuộc tính, ID và thời điểm vào/ra trong chuỗi; QCV-23 không áp dụng cho box. Các ảnh crop lưu local `raw/review_private_b/` có thể chứa thông tin nhạy cảm, không đưa lên repo.

32 dòng nhãn-frame tại `qc_private_b.csv`: 30 pass trong phạm vi từng mẫu đã xem, 2 pending do biển cảnh báo c10 quá nhỏ ở frame XML 0 và 3. Đây là mẫu chọn có chủ đích từ 5 track và 2 clip, **không phải mẫu ngẫu nhiên hoặc đại diện toàn bộ 8 clip riêng**; không dùng riêng 30 dòng này suy rộng tỷ lệ lỗi dataset. Mỗi dòng ghi hash XML sau sửa. Kết quả không tuyên bố khung hình không bỏ sót vật khác.

## Sửa thêm sau kiểm tra

Track c08 ID 6 tại frame XML 7–12 có box lệch/cắt biển. Đã sửa 6 box trong XML working, đặt keyframe=1 và đối chiếu crop trước/sau (`raw/review_private_b/c08_proposed.png`), nhật ký cũ/mới và SHA-256 tại `qc_private_b_edits.json`. Không sửa bản nguồn `v0/day20_c08_ann3.xml`. XML hiện tại cần đối chiếu lại nội suy khi import CVAT; không mặc định những track chưa xem đã đạt.


## Rà bổ sung c07 và c09

Đã xem ảnh gốc và ảnh overlay lane/drivable ở frame XML 0, 5, 10, 15 của cả hai clip; 31 nhãn-frame có hình trong `qc_private_b_lane.csv`. Trong đó 12 mẫu có vị trí tim vạch và thuộc tính tương đối phù hợp trên ảnh được chọn; vẫn chỉ là kiểm tra hình học một phần, chưa kết luận QCV-21–24 trên cả chuỗi. Còn 19 mẫu pending do vạch xa/mờ, biên vùng đường hoặc che khuất cần đối chiếu thêm. Số này không được cộng thành mẫu QC hoàn chỉnh. Ảnh c09 có GPS; overlay chỉ được lưu local trong `raw/review_private_b/`. Không sửa XML c07/c09.
