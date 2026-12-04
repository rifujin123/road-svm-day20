# Phân công Day 20 · Nhóm 5 người

**Trưởng nhóm: `quangts2531`.** Nhóm làm từ **09:30 đến 13:00**, thu thập 10 video giao thông Việt Nam và lấy mỗi video một đoạn **4 giây ở 5 fps**. Mục tiêu là **10 clip, 200 frame**, trong đó 2 clip dùng để đo đồng thuận.

Nhóm gồm chủ repo `rifujin123` và bốn tài khoản trong ảnh GitHub Manage access. Tại thời điểm chụp ảnh, `lamtrunghieu03` và `quangts2531` còn chờ chấp nhận lời mời GitHub. Hai bạn xác nhận lời mời trước khi cần thao tác trên repo. Việc gán nhãn và bàn giao dùng quyền CVAT và Drive của lớp.

## 1. Ai làm gì và nhận clip nào

Mã clip dưới đây là cách chia đề xuất. Khi chọn dữ liệu tại Task 0, đặt **`c01`** cho giao lộ có đèn và **`c02`** cho đoạn vạch mờ hoặc bị xe máy che nhiều. Ba annotator tạo **mỗi người một bản riêng** cho cả hai clip này. Các mã `c03`–`c10` được giao đúng một người mỗi clip.

| Thành viên | Vai và trách nhiệm chính ở vòng 1 | Clip chung | Clip riêng | Nhiệm vụ vòng 2 |
|---|---|---|---|---|
| **`quangts2531`** | **Trưởng nhóm kiêm Guideline owner.** Chốt phân công, chọn 4–5 lớp với nhóm, giữ guideline v0/v1, điều phối phân tích ca khó và gửi form. | Điều phối, giữ các bản độc lập | `c10` | Chuyển sang hỗ trợ sửa track và đóng gói bằng chứng. Tổng hợp quyết định, slide và gói nộp. |
| **`rifujin123`** | **Annotator 1 kiêm Data lead.** Gom nguồn, đặt tên video, cắt frame, tạo contact sheet, kiểm quy cách và tạo task CVAT. | `c01`, `c02` | `c03`, `c04` | Làm Reviewer vòng 2. Chốt hai bản team-gold sau khi lưu riêng kết quả v1 và điều phối QC. |
| **`lamtrunghieu03`** | **Annotator 2 phụ trách pre-label.** Chạy model thử, ghi số track giữ/sửa/xóa/bỏ sót và các lỗi model trên cảnh Việt Nam. | `c01`, `c02` | `c05`, `c06` | Kiểm lỗi theo thời gian trên mẫu QC, tập trung vào ID, flicker và hình học bị giật. |
| **`nguyenminhduc221202-ops`** | **Annotator 3 phụ trách đồng thuận.** Gom bản export độc lập, tính đồng thuận v0 trên hai clip chung và chọn ba điểm cần xử lý. | `c01`, `c02` | `c07`, `c08` | Kiểm chéo clip riêng, rà nguồn và quyền riêng tư. Đo lại v1 trên cùng cặp annotator và cùng clip để so sánh. |
| **`truonggiangbg00-ctrl` (Derr)** | **Reviewer.** Kiểm chéo clip riêng, ghi mã lỗi và chuẩn bị danh sách mẫu QA. | Xem sau khi khóa bản độc lập | `c09` | Tiếp quản guideline/changelog và đối chiếu các track cần sửa với đề xuất đã được duyệt. |

Nếu lúc **10:05** chỉ có 8–9 clip hợp lệ, giữ `c01`, `c02` và để trưởng nhóm cập nhật các cặp người–clip còn lại. Ghi số clip thực tế vào memo. Dưới 8 clip thì dùng gói dự phòng của coach.

## 2. Đầu việc và tiêu chí bàn giao

### `quangts2531` — Điều phối, guideline và nộp bài

- **Trước buổi:** Điền link CVAT, Drive, Sheet đồng thuận và Google Form vào một bản Drive của file này. Kiểm cả nhóm mở được. Chốt mã nhóm dùng trong tên file.
- **10:20:** Chốt `guideline_v0` một trang. Ghi lý do chọn 4–5 lớp, thuộc tính bắt buộc, quy tắc giữ ID, che khuất, mở/kết thúc track, đổi thuộc tính và vùng không gán. Ghi ít nhất 3 ca sau khi gán thử 3 frame.
- **11:50:** Điều phối xử lý 3 điểm bất đồng từ báo cáo v0. Chốt log ít nhất **5 ca** và gửi ít nhất **3 form** có clip/frame, quy tắc cũ, quy tắc đề xuất và ảnh hưởng lên nhãn đã gán. Bàn giao cho Derr danh sách mã form và phản hồi của coach.
- **12:10:** Chốt quyết định và lý do trong memo cùng Reviewer.
- **12:20:** Chốt `present.pdf` gồm 5 slide. Dùng số liệu do Data lead, người phụ trách pre-label, người đo đồng thuận và Reviewer bàn giao.
- **12:50:** Kiểm đủ file trên Drive và điều phối nộp bài.

### `rifujin123` — Dữ liệu, CVAT và team-gold

