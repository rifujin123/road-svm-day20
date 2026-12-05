# Trạng thái Lab Day 20

**Ảnh chụp:** 05/12/2026 · **Quyết định:** HOLD. Bảng này phản ánh chứng cứ trong repo; tên thành viên là người chịu trách nhiệm theo phân công, không phải lời xác nhận họ đã làm xong mọi việc.

| Thành viên | Vai trò theo `PHAN_CONG.md` | Có trong repo | Còn phải hoàn tất cùng nhóm/coach |
| --- | --- | --- | --- |
| `quangts2531` (Quang) | Trưởng nhóm, guideline owner, form, memo, slide; c10 | Guideline v0, bản nháp v1, ba đề xuất Form, memo và slide 5 trang. | Gửi Form thật, xác nhận quyết định nhóm, cập nhật theo coach/Reviewer, điều phối nộp và nhắc exit ticket/retro cá nhân. |
| `rifujin123` (Khôi) | Data lead, ann1, Reviewer vòng 2; c02/c04 | `sources.csv`, nguồn/frame, ann1 official c01–c04, XML working và QC tập hợp. | Xác nhận quyền sử dụng và QCD; rà 30 mẫu QC pending, chốt hai team-gold cùng Reviewer; kiểm Drive riêng tư. |
| `lamtrunghieu03` (Hiếu) | Ann2, pre-label, QC theo thời gian; c05/c06 | XML ann2 v0/v1 hiện có, model c06, báo cáo so sánh model với draft/working. | Xác nhận vòng và bản sau sửa thực tế; không có `day20_c06_reviewed.xml` trong repo; thống nhất với Reviewer các track chưa ghép. |
| `nguyenminhduc221202-ops` (Đức) | Ann3, IAA, kiểm nguồn/quyền riêng tư; c07/c08 | XML ann3 v0, kết quả IAA v0, snapshot bổ sung c03 v1. | Bổ sung/định danh XML v1 đúng vòng; rà đủ cặp/clip, các thuộc tính và ba bất đồng; xác nhận quyền riêng tư. |
| `truonggiangbg00-ctrl` (Giang/Derr) | Reviewer, QC chéo, guideline v1/changelog; c09 | Bản reviewer c09, hai ứng viên team-gold, nhật ký sửa và QC. | Kết luận các dòng QC đang chờ; chốt hay trả lại team-gold; cập nhật guideline/changelog sau phản hồi coach thật. |

## Bằng chứng đã kiểm chéo

- Có 10 clip × 20 frame, 200 JPEG 1280 × 720; tên và thứ tự đúng, không lặp byte trong từng clip. Hai overlap clip là c01/c03.
- Có 10 XML working. CVAT import/export đã roundtrip cả 10 theo log hash; sai khác hình tối đa trong ngưỡng 1 px. Đây chỉ là kiểm tính tương thích.
- Bảng QC tổng hợp có 116 dòng duy nhất, hash hiện tại của XML working khớp toàn bộ: 86 `pass_sample`, 29 pending và 1 `fixed_pending_recheck`. Mẫu có chủ đích, 86 dòng đạt thuộc 14 track/6 clip; không suy tỷ lệ lỗi cả bộ.
- Có sáu phép so sánh v0; phép đo v1 mới chỉ là snapshot một phần. Hai file team-gold c01/c03 còn là ứng viên.
- Các rà soát cuối có AI hỗ trợ; báo cáo phân biệt vai trò được phân công với người thực sự thực hiện và không gán phê duyệt coach cho thành viên.

## Phụ thuộc ngoài repo

Chưa có bằng chứng Form đã gửi, mã CR, phản hồi/Approve của coach, dòng Registry chung, quyền truy cập Drive lớp, hay exit ticket và retro của từng người. Đây là hành động thật của nhóm/lớp; không tạo giả trong repo. Có thể dùng gói tiến độ HOLD để trao đổi nội bộ, nhưng chưa tuyên bố đủ rubric hoặc Release.
