# Ví dụ kiểm chứng phép đo bằng tay

## F1

Ví dụ c01, ann2 v0 so với ann3 v0, lấy các số TP = 57, FP = 42, FN = 29 từ phép ghép trong `ket_qua/iaa_may.json` (đối chiếu `iaa_report.md`):

- Precision = 57 / (57 + 42) = 57/99 ≈ 57,58%.
- Recall = 57 / (57 + 29) = 57/86 ≈ 66,28%.
- Micro F1 = 2 × 57 / (2 × 57 + 42 + 29) = 114/185 ≈ **61,62%**.

Phép tính này kiểm tra số học từ số đếm do chương trình tạo; không tự chứng minh từng cặp ghép là đúng.

## Flicker

Ví dụ kiểm `c01` đèn track 1: quan sát chuỗi thuộc tính trong XML cho thấy giá trị color trên các frame nhìn thấy không thay đổi. Vì có 0 lần đổi thuộc tính, không có cặp chuyển tiếp để phân loại là flicker: kết quả công cụ là **0**, trong phạm vi track và thuộc tính này. Điều này không chứng minh màu đúng theo video và không loại trừ flicker hình học.
