# Memo quyết định Day 20 · HOLD

**Ảnh chụp:** 05/12/2026. Đây là quyết định theo bằng chứng đang có trong repo, không phải xác nhận đã đạt toàn bộ rubric.

1. **Nhóm / dữ liệu:** `road-svm-day20` (mã nhóm lớp chưa có trong repo); guideline v1 còn là dự thảo. Có 10 clip, 200 frame JPEG 1280 × 720, gồm 0 clip tự quay và 10 nguồn Creative Commons. Hai clip chung là c01, c03. Các trang nguồn hiển thị CC BY tại thời điểm kiểm 05/12/2026; cần lưu ghi công và Reviewer xác nhận phạm vi quyền trước khi chia sẻ.
2. **Kiểm mẫu:** 116 nhãn-frame từ 8 clip riêng: 86 `pass_sample`, 29 pending, 1 `fixed_pending_recheck`. 86 dòng đạt chỉ trong phạm vi từng mẫu; 30 dòng chưa có kết luận cuối. Số lỗi nặng/chính/nhẹ và tỷ lệ lỗi: **chưa kết luận**, không ghi là 0. Phương pháp và hash: `ket_qua/QC_TONG_HOP_116.md`.
3. **Đồng thuận:** với ann1 official làm mốc cố định (vòng export chưa xác minh độc lập), ann2 c01 v0→v1: 78,92%→79,57%; c03: 41,67%→40,94%. Đây không phải bộ IAA v1 đầy đủ. Kappa, ID switch và flicker chưa có đủ cặp v1 cùng annotator/clip để kết luận thay đổi v0→v1; xem `iaa_report.md`.
4. **Quyết định:** **HOLD**. Chưa chốt team-gold, còn 30 mẫu QC chờ, chưa có bộ so sánh v1 đầy đủ và chưa có form/ý kiến coach thật.
5. **Rủi ro còn lại:** chưa xác nhận tất cả QCD-25–27, quyền riêng tư của ảnh khi chia sẻ, mức lỗi theo rubric, quyết định Reviewer, guideline v1/changelog sau coach, và exit ticket/retro từng người. Không dùng bản này làm tuyên bố Release.

## Phân công theo thành viên

Đây là người chịu trách nhiệm theo `PHAN_CONG.md`, không khẳng định họ đã tự thực hiện mọi bước có trong repo. Các lượt tổng hợp/kiểm tra chéo cuối có AI hỗ trợ; không gán kết quả AI thành thao tác của một thành viên nếu không có log xác nhận.

| Thành viên | Vai trò theo phân công | Clip/chủ đề |
| --- | --- | --- |
| `quangts2531` (Quang) | Trưởng nhóm, guideline owner, biểu mẫu, memo và slide | `c10` |
| `rifujin123` (Khôi) | Data lead, ann1, Reviewer vòng 2 | `c02`, `c04`, nguồn và team-gold |
| `lamtrunghieu03` (Hiếu) | Ann2, pre-label và QC theo thời gian | `c05`, `c06` |
| `nguyenminhduc221202-ops` (Đức) | Ann3, IAA và kiểm nguồn/quyền riêng tư | `c07`, `c08` |
| `truonggiangbg00-ctrl` (Giang/Derr) | Reviewer, QC chéo, guideline v1 và changelog | `c09` |

## Bằng chứng trạng thái

- Có 10 XML trong `cvat_export/working/` và manifest hash. Import/export CVAT for video 1.1 đã khớp trong ngưỡng 1 px trên 10 clip; đây là kiểm tương thích, không chứng nhận chất lượng nhãn.
- `cvat_export/team_gold_candidate/` có hai ứng viên c01/c03, chưa phải team-gold đã được Reviewer chốt. Còn bất định vùng lóa ở c01 đèn track 1; c03 đèn track 4 frame 1 sát mép, cùng một số biên drivable/occlusion và vật nhỏ.
- `prelabel_report.md` và `ket_qua/prelabel_c06_working.md` phân biệt kết quả model so với draft và working; track không ghép không đồng nghĩa vật bị xóa hoặc bỏ sót.
- `present.pdf` có 5 trang, báo cáo trạng thái HOLD. `guideline_v1.pdf` là dự thảo nội bộ, chưa được coach duyệt.

## Điều kiện để chuyển khỏi HOLD

Reviewer hoàn tất QC 30 mẫu còn chờ và QCD-25–27; chốt hai team-gold cùng các phép so sánh v1 tương ứng; nhóm gửi ít nhất 3 form thật và ghi phản hồi coach thật (tối thiểu 1 form Approve); sau đó mới cập nhật guideline v1, changelog, IAA, memo và slide. Mỗi thành viên tự nộp exit ticket và retro. Không tự tạo mã form, phê duyệt hoặc xác nhận cá nhân.
