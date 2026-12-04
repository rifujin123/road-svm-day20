# Đánh giá pre-label · c06

**Phụ trách theo phân công:** `lamtrunghieu03`. **Dữ liệu:** 20 JPG, rộng 1280 px, 5 fps.

Đã thử khởi động môi trường YOLO26 cho `c06`. Windows Application Control chặn `torch/c10.dll` khi nạp PyTorch (`WinError 4551`), nên quá trình suy luận chưa tạo XML model. Phương án thực tế của Task 2 là gán tay từ các frame đã có. Bản cục bộ [day20_c06_draft.xml](cvat_export/draft/day20_c06_draft.xml) có 8 track gồm 1 vùng xe chạy, 2 vạch làn, 3 đầu đèn và 2 biển.

| Track model đã duyệt | Giữ | Sửa | Xóa | Bỏ sót | ID switch trước sửa |
| --- | --- | --- | --- | --- | --- |
| Chưa có đầu ra model | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Chưa đo |

| Frame JPG | Ca cần rà trong bản gán tay | Đối chiếu |
| --- | --- | --- |
| `001` | Ba đầu đèn đỏ ở xa có thân rất nhỏ | So với `011` và `020`, giữ một ID cho từng đầu đèn. |
| `011` | Vạch đứt, mũi tên rẽ và xe đi trước nằm sát nhau | So biên vạch ở `006` và `016`. Mũi tên nằm ngoài bộ lớp. |
| `020` | Chữ số đỏ trên giàn nằm sát đầu đèn | Gán thân đầu đèn và giữ bộ đếm ngoài box. Xem `EC-06`. |

**Phương án vòng 1:** sử dụng bản gán tay để thành viên phụ trách rà trong CVAT. Các tỷ lệ thử nghiệm cần XML đầu ra model trước khi sửa và bảng ghép track sau khi duyệt.
