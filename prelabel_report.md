# Đánh giá pre-label · c06

**Phụ trách theo phân công:** `lamtrunghieu03`. **Dữ liệu:** 20 JPG, rộng 1280 px, 5 fps.

Clip thử `c06` (đường nhiều làn dẫn tới giao lộ, ban ngày, 20 frame) · Model YOLO26n học trên COCO, chạy CPU, `conf ≥ 0,25`, `imgsz 1280`, ghép track bằng IoU/khoảng cách tâm ([`code/prelabel_yolo.py`](code/prelabel_yolo.py)) · Lớp chạy `traffic_light` (COCO 9) và `traffic_sign` (COCO 11 *stop sign*, model bắt cả biển tròn đỏ). File model đầu vào có 19 track. **Chưa tìm thấy `day20_c06_reviewed.xml` trong repo hoặc bản local; vì vậy số so với draft và working là hai phép đo thay thế riêng, không được gọi là kết quả bản model đã sửa cuối.**

| Track model đã duyệt | Giữ | Sửa | Xóa | Bỏ sót trên cả clip | ID switch trước sửa |
| --- | --- | --- | --- | --- | --- |
| 10 (ID 0–9) | 0 (0%) | 4 (40%) | 6 (60%) | ≥ 6 đối tượng đèn/biển, cộng toàn bộ `lane`, `drivable`, `crosswalk` | 4 |
| **Đo bằng `measure.py`** (bản đối chiếu là bản gán tay `day20_c06_draft.xml`, bảng ghép `cvat_export/c06_track_map.csv`) | 0 (0%) | 3 (30%) | 7 (70%) | 4 track: `drivable`, 2 `lane`, 1 `traffic_sign` | — |

- **Sửa (4):**
  - `t0` là biển cấm đỗ, bị vỡ ra các track `t5`, `t6`, `t7`, nên phải nối lại và đặt `group=prohibition`.
  - `t1` là biển cấm xe tải, bị vỡ ra `t8`, cũng phải nối lại và đặt `group=prohibition`.
  - `t2` và `t3` là hai đèn trên giàn trước tháp đồng hồ. Box đúng, chỉ cần đặt `color`.
- Model không xuất thuộc tính, mọi giá trị đều để `unknown`, nên không track nào được tính là giữ nguyên.
- **Xóa (6):**
  - `t4`, `t9`: model nhận nhầm giá kẹp điện thoại hoặc tay lái ở mép dưới ảnh là đèn.
  - `t5`, `t6`, `t7`, `t8`: là mảnh vỡ của cùng một biển, sẽ gộp vào `t0` và `t1`.
- **ID switch (4):** biển cấm đỗ đổi ID 3 lần (`t0` → `t5` → `t6` → `t7`, frame XML 3–6), biển cấm xe tải đổi 1 lần (`t1` → `t8`, frame 7).
- **9 track còn lại (ID 10–18)** chưa nằm trong mẫu duyệt. Đa số chỉ kéo dài 1–3 frame quanh giàn đèn ở frame 9–19, nên cần rà khi sửa trong CVAT.

**Bản gán tay đối chiếu.** Trước đó, trên máy Windows, Application Control chặn `torch/c10.dll` (`WinError 4551`) nên chưa chạy được model. Nhóm đã có bản gán tay [day20_c06_draft.xml](cvat_export/draft/day20_c06_draft.xml) gồm 8 track: 1 vùng xe chạy, 2 vạch làn, 3 đầu đèn và 2 biển. Đề xuất dùng bản này làm nền khi sửa bản model; chưa xác minh được file `day20_c06_reviewed.xml`. Model đã chạy lại trên Linux (CPU).

Kết quả đo khác số duyệt bằng mắt một chỗ. Biển cấm xe tải được ghép với `t8` (5 frame) thay vì `t1`, nên `t1` bị tính là xóa. Box của `t0` lệch so với bản gán tay (IoU 0,09), nên `t0` cũng bị tính là xóa. Đèn `t16` chỉ ghép với bản gán tay ở 1 frame.

