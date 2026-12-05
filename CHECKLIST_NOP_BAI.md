# Checklist nộp bài Lab Day 20

**Cập nhật:** 05/12/2026 · **Quyết định theo bằng chứng hiện có: HOLD.** Có thể gửi đây như báo cáo tiến độ nếu coach/lớp chấp nhận; hiện chưa đủ bằng chứng để tuyên bố hoàn tất toàn bộ rubric hoặc Release.

| Sản phẩm / tiêu chí | Bằng chứng hiện có | Trạng thái và việc còn lại |
| --- | --- | --- |
| `sources.csv`, `frames/`, `contact_sheet.jpg` | 10 nguồn; 200 JPEG, 20 ảnh/clip, 1280 × 720; hai clip chung c01/c03. Trang nguồn được kiểm thấy CC BY ngày 05/12/2026; có ghi công ở `NGUON_VA_GHI_CONG.md`. | **Local đủ hình thức.** Reviewer cần xác nhận ghi công/phạm vi quyền và QCD-25; chia bộ ảnh/video chỉ trong Drive nhóm có quyền truy cập phù hợp. Không đưa ảnh/video gốc lên GitHub công khai hoặc gửi video gốc qua email. |
| Guideline v0 một trang | `guideline_v0.md`, `guideline_v0.pdf`, `cvat_labels.json`. | **Có.** Đã dựng PDF; đối chiếu label JSON và Road v2.0 là bước nhóm/coach cần xác nhận trước khi coi là bản chốt. |
| Guideline v1, `changelog.md` | Có `guideline_v1.md` và PDF, đều ghi rõ là dự thảo. Có 3 đề xuất trong `DU_THAO_FORM_COACH.md`. | **Chưa đạt.** Chưa có mã CR hoặc phản hồi coach; phải cập nhật v1 và mỗi dòng changelog bằng CR thật, ghi các track bị ảnh hưởng. |
| CVAT XML, round 1/2, team-gold | Có 10 XML working; official ann1 c01–c04; một số XML v0/v1; hai XML team-gold candidate c01/c03. Roundtrip CVAT 1.1 của 10 clip khớp trong ngưỡng 1 px. | **Chưa chốt.** C10 đang lấy từ draft làm đầu vào working. Candidate c01 còn vùng lóa ở đèn track 1; c03 còn đèn track 4 sát mép ở frame 1, cùng biên drivable/occlusion và vật nhỏ chưa được kết luận đủ. Reviewer cần rà đủ hai clip chung và chốt gold. Roundtrip chỉ xác nhận tương thích định dạng. |
| Đồng thuận v0/v1 | Sáu phép so sánh dựa trên Ann2/Ann3 v0 và Ann1 official làm mốc; thêm Ann2 v0/v1 so cùng mốc, có snapshot c03 Ann1/Ann2 v1. | **Một phần.** Ann1 official là export mốc nhưng vòng chưa xác minh độc lập. V1 hiện có ann2 c01/c03, ann1 c03; thiếu ann1 c01 và ann3 c01/c03. Không diễn giải snapshot F1 thành cải thiện v0→v1; cần XML đúng vòng và so đủ F1, kappa, ID switch, flicker. |
| Pre-label | `prelabel_report.md`; model c06 so với draft và working; có ít nhất 3 ví dụ theo frame và lý do. | **Một phần.** Chưa tìm thấy XML `day20_c06_reviewed.xml`; không gọi bản working là export model đã được người gán duyệt. Số track không ghép phụ thuộc bảng ghép, không phải số vật bị xóa/bỏ sót. |
| Edge case và form | `edge_cases.csv` có 9 ca; ba đề xuất theo trường Form trong `DU_THAO_FORM_COACH.md`. | **Chưa đạt rubric.** Chưa có bằng chứng gửi 3 Form thật, mã CR hoặc coach Approve; cần ít nhất một Approve. Ảnh đính kèm Form phải che mặt/biển số và GPS. |
| QC2 và quyết định | `ket_qua/qc_tong_hop_116.csv`: 116 dòng duy nhất từ 8 clip riêng; 86 `pass_sample`, 29 pending, 1 `fixed_pending_recheck`. | **Đã lấy mẫu trên ngưỡng, chưa đủ kết luận.** Chỉ 86 dòng đạt trong phạm vi mẫu; còn 30 chưa có kết luận. Chưa tính tỷ lệ lỗi nặng/chính/nhẹ; không suy tỷ lệ dataset. Cần Reviewer hoàn tất 30 dòng, QCD-25–27 và cập nhật quyết định theo thứ tự trong HTML. |
| 5 slide | `present.pdf` có 5 trang theo đúng năm mục; nêu dữ liệu, quy trình, số liệu, edge case và HOLD. | **Có bản tiến độ.** Cập nhật lại sau khi có kết quả v1, QC, coach và Reviewer. Slide chỉ dùng hình đã làm mờ; PDF hiện không nhúng ảnh frame. |
| Code và phép tính tay | Có `code/`, `KIEM_CHUNG_TINH_TAY.md`, `code/check_manual_example.py`. | **Có.** Ví dụ chạy cho F1 = 16/19 = 0,842105; flicker có hai chuyển tiếp đã xác nhận. `prepare_data.py check` cần FFprobe trên PATH; môi trường hiện tại không có FFprobe, nhưng kiểm tra độc lập xác nhận 200 ảnh đúng tên, kích thước và không trùng byte trong từng clip. |
| Exit ticket và retro cá nhân | Chưa có bằng chứng trong repo. | **Cần từng thành viên tự thực hiện.** Không thể thay thành viên điền form hoặc xác nhận thay họ. |

## Trạng thái có thể nộp

Gói nội bộ `raw/day20_goi_noi_bo_HOLD.zip` là gói làm việc để Reviewer/coach kiểm tiếp, không phải gói Release. Gói chứa frames/contact sheet và phải được tải lên Drive nhóm với quyền hạn phù hợp; không đưa các ảnh này lên repo GitHub công khai. Video nguồn không nằm trong gói.

### Việc cần có trước khi tuyên bố đủ rubric

1. Reviewer kết luận 30 dòng QC còn chờ; phân loại và tính đúng tỷ lệ lỗi theo mẫu hợp lệ.
2. Rà QCD-25–27 trên toàn bộ nguồn/frame; chốt quyền sử dụng và bảo vệ riêng tư trước khi chia sẻ.
3. Có XML v1 đúng vòng, chốt team-gold cho c01/c03 và hoàn thành so sánh v1 theo cùng cặp/phương pháp.
4. Gửi ít nhất 3 form lớp; lưu mã thật và phản hồi coach, trong đó có ít nhất một Approve; cập nhật guideline v1/changelog.
5. Mỗi thành viên hoàn tất exit ticket và retro; nhóm cập nhật slide, memo và gói bàn giao theo kết quả thật.
