# Báo cáo Lab Day 20 · Gán nhãn video giao thông

**Ngày chốt dữ liệu báo cáo:** 05/12/2026 · **Trạng thái:** **HOLD — gói tiến độ đã tổng hợp, chưa đủ bằng chứng để tuyên bố hoàn tất rubric hoặc Release.**

**Nguồn trạng thái:** repository local trên nền `main` `6d1e32e`; các mục ngoài repo được nêu riêng, không giả định đã hoàn thành.

## 1. Tóm tắt

Nhóm có bộ dữ liệu 10 clip × 20 frame và annotation CVAT cho cả 10 clip ở thư mục `working`. Hai clip chung là c01/c03. Đã có kết quả đồng thuận v0, một số phép đo v1, QC 116 nhãn-frame, kiểm import/export CVAT, hai ứng viên team-gold và PDF trình bày 5 trang.

Điều kiện chưa đạt gồm: 30 dòng QC chưa có kết luận cuối; các phép đo v1 chưa đủ cặp/clip; hai team-gold chưa được Reviewer chốt; ba form mới là bản nháp, chưa có mã và phản hồi coach; guideline v1 chưa duyệt; QCD-25–27 và quyền riêng tư cần được xác nhận; exit ticket/retro là việc từng thành viên tự làm. Vì vậy quyết định theo memo là **HOLD**.

## 2. Thành viên và phân công

Tên dưới đây là người chịu trách nhiệm theo `PHAN_CONG.md`. Bảng này ghi vai trò và bằng chứng có trong repo, không khẳng định người đó đã tự thực hiện mọi thao tác. Rà soát, tổng hợp và kiểm chéo bổ sung trong lượt hoàn thiện có AI hỗ trợ; không tính AI là thành viên và không gán công việc AI thành thao tác của một người khi không có log xác nhận.

| Thành viên | Vai trò theo phân công | Bằng chứng / phạm vi |
| --- | --- | --- |
| `quangts2531` (Quang) | Trưởng nhóm, guideline owner, form/memo/slide | c10; điều phối; guideline v0; bản nháp v1; memo và slide |
| `rifujin123` (Khôi) | Data lead, ann1, Reviewer vòng 2 | Nguồn/frame; ann1 official c01–c04; c02/c04; QC và team-gold |
| `lamtrunghieu03` (Hiếu) | Ann2, pre-label, QC theo thời gian | c05/c06; model c06; XML ann2 và phép so pre-label |
| `nguyenminhduc221202-ops` (Đức) | Ann3, IAA, kiểm nguồn/quyền riêng tư | c07/c08; XML ann3; phép đo đồng thuận |
| `truonggiangbg00-ctrl` (Giang/Derr) | Reviewer, QC chéo, guideline v1/changelog | c09; bản reviewer; ứng viên team-gold; QC và changelog |

## 3. Dữ liệu và nhãn

- Có 10 nguồn video Creative Commons, 200 ảnh JPEG, 20 ảnh/clip, đúng 1280 × 720; c01 và c03 được đánh dấu overlap. `sources.csv`, contact sheet và `frames/` hiện có local.
- Kiểm cục bộ xác nhận đúng tên/thứ tự, số lượng, kích thước và không lặp byte trong từng clip. FFprobe không có trên PATH ở môi trường chạy lần cuối; kiểm tra độc lập trên ảnh vẫn đạt các mục tên/kích thước/số lượng. Bằng chứng kiểm trang nguồn và thời điểm xem nằm trong `ket_qua/kiem_tra_giay_phep.json`.
- Cả 10 trang nguồn hiển thị “Creative Commons – Ghi công” tại lần kiểm 05/12/2026. Đây là ảnh chụp trạng thái trang; cần ghi công, kiểm lại điều khoản bên thứ ba và giới hạn chia sẻ trước khi phát hành bộ ảnh.
- `cvat_export/working/` có 10 XML, tổng cộng 54 track, với manifest nguồn/hash. Nguồn working khác nhau theo clip: c01–c04 từ ann1 official, c05/c06 từ ann2 v0, c07/c08 từ ann3 v0, c09 từ reviewer v1, c10 từ draft. Do đó không gọi toàn bộ chúng là bản official.
- Đã thử nhập/xuất CVAT 1.1 cho 10 XML working/ứng viên; hình khớp trong ngưỡng 1 px và thuộc tính/trạng thái khớp theo công cụ. Đây là kiểm tương thích định dạng, không chứng minh nhãn đúng.

## 4. Pre-label c06

YOLO26n COCO chỉ hỗ trợ một phần lớp đèn và biển. Hai phép ghép được báo riêng vì dùng hai đích khác nhau:

| Đích so sánh | 10 track model đầu | Track phía đích không ghép | Giới hạn |
| --- | --- | --- | --- |
| Bản draft gán tay | 0 giống, 3 khác, 7 không ghép | 4 track draft trên toàn clip | Không tìm thấy `day20_c06_reviewed.xml`; số ghép tùy mapping và không tương đương vật thật bị xóa/bỏ sót. |
| Bản working đã rà | 0 giống, 4 khác, 6 không ghép | 3 track working trên toàn clip | Đây là bản gán tay làm mốc; không phải model đã được sửa trực tiếp rồi export. |

