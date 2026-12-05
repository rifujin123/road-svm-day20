# Lab Ngày 20 · Xưởng nhãn video Road/SVM

Triển khai theo `../Lab_Day_20.html`. Bắt đầu với Task 0 và bản nháp guideline v0. `raw/` dùng cho video gốc của nhóm, `cvat_export/` dùng cho từng lần xuất XML/ZIP CVAT. Lưu dữ liệu trong phạm vi lớp.

## Phạm vi chia sẻ

Repo GitHub công khai dùng cho code, hướng dẫn và metadata nguồn/ghi công; không dùng làm nơi lưu video, frame, contact sheet hoặc XML CVAT có metadata chủ task. `sources.csv` chỉ ghi thông tin nguồn công khai và mốc cắt. Các tệp `raw/`, `frames/`, `contact_sheet.jpg` và export CVAT đầy đủ cần ở thư mục Drive nhóm có quyền truy cập phù hợp. Gói `raw/day20_goi_noi_bo_HOLD.zip` chứa frames/contact sheet/XML để trao đổi nội bộ; chỉ tải lên Drive nhóm, không phát hành công khai. Không gửi video nguồn qua email. Ảnh đưa lên slide, form hoặc bảng chung phải che mặt, biển số và GPS.

Repo này đang ở trạng thái **HOLD** theo [`CHECKLIST_NOP_BAI.md`](CHECKLIST_NOP_BAI.md); annotation working và hai team-gold candidate không phải bản phát hành đã được Reviewer chốt. Repo đã từng chứa media trong lịch sử Git trước khi được thêm vào `.gitignore`; xóa file khỏi phiên bản mới không xóa chúng khỏi các commit cũ.

## Task 0 · Nguồn và frame

1. Đặt video ngang ≥ 720p của 10 nguồn khác nhau vào `raw/` theo tên `v01.mp4` đến `v10.mp4`. Điền nguồn, giấy phép/đồng ý, địa điểm, mốc bắt đầu và điều kiện quay trong `sources.csv`. Với video tự quay, ghi ngày ở `recorded_date` và thiết bị ở `note`. Với nguồn CC, ghi tên kênh ở `note`. Xác minh giấy phép/đồng ý trên nguồn gốc, cả khi script báo đủ trường.
2. Chọn một loại cảnh chính mỗi clip, mỗi loại ít nhất 2 clip. Giá trị `scene` gồm `giao_lo_co_den`, `vach_ro`, `hem_vach_mo` (gồm cảnh không vạch hoặc vạch bị che) và `nhieu_bien`. Ghi `yes` cho hai clip chung `c01`, `c03`, ghi `no` cho clip riêng. `scene` ghi cảnh chính; độ khó do vạch mờ hoặc bị che cần đối chiếu frame và ghi trong `note`. Ghi điều kiện ngày/đêm/mưa trong `conditions`.
3. Trong terminal PowerShell của VS Code, chạy các lệnh sau sau khi điền nguồn. Dùng Python 3.10+ và FFmpeg/FFprobe trên `PATH`. Thay `teamA` bằng mã nhóm. Với bản portable, truyền `--ffmpeg` và `--ffprobe` cùng đường dẫn đến hai tệp `.exe`.

```powershell
python code/prepare_data.py sources
python code/prepare_data.py prepare --team teamA
python code/prepare_data.py check --team teamA
```

`prepare` xuất 20 JPEG rộng 1280 px, lấy liên tục ở 5 fps cho mỗi clip, và tạo `contact_sheet.jpg`. Mỗi khối có lưới 5 × 4, các clip xếp theo `clip_id`, hai khối mỗi hàng. Xem contact sheet để duyệt độ rõ, góc camera, lớp nhãn và quyền riêng tư. Tạo một task CVAT cho mỗi clip riêng, và một task riêng cho từng annotator trên mỗi overlap clip. Dùng **Track** và xuất **CVAT for video 1.1**. Tên ảnh `_001.jpg` tương ứng frame XML `0` nếu task bắt đầu ở 0. Nếu coach chấp nhận 8 hoặc 9 clip theo ngoại lệ của đề, truyền `--expected-clips` với số tương ứng và ghi ngoại lệ vào memo.

Nếu `raw/` lưu một trích đoạn từ video Creative Commons dài, `start_time` dẫn đến mốc cắt trên video gốc và `local_start_time` là vị trí tương ứng trong tệp cục bộ. Để trống `local_start_time` khi dùng video gốc đầy đủ. Ghi thao tác trích đoạn và bỏ âm thanh trong `note`.

