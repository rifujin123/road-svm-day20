# Đối chiếu pre-label c06 với bản working

Kết quả này đối chiếu model với bản gán tay **working** đã được rà/sửa, không phải một bản export chứng minh đã sửa trực tiếp từ model. Dữ liệu có dấu vết hash và các frame/IoU trong `prelabel_c06_working.json`.

| Trong 10 track model đầu | Số | Ý nghĩa |
| --- | ---: | --- |
| Giống hoàn toàn bản ghép | 0 | Không có cặp track giống về hình, thuộc tính và frame. |
| Khác bản ghép | 4 | Model ID 0, 2, 3, 8 có track working tương ứng theo bảng. |
| Không ghép | 6 | Model ID 1, 4, 5, 6, 7, 9 không nằm trong bảng. Không mặc định là sáu vật đã xóa. |
| Track working không ghép, toàn clip | 3 | Một drivable và hai lane. Đây là số track working, không tự khẳng định số vật bỏ sót thực. |

Bảng ghép `c06_track_map_working.csv` chọn một–một các cặp 0→6, 2→5, 3→4, 8→7, 16→3. Mỗi cặp đã kiểm crop ở một frame chung; IoU trung bình và danh sách các frame chung ghi trong JSON. Với model 16→working 3, chỉ có một frame chung, cần thận trọng. Mảnh model 1 và 8 cùng liên quan đến biển working 7, model 0 và 7 liên quan biển working 6; công cụ bắt buộc ghép một–một nên các mảnh không được chọn có thể xuất hiện trong nhóm không ghép dù thuộc vật được gán. Việc chọn bảng ghép ảnh hưởng trực tiếp số liệu.

Bản draft cũ và phép 0/3/7 không bị xóa; báo cáo cả hai với nguồn và bảng ghép tương ứng. Kết quả mới không thay thế yêu cầu kiểm thực tế bản model sau sửa và không suy ra thời gian tiết kiệm hay độ chính xác của model.

Tái lập từ gốc repo:

```powershell
python code/measure.py --output ket_qua/prelabel_c06_repro.json prelabel cvat_export/day20_c06_model.xml cvat_export/working/day20_c06_working.xml --track-map ket_qua/c06_track_map_working.csv
```
