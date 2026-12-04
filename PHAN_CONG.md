# Phân công Day 20 · Nhóm 5 người

**Trưởng nhóm: `quangts2531`.** Nhóm làm từ **09:30 đến 13:00**, thu thập 10 video giao thông Việt Nam và lấy mỗi video một đoạn **4 giây ở 5 fps**. Mục tiêu là **10 clip, 200 frame**, trong đó 2 clip dùng để đo đồng thuận.

## 1. Dữ liệu hiện có và hai clip chung

Thư mục `frames/` hiện có đủ `c01`–`c10`, mỗi clip **20 JPG kích thước 1280 × 720**, đánh số `001`–`020` theo mẫu `day20_cXX_NNN.jpg`. Kiểm tra từng clip không thấy file trùng byte. Các mô tả cảnh dưới đây dựa trên frame `001`, `007`, `014` và `020` của từng clip.

- **Clip chung `c01`** là giao lộ đêm, có đèn tín hiệu, đèn pha và phản quang trên mặt đường. Dùng để so cách đặt box quanh đèn và ghi thuộc tính màu khi nhìn rõ. Xem kỹ `001`, `014`, `020`.
- **Clip chung `c02`** là đường đô thị có xe buýt và ô tô che vạch làn. Dùng để kiểm cách giữ ID và nối lại vạch khi phần bị che hiện ra. So kỹ `014` với `020`.
- **Ba annotator làm `c01` và `c02` độc lập**, đúng hai dòng `overlap=yes` trong [`sources.csv`](sources.csv). Tổng cộng có 6 task CVAT cho hai clip chung. Mỗi clip còn lại giao một người. Dùng ID thư mục hiện có.
- **Nguồn đã kiểm cho 10 clip.** Các link YouTube trong [`sources.csv`](sources.csv) đã được đối chiếu với ID video, tiêu đề, tên kênh, metadata giấy phép **CC BY** và thời lượng video gốc. Data lead dùng bảng này để bàn giao bộ hiện có. Nếu thay clip, ghi nguồn, giấy phép hoặc sự đồng ý và mốc cắt vào CSV rồi mới tải frame mới lên CVAT.

## 2. Phân công và trọng tâm gán nhãn từng clip

| Thành viên | Vai và trách nhiệm chính ở vòng 1 | Clip chung | Clip riêng | Nhiệm vụ vòng 2 |
|---|---|---|---|---|
| **`quangts2531`** | **Trưởng nhóm kiêm Guideline owner.** Chốt phân công và bộ 5 lớp, giữ guideline v0/v1, điều phối phân tích ca khó và gửi form. | Điều phối, giữ các bản độc lập | `c10` | Chuyển sang hỗ trợ sửa track và đóng gói bằng chứng. Tổng hợp quyết định, slide và gói nộp. |
| **`rifujin123`** | **Annotator 1 kiêm Data lead.** Bàn giao bảng nguồn, frame và contact sheet. Kiểm cấu hình của 5 project. | `c01`, `c02` | `c03`, `c04` | Làm Reviewer vòng 2. Chốt hai bản team-gold sau khi lưu riêng kết quả v1 và điều phối QC. |
| **`lamtrunghieu03`** | **Annotator 2 phụ trách pre-label.** Chạy model thử trên `c06`, ghi số track giữ/sửa/xóa/bỏ sót và lỗi model. | `c01`, `c02` | `c05`, `c06` | Kiểm lỗi theo thời gian trên mẫu QC, tập trung vào ID, flicker và hình học bị giật. |
| **`nguyenminhduc221202-ops`** | **Annotator 3 phụ trách đồng thuận.** Gom export độc lập từ `c01`, `c02`, tính đồng thuận v0 và chọn ba điểm cần xử lý. | `c01`, `c02` | `c07`, `c08` | Kiểm chéo clip riêng, rà nguồn và quyền riêng tư. Đo lại v1 trên cùng cặp annotator và cùng clip. |
| **`truonggiangbg00-ctrl` (Derr)** | **Reviewer.** Kiểm chéo clip riêng, ghi mã lỗi và chuẩn bị danh sách mẫu QA. | Xem sau khi khóa bản độc lập | `c09` | Tiếp quản guideline/changelog và đối chiếu các track cần sửa với đề xuất đã được duyệt. |

