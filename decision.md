# Memo quyết định · HOLD

1. **Dữ liệu:** 10 clip, 200 JPEG (1280 × 720). Định dạng và thứ tự đạt kiểm tra. Cả 200 JPEG khớp byte khi cắt lại từ video cục bộ. Có 10 chỉ dấu CC BY trong bản lưu trang nguồn. `sources.csv` đánh dấu `c01` và `c02` là overlap.
2. **XML cục bộ:** 10 file gồm bản `c09` của phần Reviewer và 9 bản gán nháp đang chờ các thành viên rà. Tổng cộng 54 track trên 200 frame. Mẫu rà nội bộ 64 nhãn từ tám clip riêng có 4 mục hẹn kiểm lại. Tỷ lệ lỗi chính của nhóm chờ Reviewer duyệt mẫu và đối chiếu bản thành viên.
3. **Đồng thuận:** thiếu sáu XML độc lập mỗi vòng. Chưa có F1, kappa, ID switch, flicker v0 → v1 và team-gold.
4. **Quyết định tạm thời: HOLD.** Dữ liệu đạt kiểm tra kỹ thuật. Việc phát hành cần số liệu đồng thuận, phản hồi coach, các bản sửa và quyết định Reviewer.
5. **Rủi ro còn lại:** trường hợp che khuất trong `c02`, biên crosswalk ở `c03` và biên vùng chạy ở `c06`/`c08` cần xác nhận trong CVAT. Ba đề xuất đang ở dạng dự thảo, chưa có mã form.

## Phân công theo nhóm

| Thành viên | Công việc phụ trách | Clip chính theo phân công |
| --- | --- | --- |
| `quangts2531` | Trưởng nhóm, guideline v0, form, memo, slide | `c10` |
| `rifujin123` | Nguồn, frame, cấu hình CVAT, team-gold và QC vòng 2 | `c02`, `c04` |
| `lamtrunghieu03` | Pre-label c06 và QC theo thời gian | `c05`, `c06` |
| `nguyenminhduc221202-ops` | Đồng thuận v0/v1 và kiểm nguồn, quyền riêng tư | `c07`, `c08` |
| `truonggiangbg00-ctrl` | Reviewer, QC chéo, guideline v1 và changelog | `c09` |

## Kiểm kê bản cục bộ

| Clip | Track | Nhãn xuất hiện theo frame |
| --- | ---: | ---: |
| c01 | 5 | 86 |
| c02 | 4 | 54 |
| c03 | 6 | 60 |
| c04 | 1 | 20 |
| c05 | 2 | 28 |
| c06 | 8 | 143 |
| c07 | 4 | 75 |
| c08 | 8 | 148 |
| c09 | 12 | 223 |
| c10 | 4 | 72 |
