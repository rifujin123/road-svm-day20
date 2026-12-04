# Day 20 · Xưởng nhãn video giao thông Việt Nam

Nhóm 4–5 người thu thập 10 video giao thông Việt Nam, cắt thành 10 clip × 20 frame, gán nhãn trên CVAT và kiểm định kết quả trước khi nộp trên Drive. Xem [lịch buổi, form đề xuất và quy tắc QC](docs/huong-dan-buoi-lab.md).

Nhóm hiện tại dùng [bảng phân công theo clip](PHAN_CONG.md) và [guideline chung](guideline.md). Mỗi thành viên tạo project CVAT riêng và nạp [cùng file cấu hình nhãn](cvat_labels.json).

## Phân công và chuẩn bị trước buổi

| Vai | Việc phụ trách | Clip riêng nếu nhóm 4 người | Clip riêng nếu nhóm 5 người |
|---|---|---:|---:|
| Annotator 1 kiêm Data lead | Gom nguồn, giữ `sources.csv`, cắt frame, kiểm quy cách, tạo task CVAT và trả lời coach lúc 10:05. | 3 | 2 |
| Annotator 2 | Chạy thử pre-label cùng nhóm, gán độc lập và ghi các track đã sửa. | 3 | 2 |
| Annotator 3 | Gán độc lập và ghi các track đã sửa. | — | 2 |
| Reviewer | Kiểm chéo clip riêng, chốt team-gold và điều phối QA mẫu. | 1 | 1 |
| Guideline owner | Giữ guideline v0/v1, log ca khó, gửi form, quản lý tên file và gói nộp. | 1 | 1 |

Hai clip chung được giao cho **từng annotator**, mỗi người một task CVAT riêng cho mỗi clip. Làm clip chung trước clip riêng và giữ kết quả độc lập đến Task 5. Khi chốt roster, ghi tên người phụ trách, ID clip riêng và vai vòng 2 vào [mẫu phân công](templates/phan_cong.md) rồi đặt bản đã điền trên Drive. Vòng 2 đổi vai giữa Annotator, Reviewer và Guideline owner.

- [ ] Mỗi người chuẩn bị ít nhất **2 video hợp lệ hoặc 2 link Creative Commons**, kèm thông tin nguồn và giấy phép hoặc sự đồng ý. Data lead gom danh sách trước buổi.
- [ ] Guideline owner lấy từ lớp các link **CVAT**, **Drive nhóm**, **Sheet đồng thuận**, **Google Form đề xuất**, cùng **Guideline Road v2.0** và **Phiếu QC 2**. Điền link vào bản phân công trên Drive và kiểm mọi thành viên mở được.
- [ ] Data lead kiểm chạy được `python --version` và `ffmpeg -version`, rồi thử cắt một clip và mở một task CVAT ở chế độ Track. Nếu lấy video CC trên mạng bằng `yt-dlp`, kiểm lệnh `yt-dlp --version`.
- [ ] Nhóm thống nhất mã nhóm dùng trong tên file, ví dụ `teamA`, và ai chuẩn bị model để thử trên một clip.

### Chọn video

- Dùng 10 video khác nhau, mỗi nguồn lấy một đoạn liên tục 4 giây. Chọn góc quay ngang, nhìn về phía trước từ camera gắn cố định, video gốc từ 720p và thấy rõ mặt đường ở nửa dưới hình. Loại video tua nhanh, quay dọc, rung mạnh, cảnh tai nạn hoặc có chữ/logo che quá 10% khung hình.
- Nguồn hợp lệ gồm tự quay khi người quay không lái xe, dashcam của người quen có đồng ý dùng nội bộ, hoặc video có giấy phép CC BY hay tương đương. Loại video YouTube giấy phép chuẩn và video đăng lại không rõ nguồn. Chỉ tạo task CVAT khi đã có dòng nguồn hợp lệ.
- Cần ít nhất 2 clip cho mỗi loại: giao lộ có đèn, đường có vạch rõ, hẻm hoặc vạch mờ/không vạch, và đoạn nhiều biển. Ưu tiên thêm một clip trời mưa hoặc ban đêm nếu phù hợp.

