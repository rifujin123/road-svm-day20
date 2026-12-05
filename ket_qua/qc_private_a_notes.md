# Kiểm QC clip riêng c02, c04, c05 và c06

Đã xem overlay mẫu frame 0, 5, 10, 15 cho từng track trong bốn clip; xem toàn bộ chuỗi 20 frame đối với c04 track 0, c05 track 0/1, c02 track 1 và c06 track 3–7. Ảnh cục bộ đặt dưới `raw/qc_review_...` và `raw/qc_seq_...`, có thể chứa thông tin riêng tư nên không chia sẻ nguyên dạng.

Kết quả từng nhãn-frame trong `qc_private_a.csv`: pass là nhận định của trợ lý AI theo ảnh đã xem, không giả danh thành viên; pending chưa kết luận; fail có vấn đề cần sửa. QCV-23 kiểm chuyển động chuỗi và nguồn thay đổi theo quan sát; không khẳng định đã xác thực mọi pixel. Không suy rộng kết quả từ một track sang toàn clip. Các mẫu c04 cùng một track ở nhiều frame, vì vậy độ đa dạng thấp. Cần nhập lại CVAT và đối chiếu nội suy sau sửa trước khi đóng QC.

Đã phát hiện và chỉnh 24 shape ở c06 trong working: biển track 6 frame 0–4, 6–8 (frame 8 thành outside); biển track 7 frame 6–9, 11–13; đèn track 3–5 frame 16–18. Đã kiểm crop sau sửa hai track biển và ảnh đèn có lưới tọa độ; log trước/sau tại `qc_private_a_c06_edits.json`. Bản v0 nguồn giữ nguyên. Frame 0 biển track 6 đã chỉnh mép, chờ kiểm chéo; trong CSV ghi fixed_pending_recheck.

Bốn ảnh mẫu c05 và c06 lane/drivable mới xem tổng quan; những nhãn này chưa được cấp kết quả QC hoàn chỉnh. Các c04 frame 16–19 có độ nhảy máy đo 16 px/frame, chưa xác định đầy đủ nguyên nhân nên để pending.