| Clip riêng | Cảnh đã xem | Việc cần chú ý khi gán |
|---|---|---|
| `c03` · `rifujin123` | Giao lộ ban ngày, vạch sơn mờ và xe máy đi qua vùng vạch. | Kiểm polygon `crosswalk` ở `001`, `007`, `014`. Phân biệt vạch qua đường, vạch làn và vạch dừng khi quan sát được. |
| `c04` · `rifujin123` | Đường hẹp ban ngày, nhiều cây, không thấy vạch trong mẫu. | Ưu tiên ranh vùng xe chạy được nếu nhóm chọn lớp này. Dùng mép mặt đường khi thấy rõ, tránh suy đoán mép qua bụi cây. |
| `c05` · `lamtrunghieu03` | Hẻm ban đêm, có gương/tay lái và chữ chèn góc dưới. | So với `c04` để kiểm cách vẽ vùng xe chạy khi thiếu sáng. Loại phần xe quay, gương và chữ chèn khỏi vùng gán. |
| `c06` · `lamtrunghieu03` | Đường nhiều làn dẫn tới giao lộ, vạch rõ và có đèn ở xa. | Dùng làm clip thử pre-label. Xem `007`, `014`, `020` để kiểm model có giữ đúng vạch khi phối cảnh thay đổi và có bỏ sót đèn nhỏ hay không. |
| `c07` · `nguyenminhduc221202-ops` | Đường rộng ban ngày, nhiều vạch đứt nét dễ quan sát. | Dùng làm ví dụ cho quy tắc gán vạch làn. Giữ ID đúng vạch khi xe di chuyển và phối cảnh thay đổi. |
| `c08` · `nguyenminhduc221202-ops` | Cao tốc ban ngày, biển chỉ hướng và vùng sơn gạch chéo ở nhánh rẽ. | Kiểm nhóm biển nếu đọc được. Xem `007` và `014` để phân biệt vạch làn với vùng gạch chéo khi xác định vùng xe chạy. |
| `c09` · `truonggiangbg00-ctrl` | Cao tốc đêm, có biển chỉ hướng, mũi tên mặt đường và dòng tọa độ ở dưới. | Kiểm đèn lóa và biển nhỏ theo guideline. Nếu mũi tên nằm ngoài 4–5 lớp đã chọn thì để ngoài phạm vi. Che tọa độ trước khi đưa frame vào slide hoặc form. |
| `c10` · `quangts2531` | Đường đô thị có dải phân cách, biển bên phải hiện rõ ở khoảng `014`. | Kiểm box và thuộc tính nhóm biển khi đủ rõ. Dùng clip làm ví dụ để thống nhất mép vùng xe chạy và cách xử lý bảng hiệu ngoài phạm vi. |

Các mục trong bảng là trọng tâm kiểm tra. Cả nhóm gán theo [`guideline_v0.md`](guideline_v0.md) và nạp cùng [`cvat_labels.json`](cvat_labels.json) vào 5 project. Hai file thống nhất 5 lớp `lane`, `drivable`, `traffic_light`, `traffic_sign` và `crosswalk`.

Nếu lúc **10:05** chỉ có 8–9 clip hợp lệ, ưu tiên giữ `c01`, `c02` và ghi số clip thực tế vào memo. Nếu phải thay clip chung, trưởng nhóm chọn clip đã xác minh và cập nhật bảng phân công cùng cột `overlap` trước khi tạo task. Dưới 8 clip thì dùng gói dự phòng của coach.

## 3. Tạo task và gán nhãn trên CVAT