## Bắt đầu trên Windows

Chạy trong PowerShell từ thư mục repo. Cần Python 3, FFmpeg và quyền truy cập CVAT của lớp.

```powershell
python -m pip install -r requirements.txt
ffmpeg -version
Copy-Item templates/sources.csv .
Copy-Item templates/edge_cases.csv .
Copy-Item templates/qc2_sheet.csv .
Copy-Item templates/guideline.md guideline_v0.md
Copy-Item templates/changelog.md,templates/prelabel_report.md,templates/iaa_report.md,templates/decision.md .
```

Chạy lệnh sao chép mẫu một lần trước khi điền. Đặt video gốc ở `raw/v01.mp4` đến `raw/v10.mp4` và điền một dòng cho mỗi video trong `sources.csv`.

- `clip_id` dùng `c01` đến `c10`. `video_file` là tên file trong `raw/`.
- `source_type` dùng `tu_quay`, `dashcam_nguoi_than` hoặc `creative_commons`. Điền người quay/chủ xe viết tắt hoặc URL, cùng giấy phép hoặc sự đồng ý dùng nội bộ.
- `start_time` dùng `hh:mm:ss`. Trong cột `scene`, dùng `giao_lo_co_den`, `vach_ro`, `hem_vach_mo` hoặc `nhieu_bien`. Mỗi loại cần ít nhất 2 clip.
- Đánh dấu `overlap=yes` cho 2 clip chung. Chọn một giao lộ có đèn và một đoạn vạch mờ hoặc bị che nhiều.

Ví dụ một dòng minh họa cho video tự quay:

```csv
c01,v01.mp4,tu_quay,TV-A,nhóm tự quay,2026-12-04,TP.HCM,00:01:23,giao_lo_co_den,ngày,yes,
```

## Task 0 · Cắt và kiểm tra clip

Đổi `teamA` thành tên nhóm, dùng chữ, số hoặc dấu gạch ngang. Có thể thêm `--clip c01` để chạy thử trên một clip.

```powershell
python code/data.py extract --team teamA
python code/data.py check --team teamA
python code/data.py sheet
```

`extract` tạo 20 JPG/clip ở 5 fps, rộng 1280 px. `check` kiểm số clip, số frame, tên, kích thước, file trùng nội dung và các trường nguồn. Reviewer xác minh giấy phép, ca ảnh giống nhau về nội dung và quyền riêng tư bằng tay. Có thể truyền `--ffmpeg 'C:/duong-dan/ffmpeg.exe'` nếu FFmpeg nằm ngoài PATH.

Coach kiểm dữ liệu lúc 10:05. Từ 8 clip hợp lệ có thể tiếp tục với 2 overlap clip và ghi số clip thực vào memo. Dưới 8 clip thì dùng gói dự phòng của coach. Dừng thu thập sau mốc này. `check` toàn bộ vẫn báo chênh lệch so với mục tiêu 10 clip để nhóm ghi nhận.

## Task 1–6 · Guideline, CVAT và QA

1. Chọn 4–5 lớp phần tử đường, hoàn thành `guideline_v0.md` và gán thử 3 frame. Ghi vùng không gán và quy tắc xử lý vật thể bị che.
2. Thử model trên một clip. Để đo giữ/sửa/xóa/bỏ sót, xuất một bản trước khi sửa và một bản sau khi sửa từ cùng task.
3. Tạo task CVAT theo đúng thứ tự JPG. Với mỗi overlap clip, tạo task riêng cho từng annotator. Kiểm CVAT cho phép gán **Track** và nội suy trước khi làm cả lô. Nếu cấu hình CVAT chỉ cho gán ảnh, tạo video từ đúng chuỗi JPG để giữ nguyên số lượng và thứ tự frame, rồi tải video vào CVAT. Ví dụ cho clip `c01`:

   ```powershell
   ffmpeg -framerate 5 -start_number 1 -i 'frames/c01/teamA_c01_%03d.jpg' -frames:v 20 -c:v libx264 -pix_fmt yuv420p 'raw/teamA_c01_cvat.mp4'
   ```

