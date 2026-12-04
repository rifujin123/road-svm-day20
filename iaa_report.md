# Đồng thuận trên hai overlap clip

**Phụ trách theo phân công:** `nguyenminhduc221202-ops`. Ba người gán độc lập là `rifujin123`, `lamtrunghieu03` và `nguyenminhduc221202-ops`.

| Clip | Cảnh | Bản làm việc hiện có | XML độc lập v0 | XML độc lập v1 |
| --- | --- | --- | --- | --- |
| `c01` | Giao lộ đêm, có đèn và phản quang | [Một bản nháp](cvat_export/draft/day20_c01_draft.xml) | 0/3 | 0/3 |
| `c02` | Vạch mờ hoặc bị xe buýt che | [Một bản nháp](cvat_export/draft/day20_c02_draft.xml) | 0/3 | 0/3 |

F1 theo lớp, lệch polyline, kappa, ID switch và flicker đang chờ các bản độc lập. Team-gold cần thống nhất từ các bản độc lập sau khi khóa v1. Các trường chưa đo để trống khi điền Sheet lớp.

## Cách đo khi có XML

1. Lưu riêng 6 XML v0 và 6 XML v1. Mỗi vòng có ba cặp annotator trên mỗi clip. Giữ nguyên cặp, clip và tập frame khi đo lại. Nếu phải đo tay, dùng frame XML `0, 5, 10, 14, 19` ở mỗi clip.
2. Chạy `code/measure.py compare` cho từng cặp, lưu TP, FP, FN để tổng hợp micro F1 theo lớp. Đối chiếu màu và trạng thái track với video trước khi kết luận flicker hay ID switch.
3. Ba tình huống ưu tiên khi đã có kết quả là phản quang và bộ đếm `c01/011`, thời điểm đầu đèn ở trái ra khỏi ảnh `c01/013–014`, và vạch phải lộ sau xe buýt `c02/016–020`. Chọn ba bất đồng thấp nhất sau khi có số đo.
