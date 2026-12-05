# Tạo lại guideline và slide PDF

`guideline_v0.pdf` và `present.pdf` đang được Git theo dõi. `present.pdf` là bản tiến độ có đánh dấu HOLD; phải cập nhật số liệu và trạng thái trong `code/build_bao_cao_pdf.py` sau khi có kết quả QC, quyết định team-gold và phản hồi thực tế.

Chỉ khi cần tạo lại PDF trên Windows, cài thêm ReportLab trong môi trường Python và chạy:

```powershell
python -m pip install reportlab
python code/build_bao_cao_pdf.py
```

Script dùng font Segoe UI trong `C:/Windows/Fonts`. Cần điều chỉnh đường dẫn font nếu chạy hệ điều hành khác. Sau khi tạo, render kiểm tra một trang guideline và cả 5 trang slide để phát hiện chữ bị cắt, đồng thời đối chiếu số liệu với báo cáo nguồn. Đây là công cụ tạo tài liệu tùy chọn, không phải dependency bắt buộc để dùng CVAT.