### A. Mỗi người tạo project CVAT riêng và nạp bộ nhãn chung

1. `quangts2531` xác nhận bộ nhãn chung trước khi gán. [`cvat_labels.json`](cvat_labels.json) là file để nạp vào CVAT, còn [`guideline_v0.md`](guideline_v0.md) hướng dẫn cách gán các nhãn và thuộc tính tương ứng. Nếu Road v2.0 yêu cầu mã khác, cập nhật cả hai file trước khi cả 5 người nạp cùng bản.
2. Mỗi người đăng nhập **CVAT của lớp**, chọn workspace hoặc organization được lớp chỉ định, vào **Projects → + → Create New Project** và đặt tên theo bảng. Trong **Labels → Raw**, dán toàn bộ JSON, từ dấu `[` đến dấu `]`. Bấm **Done → Submit & Open**. [Tài liệu tạo project](https://docs.cvat.ai/docs/workspace/projects/) · [Tài liệu Raw labels](https://docs.cvat.ai/docs/workspace/tasks-page/#editing-labels-in-raw-format)
3. Kiểm đủ 5 nhãn và đúng shape. Kiểm `traffic_light.color` có **Mutable** để màu có thể đổi theo frame. Gửi Data lead link project để đối chiếu cấu hình. Dùng JSON cho project mới. Với project đã có nhãn và annotation, trao đổi với Data lead trước khi thay JSON vì mất ID nhãn có thể làm mất annotation. [Lưu ý về ID trong Raw labels](https://docs.cvat.ai/docs/workspace/tasks-page/#editing-labels-in-raw-format)

| Thành viên | Project CVAT tự tạo | Task cho clip chung | Task cho clip riêng |
|---|---|---|---|
| `rifujin123` | `day20_ann1` | `day20_c01_ann1`, `day20_c02_ann1` | `day20_c03_ann1`, `day20_c04_ann1` |
| `lamtrunghieu03` | `day20_ann2` | `day20_c01_ann2`, `day20_c02_ann2` | `day20_c05_ann2`, `day20_c06_ann2` |
| `nguyenminhduc221202-ops` | `day20_ann3` | `day20_c01_ann3`, `day20_c02_ann3` | `day20_c07_ann3`, `day20_c08_ann3` |
| `truonggiangbg00-ctrl` | `day20_reviewer` | — | `day20_c09_reviewer` |
| `quangts2531` | `day20_lead` | — | `day20_c10_lead` |

### B. Mỗi người tạo task trong project của mình

1. Sau khi Data lead xác nhận nguồn hợp lệ, vào **Tasks → + → Create new task**. Điền tên bên trên và chọn **Projects** đúng project của mình. Task sẽ kế thừa bộ nhãn của project.
2. Trong **Select files → My computer**, mở đúng `frames/cXX/`, chọn đủ **20 JPG** từ `001` đến `020`. Ví dụ `day20_c01_ann1` dùng `frames/c01/`. Nếu bản clone còn thiếu thư mục clip, lấy bộ frame đó từ Drive nhóm do Data lead bàn giao. Trong **Advanced configuration**, chọn **Lexicographical**, **Frame step = 1** và để **Segment size** trống hoặc đặt 20.
3. Bấm **Submit & Open**. Mở **Jobs**, kiểm một job có đủ 20 frame, thứ tự ảnh ngày/đêm đúng với clip được giao và thử một Track để xem nội suy. Dùng **Submit & Continue** nếu muốn tạo các task liên tiếp. Tổng cộng **14 task vòng 1**, trong đó 6 task clip chung làm độc lập. [Tài liệu cấu hình task](https://docs.cvat.ai/docs/workspace/tasks-page/)

Nếu task JPG không hiện **Track** hoặc không xuất được định dạng video, Data lead dùng FFmpeg ghép 20 JPG thành MP4 rồi mỗi người dùng MP4 để tạo task tương ứng. Ví dụ chạy tại gốc repo cho `c01`:

```powershell
ffmpeg -framerate 5 -start_number 1 -i 'frames/c01/day20_c01_%03d.jpg' -frames:v 20 -c:v libx264 -pix_fmt yuv420p 'raw/day20_c01_cvat.mp4'
```

Áp dụng cùng một loại đầu vào cho cả ba bản của clip chung. Với task video, giữ **Frame step = 1** và kiểm đủ 20 frame. Đối chiếu số frame trong CVAT với tên ảnh khi ghi ca khó. Nếu CVAT đánh số từ 0 thì frame 0 là ảnh `001`, frame 19 là ảnh `020`.

### C. Mở job và gán nhãn

1. Mở job trong task của mình. Nhóm gán thử 3 frame và chốt các quy tắc chi tiết trong Task 1. Khi vào vòng 1, annotator làm hai clip chung trước và giữ bản làm độc lập đến Task 5. Với clip thử `c06`, lưu một export trước khi sửa pre-label để đối chiếu sau.
2. Tại frame đầu tiên thấy đối tượng, chọn công cụ ở thanh bên, chọn đúng **Label** rồi chọn **Track**. Dùng **Rectangle** cho đèn và biển, **Polyline** cho vạch làn, và **Polygon** cho vùng xe chạy được hoặc vạch qua đường theo guideline đã chốt.
3. Tua đến frame mà vị trí, hình dạng, mức che hoặc thuộc tính thay đổi. Chỉnh cùng track để tạo keyframe, rồi rà các frame nội suy ở giữa. Dùng trạng thái **Occluded** khi đối tượng bị che một phần và còn nhận diện được. Dùng **Outside** ở frame đầu tiên đối tượng ra khỏi ảnh hoặc biến mất hoàn toàn. Khi đối tượng xuất hiện lại và chắc chắn là cùng một vật, tiếp tục track cũ.
4. Ở panel **Objects**, chỉnh thuộc tính đúng frame thay đổi. Với `c01`, đặt box quanh cụm đèn, giữ nguyên ID khi màu đổi thật và chỉ đổi `color` tại frame đổi. Với `c02`, rà vạch trước và sau khi xe buýt che để kiểm track không tự nối nhầm sang vạch khác. Bấm **Save** và rà đủ 20 frame trước khi bàn giao. [Tài liệu Track mode](https://docs.cvat.ai/docs/manual/basics/track-mode-basics/) · [Track mode cho polygon](https://docs.cvat.ai/docs/manual/advanced/annotation-with-polygons/track-mode-with-polygons/)

### D. Xuất XML để đo đồng thuận và QA

1. Từ trang task, chọn **Actions → Export task dataset → CVAT for video 1.1**. Xuất chỉ annotation, để **Save images** tắt nếu tùy chọn này hiện. Tải ZIP và lấy `annotations.xml` bên trong.
2. Đổi tên XML theo tên task. Ví dụ vòng 1 lưu `cvat_export/v0/day20_c01_ann1.xml`, vòng 2 lưu `cvat_export/v1/day20_c01_ann1.xml`. Mở thử một XML có nhãn để kiểm có thẻ `<track>` trước khi xuất cả lô.
3. Bàn giao cho `nguyenminhduc221202-ops` đúng **6 XML clip chung mỗi vòng**. Reviewer giữ hai bản chuẩn riêng là `day20_c01_team_gold.xml` và `day20_c02_team_gold.xml`. Đặt file thực hành trên Drive nhóm. [Tài liệu xuất dữ liệu](https://docs.cvat.ai/docs/dataset_management/export-datasets/) · [Cấu trúc XML CVAT 1.1](https://docs.cvat.ai/docs/dataset_management/formats/format-cvat/)

## 4. Đầu việc và tiêu chí bàn giao

### `quangts2531` — Điều phối, guideline và nộp bài

- **Trước buổi:** Điền link CVAT, Drive, Sheet đồng thuận và Google Form vào một bản Drive của file này. Kiểm cả nhóm mở được. Chốt mã nhóm dùng trong tên file.
- **10:20:** Chốt quy tắc v0 theo bộ 5 lớp đã khai báo trong JSON. Giữ `guideline_v0.md` khớp với kiểu hình và thuộc tính đang dùng trong CVAT. Ghi ít nhất 3 ca sau khi gán thử 3 frame.
- **11:50:** Điều phối xử lý 3 điểm bất đồng từ báo cáo v0. Chốt log ít nhất **5 ca** và gửi ít nhất **3 form** có clip/frame, quy tắc cũ, quy tắc đề xuất và ảnh hưởng lên nhãn đã gán. Bàn giao cho Derr danh sách mã form và phản hồi của coach.
- **12:10:** Chốt quyết định và lý do trong memo cùng Reviewer.
- **12:20:** Chốt `present.pdf` gồm 5 slide. Dùng số liệu do Data lead, người phụ trách pre-label, người đo đồng thuận và Reviewer bàn giao.
- **12:50:** Kiểm đủ file trên Drive và điều phối nộp bài.

### `rifujin123` — Dữ liệu, CVAT và team-gold

- **Trước buổi:** Kiểm quyền tạo project/task CVAT. Kiểm nguồn và đối chiếu mốc cắt các frame hiện có với video gốc. Chỉ cần cắt lại clip bị thay hoặc sai quy cách.
- **10:05:** Bàn giao `sources.csv`, `frames/`, `contact_sheet.jpg` và danh sách link 5 project. Kiểm đủ 14 task mọi người tự tạo, trong đó có 6 task của `c01`, `c02`.
- **11:05:** Xuất bản v0 cho `c01`, `c02` (clip chung) và `c03`, `c04` (clip riêng). Gửi ID hai task chung và file XML cho người đo đồng thuận.
- **12:10:** Nhận guideline v1 từ Derr và báo cáo đồng thuận từ `nguyenminhduc221202-ops`. Chốt **hai file team-gold** và **mẫu ≥60 nhãn** từ clip riêng. Bàn giao `qc2_sheet.csv`, số lỗi và quyết định đề xuất cho trưởng nhóm.

### `lamtrunghieu03` — Pre-label và QC theo thời gian

- **10:35:** Thử model trên `c06`. Cùng Data lead nhập và chuẩn bị bản trước/sau khi sửa trong CVAT. Kiểm 10 track đầu, ghi số và tỉ lệ giữ/sửa/xóa, số đối tượng bỏ sót, ID switch trước khi sửa và 3 ví dụ có clip/frame. Bàn giao `prelabel_report.md`.
- Nếu model không chạy, thử model nhẹ hơn hoặc gán tay clip thử. Ghi cách làm thực tế vào báo cáo.
- **11:05:** Xuất bản v0 cho `c01`, `c02`, `c05` và `c06`. Gửi 2 XML clip chung cho người đo đồng thuận.
- **12:10:** Đối chiếu video để xác nhận mã QCV-21 đến QCV-23 trên phần mẫu được giao. Ghi ca có mã lỗi, clip, frame và track vào bảng QC.

### `nguyenminhduc221202-ops` — Đồng thuận và kiểm nguồn

- **11:05:** Xuất bản v0 cho `c01`, `c02`, `c07` và `c08`. Nhận đủ **6 XML v0** của 3 annotator cho 2 clip chung.
- **11:20:** Bàn giao `iaa_report.md` phần v0 và điền Sheet lớp. Báo F1 theo lớp, độ lệch polyline, kappa, ID switch và flicker. Nếu tính tay, lấy **5 frame cách đều mỗi clip**, tổng 10 frame. Gửi trưởng nhóm 3 chỗ đồng thuận thấp nhất có clip/frame.
- **12:10:** Đo lại v1 trên cùng cặp annotator, cùng clip và cùng cách lấy mẫu. Bàn giao bảng v0 → v1. Kiểm các mục QCD-25 đến QCD-27 trên `sources.csv`, `frames/` và ảnh minh họa định đưa ra khỏi Drive nhóm. Gửi kết quả cho Reviewer.

### `truonggiangbg00-ctrl` (Derr) — Kiểm chéo và kiểm soát guideline

- **Trước 10:05:** Gửi Data lead danh sách clip đã tìm và thông tin nguồn tương ứng. Với clip tự quay hoặc dashcam được cho phép, ghi người cung cấp, ngày/nơi quay nếu biết và sự đồng ý. Với clip Creative Commons, gửi URL, giấy phép và mốc bắt đầu đoạn cắt.
- **11:05:** Hoàn tất `c09`. Bắt đầu kiểm chéo clip riêng của người khác và ghi mã lỗi, mức độ, clip/frame/track. Chuẩn bị mẫu ≥60 nhãn từ clip riêng cho Task 6.
- **11:50:** Nhận phản hồi của coach từ trưởng nhóm. Cập nhật `guideline_v1` và `changelog.md`. Mỗi thay đổi ghi mã form đã duyệt và lớp/track bị ảnh hưởng.
- **12:10:** Đưa danh sách track cần sửa cho các annotator và Reviewer vòng 2 ngay đầu Task 6. Kiểm các bản sửa có căn cứ từ guideline v1. Hỗ trợ QCV-24 về thời điểm bắt đầu/kết thúc track và trạng thái `occluded`.

## 5. Mốc bàn giao cả nhóm

| Giờ | Việc cả nhóm cần chốt | Người nhận |
|---|---|---|
| **09:30** | Mỗi người mang ít nhất 2 video hoặc 2 link CC hợp lệ, kèm nguồn và giấy phép/sự đồng ý. | Data lead |
| **10:05** | Chốt nguồn, clip chung và bảng chia clip. Mỗi người tải frame đã xác minh vào task trên project của mình. | Coach và cả nhóm |
| **11:05** | Lưu riêng các bản v0. Các annotator giữ kết quả độc lập đến lúc phân tích ở Task 5. | Người đo đồng thuận |
| **11:20** | Có bảng đồng thuận v0 và 3 ca để thảo luận sau giờ nghỉ. | Trưởng nhóm |
| **11:50** | Chốt thay đổi được duyệt, đổi vai. Mỗi annotator sửa phần ảnh hưởng trên bản riêng, lưu v1 trước khi hợp nhất thành team-gold. | Derr, người đo đồng thuận và Reviewer vòng 2 |
| **12:10** | Có số liệu đồng thuận v0/v1, team-gold, QA mẫu và kết quả kiểm dữ liệu. | Trưởng nhóm |
| **12:20** | Slide 5 trang, ảnh đã làm mờ mặt người, biển số và che GPS. | Người trình bày |
| **12:50** | Nộp gói trên Drive. Mỗi người làm exit ticket và retro. | Cả nhóm |

## 6. Checklist gói nộp

- [ ] Nguồn và frame: `sources.csv`, `contact_sheet.jpg`, `frames/`.
- [ ] Quy tắc và thay đổi: `guideline_v0.pdf`, `guideline_v1.pdf`, `changelog.md`.
- [ ] Nhãn: `cvat_export/`, các bản riêng cho hai clip chung và hai bản team-gold.
- [ ] Số liệu và ca khó: `prelabel_report.md`, `iaa_report.md`, `edge_cases.csv` và mã form.
- [ ] QA và trình bày: `qc2_sheet.csv`, `decision.md`, `present.pdf`, `code/`.

Áp dụng [ngưỡng Release / Hold / Rework và mã QC](docs/huong-dan-buoi-lab.md#quyết-định-bàn-giao). Lưu gói thực hành và các link nội bộ trên Drive của nhóm.