Các số trên lấy từ ảnh crop và preview có vẽ box, chưa đo bằng công cụ. Sau khi sửa trong CVAT, xuất bản đã sửa, lập `track_map.csv` (hai cột `pre_id,reviewed_id`) rồi chạy lệnh sau để xác nhận số liệu:

```powershell
python code/measure.py --output prelabel_counts.json prelabel cvat_export/day20_c06_model.xml cvat_export/day20_c06_reviewed.xml --track-map track_map.csv
```

| Clip/frame | Lớp bỏ sót | Dấu hiệu quan sát được | Mã edge case |
| --- | --- | --- | --- |
| `c06/001` (XML 0) | `traffic_light` | Frame đầu không có detection nào. Cụm đèn đỏ trên giàn trước tháp chỉ rộng khoảng 6–8 px, đến frame XML 1 model mới bắt được. Ba đầu đèn trên giàn bên trái, nhìn thấy mặt sau, cũng bị bỏ qua. | Cần thêm: đèn quay lưng có gán không |
| `c06/001`–`007` | `traffic_sign` | Biển chỉ dẫn xanh có mũi tên ở góc trên bên phải và các biển xanh hình chữ nhật đều bị bỏ sót, vì COCO chỉ có lớp *stop sign*, model chỉ bắt được biển tròn viền đỏ. | — |
| `c06/020` (XML 19) | `crosswalk`, `lane`, `drivable` | Vạch qua đường mờ ở cửa giao lộ, các vạch đứt nét và vùng xe chạy đều không có trong COCO, nên toàn bộ phải gán tay. | — |

| Frame JPG | Ca cần rà trong bản gán tay | Đối chiếu |
| --- | --- | --- |
| `001` | Ba đầu đèn đỏ ở xa có thân rất nhỏ | So với `011` và `020`, giữ một ID cho từng đầu đèn. |
| `011` | Vạch đứt, mũi tên rẽ và xe đi trước nằm sát nhau | So biên vạch ở `006` và `016`. Mũi tên nằm ngoài bộ lớp. |
| `020` | Chữ số đỏ trên giàn nằm sát đầu đèn | Gán thân đầu đèn và giữ bộ đếm ngoài box. Xem `EC-06`. |

**Phương án cho Round 1:** chỉ giữ bản pre-label cho `traffic_light`, còn lại gán tay.

1. Hai đèn chính có box ổn định suốt 16–19 frame, nên giữ box và chỉ đặt màu thì nhanh hơn vẽ lại.
2. Biển bị vỡ track liên tục, model bỏ sót biển xanh, và không có vạch, vùng xe chạy hay vạch qua đường. Sửa phần này mất công hơn gán tay từ đầu theo guideline, nên với biển và ba lớp hình học, nhóm gán tay.


**Kiểm tra chéo cách diễn giải:** Trong phép so với draft và bảng ghép, 7 là số track model không được ghép trong 10 track đầu, không tự chứng minh 7 vật bị xóa thật; 4 là số track draft không được ghép trên cả clip, không tự chứng minh 4 vật bị model bỏ sót. Cần bản sau sửa được xác nhận và bảng ghép đúng để báo cáo kết quả cuối.


## Đối chiếu bổ sung với bản working

Dùng `cvat_export/working/day20_c06_working.xml` và bảng ghép `ket_qua/c06_track_map_working.csv`: 10 track model đầu có 0 cặp giống, 4 cặp khác và 6 track không ghép; toàn clip có 3 track working không ghép. Đây là so sánh với bản gán tay đã sửa, không chứng minh đã sửa model trực tiếp; các track model phân mảnh làm kết quả phụ thuộc cách ghép. Không đồng nhất 6 track không ghép với 6 vật đã xóa, hay 3 track working không ghép với 3 vật bỏ sót. Hash, ví dụ crop và giới hạn: `ket_qua/prelabel_c06_working.md` và `.json`.