Ba ví dụ cần người gán xử lý thay model: đèn xa ở c06 ảnh 001 (XML frame 0); biển chỉ dẫn xanh ở ảnh 001–007; lane/crosswalk/drivable ở ảnh 020. Model COCO không có lớp tương ứng cho phần lớn các ví dụ này. Chi tiết ghép và giới hạn ở `prelabel_report.md` và `ket_qua/prelabel_c06_working.md`.

## 5. Đồng thuận

Sáu phép so sánh dùng ghép một–một cùng frame/lớp; IoU ≥ 0,5 cho box/polygon và khoảng cách trung bình hai chiều ≤ 5 px cho polyline. Ann1 official là mốc, vòng export chưa xác minh độc lập; Ann2/Ann3 có file v0. Micro F1 hai clip gộp: ann1 official–ann2 v0 **64,26%**; ann1 official–ann3 v0 **95,17%**; ann2 v0–ann3 v0 **53,77%**. Ann1 official có nguồn khởi tạo từ bản khác; ann3 c03 cũng từng sửa. Không diễn giải là ba bản độc lập từ đầu hoặc độ chính xác so với gold.

So ann2 v0/v1 với cùng mốc ann1 official: c01 **78,92%→79,57%**; c03 **41,67%→40,94%**. Riêng c03, phép so `v1 ann1`–`v1 ann2` cũng ra 40,94%, nhưng file ann1 v1 có trước lần export official; vòng official chưa xác minh độc lập. Đây chỉ là các snapshot theo cùng mốc so sánh, không chứng minh cải thiện theo vòng. V1 hiện có ann2 c01/c03 và ann1 c03; còn thiếu ann1 c01 cùng ann3 c01/c03. Chưa có đủ XML v1 tương ứng để báo cáo đầy đủ F1, kappa, ID switch và flicker v0→v1. Xem `iaa_report.md` và hash JSON trong `ket_qua/`.

## 6. Kiểm soát chất lượng

`ket_qua/qc_tong_hop_116.csv` có 116 khóa `(clip, frame_xml, track_id)` duy nhất từ 8 clip riêng và 18 track; tổng hợp từ snapshot QC và phần bổ sung. Tất cả 116 `current_hash` khớp XML working hiện tại; 58 dòng có `review_hash` khác `current_hash` vì bản XML đổi sau lượt rà. Báo cáo QC ghi cách tái tạo/đối chiếu shape lịch sử; không hiểu 58 dòng đó là được rà lại trực tiếp trên cùng byte hiện tại.

| Kết quả | Số nhãn-frame | Diễn giải |
| --- | ---: | --- |
| `pass_sample` | 86 | Đạt trong phạm vi từng mẫu; thuộc 6 clip, 14 track, tập trung nhiều vào biển. |
| pending (gồm hình học/biên) | 29 | Chưa có kết luận cuối. |
| `fixed_pending_recheck` | 1 | Đã sửa, chờ rà lại. |
| **Tổng mẫu** | **116** | Vượt ngưỡng lấy mẫu 60 về số dòng; không phải 116 đối tượng độc lập. |

Mẫu được chọn có chủ đích và thiên lệch. Chưa tính tỷ lệ lỗi nặng/chính/nhẹ, không coi pending là đạt hoặc lỗi, không kết luận tỷ lệ lỗi toàn dataset. QCD-25–27 và đối chiếu c01/c03 với team-gold còn là các kiểm tra riêng. Xem `ket_qua/QC_TONG_HOP_116.md`.

## 7. Ca khó và biểu mẫu

Các ca ưu tiên trong `edge_cases.csv`: c01 đèn/bộ đếm bị lóa; c02 lane bị xe buýt che; c03 crosswalk bị che/ra khỏi ảnh; cùng ca biển và vùng chạy ở clip riêng. Có 9 edge case trong bảng. `DU_THAO_FORM_COACH.md` có ba đề xuất điền theo trường form, kèm clip/frame/quy tắc/ảnh hưởng.

**Chưa có bằng chứng gửi form, mã CR, phản hồi coach hoặc Approve.** Ảnh minh họa phải che biển số/mặt người và GPS trước khi đính kèm form, slide hay bảng chung. `guideline_v1.md`/`.pdf` là draft; `changelog.md` chưa ghi quyết định thật.

## 8. Sản phẩm và quyết định

- Có `guideline_v0.pdf`, dự thảo `guideline_v1.pdf`, `present.pdf` 5 trang, code đo và ví dụ tính tay.
- Có hai XML team-gold **candidate** c01/c03; cần Reviewer kiểm đủ 20 frame và chốt, không dùng làm gold chính thức trước khi quyết định.
- Memo `decision.md` chọn **HOLD** theo bằng chứng hiện tại. Cần hoàn tất QC/QCD, các bản v1 đúng vòng, team-gold và phản hồi coach rồi mới cập nhật v1/changelog, IAA, quyết định và slide.
- Nộp đủ rubric còn cần đưa bundle dữ liệu vào Drive nhóm giới hạn quyền truy cập; mỗi thành viên tự làm exit ticket và retro. Không có bằng chứng các việc ngoài repo này đã hoàn thành.

## Tài liệu chính

- [Checklist nộp bài](CHECKLIST_NOP_BAI.md)
- [Memo quyết định](decision.md)
- [Trạng thái công việc theo phân công](TRANG_THAI_CONG_VIEC.md)
- [Bảng QC 116](ket_qua/QC_TONG_HOP_116.md)
- [Báo cáo IAA](iaa_report.md)
- [Báo cáo pre-label](prelabel_report.md)