Bộ video đã chuẩn bị gồm 10 nguồn YouTube có giấy phép CC BY ngay trên trang video. Các tệp trong `raw/` là trích đoạn 6 giây. `sources.csv` ghi tên kênh, URL và mốc cắt gốc. Hai overlap clip là `c01` (giao lộ có đèn ban đêm) và `c03` (giao lộ ban ngày, vạch mờ và xe máy che vùng vạch). Frame đã xuất dùng tiền tố `day20`. Có thể chạy `python code/prepare_data.py check --team day20` khi FFprobe nằm trên `PATH`. [Giấy phép Creative Commons trên YouTube](https://support.google.com/youtube/answer/2797468)

## Task 1–3 · Guideline, pre-label và Round 1

Chốt [guideline v0](guideline_v0.md) sau khi xem dữ liệu thật và đối chiếu Road v2.0 của lớp. Gán thử ba frame, ghi ít nhất ba ca vào `edge_cases.csv`. Chạy pre-label trên một clip riêng 20 frame, ưu tiên giao lộ. Có thể thử YOLO nhỏ học trên COCO cho `traffic_light` và biển STOP, rồi xác nhận/tạo thuộc tính trong CVAT; nếu dùng phương án gán tay theo đề, ghi rõ trong `prelabel_report.md`.

Sau khi duyệt, tạo CSV ghép các track còn lại, với đúng hai cột `pre_id,reviewed_id`. Track đã xóa và track mới thêm để ngoài bảng. CVAT có thể đánh lại ID khi xuất, vì vậy mặc định dùng bảng ghép và chỉ chọn `--same-ids` khi hai bản thực sự giữ cùng ID. Số giữ, sửa và xóa mặc định dựa trên 10 track model đầu theo ID. Số bỏ sót tính trên toàn clip.

```powershell
python code/measure.py --output prelabel_counts.json prelabel cvat_export/teamA_c03_model.xml cvat_export/teamA_c03_reviewed.xml --track-map track_map.csv
```

Ở Round 1, gán độc lập trên hai overlap clip trước. Lưu XML/ZIP Round 1 và Round 2 bằng tên riêng hoặc thư mục phiên bản riêng để so lại được.

## Task 4–6 · Đồng thuận và QC

Chạy một lần cho mỗi cặp annotator và clip ở Round 1, lặp cùng cặp/clip ở Round 2. Khi chấm so với team-gold, truyền file team-gold làm đối số thứ hai. Giữ cả TP/FP/FN nếu tổng hợp micro F1 qua các clip cùng một cặp.

```powershell
python code/measure.py --output c01_v0_ann1_ann2.json compare cvat_export/teamA_c01_ann1_v0.xml cvat_export/teamA_c01_ann2_v0.xml
python code/measure.py --output c01_qc.json qc cvat_export/teamA_c01_ann1_v0.xml
```

- Ghép cùng frame, cùng lớp, một–một. Box dùng IoU ≥ 0,5, polygon dùng IoU ước lượng bằng các dải ngang cao 1 px. Polyline dùng khoảng cách trung bình hai chiều đến nét còn lại ≤ 5 px. Precision lấy bản A làm dự đoán, bản B làm đối chiếu.
- Kappa tính theo từng thuộc tính trên các cặp có đủ thuộc tính ở cả hai bản. `null` xuất hiện khi thiếu cặp hoặc kappa không xác định do phân bố hằng. Hai bản có thể đặt ID khác nhau. Một ID switch được ghi khi cặp ghép thay đổi theo thời gian, kể cả sau đoạn mất ghép, và cần xem lại tại frame được báo.
- Các lần đổi thuộc tính và hình nhảy trên 10 px là mục cần dò video. Ghi đối chiếu flicker vào CSV có cột `track_id,frame,attribute,status`, dùng `real` nếu đối tượng thật thay đổi và `flicker` nếu lỗi. `frame` là số XML của frame sau khi đổi. Truyền `--review` cho `qc` hoặc `--review-a` và `--review-b` cho `compare`. Chuỗi đỏ → xanh → đỏ có hai lần đổi cần kiểm. `flicker_count` để `null` khi còn mục chưa đối chiếu.
- Dùng `iaa_report.md` để ghi v0/v1 và chọn ba bất đồng có bằng chứng. Sau khi coach duyệt form, cập nhật `guideline_v1.md` từ v0 và ghi mã form trong `changelog.md`. Ghi mẫu ≥ 60 nhãn clip riêng cùng kiểm tra toàn bộ dữ liệu trong `qc2_sheet.csv`, sau đó điền `decision.md`.

Ví dụ kiểm bằng tay: 3 nhãn khớp, mỗi bản có thêm 1 nhãn lẻ, nên precision = recall = 3/4 và F1 = 0,75. Nếu đèn thực tế giữ đỏ suốt ba frame mà nhãn là đỏ → xanh → đỏ, cả hai chuyển tiếp đều là flicker.

## Task 7 · Nộp bài

Xuất PDF guideline v0/v1 sau khi hoàn thiện. Làm 5 slide theo thứ tự: dữ liệu và pre-label, phân vai, đồng thuận v0 → v1, hai edge case, quyết định và bài học. Dùng ảnh đã che mặt, biển số và GPS khi đưa vào slide, form hoặc bảng chung. Xem mục 7 trong đề để chốt đủ sản phẩm nộp.

Tham chiếu kỹ thuật gồm [CVAT XML](https://docs.cvat.ai/docs/dataset_management/formats/format-cvat/), [mã xuất CVAT](https://github.com/cvat-ai/cvat/blob/develop/cvat/apps/dataset_manager/formats/cvat.py) và [FFmpeg Filters](https://ffmpeg.org/ffmpeg-filters.html).
