# Lịch buổi lab, đồng thuận và QC

[Về README và phần phân công](../README.md)

## Lịch 09:30–13:00

| Giờ | Việc chính | Đầu ra |
|---|---|---|
| 09:30–09:40 | Chốt vai, kiểm các video mang theo, thống nhất quy tắc an toàn và quyền riêng tư. | Bảng phân công và danh sách nguồn. |
| 09:40–10:05 | Task 0 · Lọc 10 video, cắt frame, chọn 2 clip chung và tạo task CVAT. | `sources.csv`, `frames/`, contact sheet. Coach kiểm lúc 10:05. |
| 10:05–10:20 | Task 1 · Chọn 4–5 lớp theo Road v2.0, ghi lý do và gán thử 3 frame. Chỉ gán phần tử đường. Đánh dấu phần tử bị che là `occluded` khi phù hợp. | Guideline v0 một trang và ít nhất 3 ca còn chưa rõ. |
| 10:20–10:35 | Task 2 · Dùng model tự chọn trên 1 clip 20 frame. Kiểm 10 track đầu, ghi giữ/sửa/xóa, các đối tượng bỏ sót và ID switch trước khi sửa. | Báo cáo pre-label, gồm 3 chỗ model bỏ sót và lý do dùng hoặc bỏ bản gán sẵn. Nếu model không chạy, thử bản nhẹ hơn hoặc gán tay clip thử và ghi rõ. |
| 10:35–11:05 | Task 3 · Gán độc lập 2 clip chung, rồi làm clip riêng. Dùng keyframe và nội suy. | CVAT XML từng người và danh sách track đã sửa. |
| 11:05–11:20 | Task 4 · Đo đồng thuận v0 trên 2 clip chung và điền Sheet lớp. | Báo cáo v0 và 3 chỗ có đồng thuận thấp. |
| 11:20–11:30 | Nghỉ. | |
| 11:30–11:50 | Task 5 · Xử lý bất đồng và gửi đề xuất cho coach. | Ít nhất 5 edge case, 3 form và guideline v1 kèm changelog. |
| 11:50–12:10 | Task 6 · Đổi vai, sửa theo v1, đo lại trên cùng 2 clip, chốt team-gold và kiểm mẫu. | Kết quả v0 → v1, 2 bản team-gold, Phiếu QC 2 và memo. |
| 12:10–12:20 | Task 7 · Điền 5 slide. | `present.pdf`. |
| 12:20–12:50 | Trình bày tối đa 6 suất, mỗi suất 4 phút trình bày và 1 phút hỏi đáp. | Nhóm không trình bày vẫn nộp slide. |
| 12:50–13:00 | Nộp bài trên Drive. Mỗi người làm exit ticket và retro. | Gói nộp của nhóm và form cuối buổi. |

Lúc 10:05, nhóm có 8–9 clip hợp lệ được làm tiếp với 2 clip chung và ghi số clip thực tế trong memo. Nhóm có dưới 8 clip dùng gói dự phòng và mục thu thập tối đa 3/10 điểm. Nếu Task 3 trễ quá 5 phút, giảm clip riêng và giữ cả 2 clip chung, Task 4 và Task 5.

## Đo đồng thuận và duyệt thay đổi

- So cùng 2 clip chung trước và sau khi sửa guideline. Nếu tính tay, lấy 10 frame cách đều, 5 frame mỗi clip. Ghi F1 theo lớp với IoU ≥ 0,5 cho box/polygon, độ lệch polyline, Cohen’s kappa cho thuộc tính, ID switch và flicker.
- Phân loại từng bất đồng là **A** người gán sai, **B** quy tắc mơ hồ, **C** frame quá khó để gán hoặc **D** lỗi dữ liệu như chói, chữ in, kính bẩn, frame trùng. Loại B/C có thể dẫn đến sửa guideline. Loại D ghi vào `note` trong `sources.csv` và ghi vùng không gán nếu áp dụng.
- Mỗi đề xuất qua Google Form cần nhóm và người đề xuất, clip + frame làm bằng chứng, quy tắc hiện hành, vấn đề hoặc hai cách hiểu, quy tắc mới có thể kiểm tra và ảnh hưởng đến lớp/track đã gán. Làm mờ biển số và mặt người, che GPS trong ảnh minh họa.
- Coach ghi **Approve**, **Reject** hoặc **Need info**. Guideline owner ghi ID form đã duyệt vào `changelog.md` và cập nhật v1. Ca được duyệt vào Edge Case Registry của lớp. Rubric yêu cầu ít nhất một đề xuất được duyệt.

## Phiếu QC 2

Dùng bộ mã QC1/QC2 của lớp cho lỗi nhãn. Lấy mẫu **ít nhất 60 nhãn từ clip riêng**, đối chiếu 2 clip chung với team-gold và kiểm các mục QCD trên toàn bộ `sources.csv` và `frames/`.

| Mã | Kiểm tra | Mức |
|---|---|---|
| QCV-21 | Một vật giữ cùng ID suốt clip, mỗi ID ứng với một vật. | Chính |
| QCV-22 | Thuộc tính chỉ đổi khi vật thay đổi thật. | Chính |
| QCV-23 | Polyline hoặc polygon không nhảy quá 10 px giữa hai frame liền nhau nếu chuyển động xe không giải thích được. | Nhẹ |
| QCV-24 | Track vào/ra đúng lúc và có đánh dấu `occluded` khi bị che. | Chính |
| QCD-25 | Mỗi clip có nguồn hợp lệ và giấy phép hoặc sự đồng ý. | Nặng. Thiếu thông tin nguồn thì Hold. Nguồn không được phép thì loại clip. |
| QCD-26 | Ảnh đưa vào slide, form, bảng chung đã làm mờ mặt người, biển số và che GPS. | Chính |
| QCD-27 | Mỗi clip có đúng 20 frame rộng 1280 px, tên đúng mẫu, theo thứ tự và không trùng frame. | Nhẹ |

## Quyết định bàn giao

1. Kiểm dưới 60 nhãn thì lấy thêm mẫu.
2. Có ít nhất một lỗi nặng thì **Rework**. Riêng QCD-25 do thiếu thông tin nguồn thì **Hold** để bổ sung. Clip có nguồn không được phép phải loại.
3. Lỗi chính vượt 5% số nhãn kiểm thì **Rework**.
4. Còn ca mơ hồ chờ coach duyệt thì **Hold**.
5. Qua các điều kiện trên thì **Release**. Ghi số liệu, lý do và rủi ro còn lại trong `decision.md`.

## Điểm cơ bản

| Tiêu chí | Điểm |
|---|---:|
| Thu thập dữ liệu | 10 |
| Guideline v0/v1 và changelog | 10 |
| Đo đồng thuận v0/v1 | 12 |
| Edge case và form | 13 |
| QC và quyết định bàn giao | 13 |
| Chất lượng nhãn | 22 |
| Slide | 10 |
| Exit ticket và retro | 10 |
| **Tổng** | **100** |

Chất lượng nhãn gồm 13 điểm từ F1 so với team-gold (0,50 → 0 điểm, 0,85 → 13 điểm, tính theo tỉ lệ ở giữa) và 9 điểm nếu lỗi chính trong mẫu ≤5%. Trình bày có thể cộng tối đa 10 điểm. Kết luận thiếu số liệu bị trừ 5 điểm mỗi kết luận, tối đa 10 điểm. Sửa guideline ngoài form bị trừ 5 điểm. Nếu có clip được quay bởi người đang lái xe, loại clip và mục thu thập được 0/10.
