# QC bổ sung: đèn c06 và vạch c05/c07

Bảng `qc_bo_sung_den_vach.csv` gồm 30 nhãn-frame từ ba clip, ghi hash XML lúc rà và đường dẫn ảnh crop cục bộ. Các ảnh `raw/` có thể chứa dữ liệu nhạy cảm; không đưa ra nơi công khai. Đây là kết quả rà bằng AI theo yêu cầu, không giả danh thành viên.

- **15 pass mẫu c06:** track đèn 3, 4, 5 ở mỗi frame XML 10, 12, 15, 18, 19. Đã xem từng track trên chuỗi 20 frame; box bám đầu đèn đỏ ở các mẫu, ID nhất quán, color red không đổi và không thấy che tại mẫu. QCV-23 về polygon/polyline không áp dụng box. Đèn nhỏ và ảnh có độ phân giải hữu hạn; không suy kết quả cho vật khác hoặc khẳng định không bỏ sót.
- **15 pending:** 4 mẫu drivable c05 và 11 mẫu lane c07. Đã xem overlay 4 frame đại diện; biên drivable thiếu sáng hoặc các đoạn vạch mờ/bị xe che chưa đủ chắc để chốt các QCV về ranh, nối ID, che khuất. Không sửa XML và không coi chúng là lỗi đã xác nhận.

Khi ghép với `qc_tong_hop_snapshot.csv`, hai bảng có 116 khóa nhãn-frame khác nhau: 86 pass mẫu, 29 pending và 1 đã sửa chờ kiểm; pass thuộc 6 clip, 4 lớp và 14 track. Đây là tập mẫu chọn có chủ đích, một số track lặp nhiều frame, không phải 86 đối tượng độc lập, không đại diện toàn bộ dataset. Cần giữ các dòng chưa kết luận trong mẫu và kiểm đủ trước khi tính tỷ lệ lỗi hoặc chốt Release.