- **Trước buổi:** Kiểm Python, FFmpeg và quyền tạo task CVAT. Cắt thử một clip để xác nhận 20 JPG đúng thứ tự, rộng 1280 px.
- **10:05:** Bàn giao `sources.csv`, `frames/`, `contact_sheet.jpg` và task CVAT. Kiểm 4 nhóm cảnh, nguồn hợp lệ, 2 clip chung và tên file. Với 3 annotator, 2 clip chung cần **6 task độc lập**.
- **11:05:** Xuất bản v0 cho `c01`–`c04`. Gửi ID hai task chung và file XML cho người đo đồng thuận.
- **12:10:** Nhận guideline v1 từ Derr và báo cáo đồng thuận từ `nguyenminhduc221202-ops`. Chốt **hai file team-gold** và **mẫu ≥60 nhãn** từ clip riêng. Bàn giao `qc2_sheet.csv`, số lỗi và quyết định đề xuất cho trưởng nhóm.

### `lamtrunghieu03` — Pre-label và QC theo thời gian

- **10:35:** Thử model trên một clip riêng, ưu tiên clip có giao lộ. Cùng Data lead nhập và chuẩn bị bản trước/sau khi sửa trong CVAT. Kiểm 10 track đầu, ghi số và tỉ lệ giữ/sửa/xóa, số đối tượng bỏ sót, ID switch trước khi sửa và 3 ví dụ có clip/frame. Bàn giao `prelabel_report.md`.
- Nếu model không chạy, thử model nhẹ hơn hoặc gán tay clip thử. Ghi cách làm thực tế vào báo cáo.
- **11:05:** Xuất bản v0 cho `c01`, `c02`, `c05` và `c06`. Gửi 2 XML clip chung cho người đo đồng thuận.
- **12:10:** Đối chiếu video để xác nhận mã QCV-21 đến QCV-23 trên phần mẫu được giao. Ghi ca có mã lỗi, clip, frame và track vào bảng QC.

### `nguyenminhduc221202-ops` — Đồng thuận và kiểm nguồn

- **11:05:** Xuất bản v0 cho `c01`, `c02`, `c07` và `c08`. Nhận đủ **6 XML v0** của 3 annotator cho 2 clip chung.
- **11:20:** Bàn giao `iaa_report.md` phần v0 và điền Sheet lớp. Báo F1 theo lớp, độ lệch polyline, kappa, ID switch và flicker. Nếu tính tay, lấy **5 frame cách đều mỗi clip**, tổng 10 frame. Gửi trưởng nhóm 3 chỗ đồng thuận thấp nhất có clip/frame.
- **12:10:** Đo lại v1 trên cùng cặp annotator, cùng clip và cùng cách lấy mẫu. Bàn giao bảng v0 → v1. Kiểm các mục QCD-25 đến QCD-27 trên `sources.csv`, `frames/` và ảnh minh họa định đưa ra khỏi Drive nhóm. Gửi kết quả cho Reviewer.

### `truonggiangbg00-ctrl` (Derr) — Kiểm chéo và kiểm soát guideline

- **11:05:** Hoàn tất `c09`. Bắt đầu kiểm chéo clip riêng của người khác và ghi mã lỗi, mức độ, clip/frame/track. Chuẩn bị mẫu ≥60 nhãn từ clip riêng cho Task 6.
- **11:50:** Nhận phản hồi của coach từ trưởng nhóm. Cập nhật `guideline_v1` và `changelog.md`. Mỗi thay đổi ghi mã form đã duyệt và lớp/track bị ảnh hưởng.
- **12:10:** Đưa danh sách track cần sửa cho các annotator và Reviewer vòng 2 ngay đầu Task 6. Kiểm các bản sửa có căn cứ từ guideline v1. Hỗ trợ QCV-24 về thời điểm bắt đầu/kết thúc track và trạng thái `occluded`.

## 3. Mốc bàn giao cả nhóm

| Giờ | Việc cả nhóm cần chốt | Người nhận |
|---|---|---|
| **09:30** | Mỗi người mang ít nhất 2 video hoặc 2 link CC hợp lệ, kèm nguồn và giấy phép/sự đồng ý. | Data lead |
| **10:05** | Chốt nguồn, clip chung và bảng chia clip. | Coach và cả nhóm |
| **11:05** | Lưu riêng các bản v0. Các annotator giữ kết quả độc lập đến lúc phân tích ở Task 5. | Người đo đồng thuận |
| **11:20** | Có bảng đồng thuận v0 và 3 ca để thảo luận sau giờ nghỉ. | Trưởng nhóm |
| **11:50** | Chốt thay đổi được duyệt, đổi vai. Mỗi annotator sửa phần ảnh hưởng trên bản riêng, lưu v1 trước khi hợp nhất thành team-gold. | Derr, người đo đồng thuận và Reviewer vòng 2 |
| **12:10** | Có số liệu đồng thuận v0/v1, team-gold, QA mẫu và kết quả kiểm dữ liệu. | Trưởng nhóm |
| **12:20** | Slide 5 trang, ảnh đã làm mờ mặt người, biển số và che GPS. | Người trình bày |
| **12:50** | Nộp gói trên Drive. Mỗi người làm exit ticket và retro. | Cả nhóm |

## 4. Checklist gói nộp

- [ ] Nguồn và frame: `sources.csv`, `contact_sheet.jpg`, `frames/`.
- [ ] Quy tắc và thay đổi: `guideline_v0.pdf`, `guideline_v1.pdf`, `changelog.md`.
- [ ] Nhãn: `cvat_export/`, các bản riêng cho hai clip chung và hai bản team-gold.
- [ ] Số liệu và ca khó: `prelabel_report.md`, `iaa_report.md`, `edge_cases.csv` và mã form.
- [ ] QA và trình bày: `qc2_sheet.csv`, `decision.md`, `present.pdf`, `code/`.

Áp dụng [ngưỡng Release / Hold / Rework và mã QC](docs/huong-dan-buoi-lab.md#quyết-định-bàn-giao). Lưu gói thực hành và các link nội bộ trên Drive của nhóm.