4. Xuất **CVAT for video 1.1** vào `cvat_export/`, ví dụ `teamA_c01_ann1.xml`. Giữ riêng kết quả của từng annotator ở v0 và v1, chẳng hạn bằng thư mục con `v0/` và `v1/`. So cùng một clip và cùng tập frame. Lưu một bản team-gold cho mỗi overlap clip.
5. Ghi ≥5 ca và gửi ≥3 form qua Google Form của lớp. Dùng mã form đã duyệt trong `changelog.md`. Cập nhật v1, đổi vai và tính lại đồng thuận.
6. Lấy mẫu ≥60 nhãn từ clip riêng. Ghi QC của video và kiểm toàn bộ nguồn, quyền riêng tư, quy cách frame. Áp dụng [quy tắc Release / Hold / Rework](docs/huong-dan-buoi-lab.md#quyết-định-bàn-giao) và điền `decision.md`.

```powershell
python code/cvat.py acceptance cvat_export/prelabel.xml cvat_export/reviewed.xml
python code/cvat.py compare cvat_export/v0/teamA_c01_ann1.xml cvat_export/v0/teamA_c01_ann2.xml
python code/cvat.py qa cvat_export/v1/teamA_c01_ann1.xml
```

**Cách đọc kết quả code**

- `acceptance` mặc định xét 10 track đầu và dùng ID làm khóa, nên cần hai export cùng task với ID giữ nguyên. Kiểm lại bằng tay nếu có thao tác đánh lại ID hoặc xuất rồi nhập sang task khác. `missed` đếm ID mới trên cả clip.
- `compare` dùng các shape có mặt trong XML, ghép tham lam theo từng frame, lớp và kiểu hình. Box dùng IoU từ tọa độ và polygon dùng IoU từ mặt nạ pixel. Với polyline, code lấy độ lệch theo hàng ảnh giao nhau, báo trung bình trên các cặp ghép được ở ngưỡng 5 px và báo số lượng khớp. Nếu export chỉ có keyframe, cần điền đủ frame hoặc đo tay theo mẫu của lab. Kappa có thể là `null` khi thuộc tính không đủ biến thiên. Chạy cho từng cặp annotator và từng overlap clip, sau đó dùng cùng cách tổng hợp ở v0 và v1.
- ID switch là các lần đổi track khớp theo bản tham chiếu giữa hai frame liền nhau. Xác nhận bằng video. ID số khác nhau giữa hai file vẫn có thể biểu diễn cùng một vật.
- `qa` chỉ ra các ứng viên QCV-22/QCV-23. Đối chiếu video để loại những thay đổi thật hoặc chuyển động hợp lý. Reviewer kiểm vòng đời track, xác nhận flicker và áp quy tắc bàn giao trong Phiếu QC 2.

## Gói nộp trên Drive

- `sources.csv`, `frames/`, `contact_sheet.jpg`.
- `guideline_v0.pdf`, `guideline_v1.pdf`, `changelog.md`.
- `cvat_export/`, gồm các bản riêng và hai bản team-gold.
- `iaa_report.md`, `prelabel_report.md`, `edge_cases.csv` và mã các form đã gửi.
- `qc2_sheet.csv`, `decision.md`, `present.pdf` theo mẫu `templates/present.md`, và `code/`.

Tệp dữ liệu thật và báo cáo đã điền được bỏ qua mặc định trong Git vì có thể chứa thông tin nhận dạng hoặc ảnh chưa làm mờ. Xuất guideline và slide sang PDF sau khi điền, lưu gói nộp trong Drive của nhóm và làm mờ biển số, mặt người, GPS trước khi đưa ảnh sang slide, form hoặc bảng chung.
