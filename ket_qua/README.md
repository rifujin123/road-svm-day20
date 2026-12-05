# Kết quả tái lập và mẫu QC

- `iaa_may.json`: 6 phép so sánh giữa các bản v0/official cùng 4 phép giữa ann1 official và ann2 v0/v1. Mỗi phép có đường dẫn và SHA-256 của đầu vào; official được rà sửa, không tự coi là bản độc lập hay gold.
- `qc_may.json`: kết quả `track_qc` trên 10 XML working, kèm SHA-256. Bước nhảy hình học là ứng viên, không phải lỗi đã xác nhận; flicker chưa rà không được tính là 0.
- `mau_qc_working.csv`: 157 nhãn thuộc 8 clip riêng, chọn ở frame XML 0, 5, 10, 15. Trạng thái pending: chưa phải mẫu đã được kiểm duyệt, không dùng tính tỷ lệ lỗi.

Các kết quả tự động không thay thế việc đối chiếu ảnh/video, duyệt quy tắc, xác nhận giấy phép và quyết định nộp.
