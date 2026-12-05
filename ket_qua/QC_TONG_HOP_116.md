# Bảng QC tổng hợp 116 nhãn-frame

`qc_tong_hop_116.csv` ghép **toàn bộ** `qc_tong_hop_snapshot.csv` (86 dòng) và `qc_bo_sung_den_vach.csv` (30 dòng), không lọc bỏ các trường hợp chờ. Mỗi dòng là một nhãn trên một frame; khóa `(clip, frame_xml, track_id)` được kiểm duy nhất. Đây là công việc rà có AI hỗ trợ, không giả danh thành viên.

| Trạng thái | Số nhãn-frame | Ý nghĩa |
| --- | ---: | --- |
| pass_sample | 86 | Đạt theo phạm vi đã kiểm của từng mẫu; không suy rộng ra toàn clip. |
| pending / pending_boundary / pending_geometry | 29 | Cần kiểm tiếp trạng thái, hình hoặc biên. |
| fixed_pending_recheck | 1 | Đã sửa, chưa xác nhận xong. |
| Tổng | 116 | Gồm cả mẫu chưa có kết luận cuối. |

Toàn bộ 116 mẫu thuộc 8 clip riêng, 18 track, bốn lớp: 24 `drivable`, 15 `lane`, 62 `traffic_sign`, 15 `traffic_light`. Riêng 86 mẫu đạt thuộc 6 clip và 14 track: c02 4, c04 16, c06 28, c08 18, c09 8, c10 12; gồm 16 drivable, 4 lane, 51 biển và 15 đèn. Một số track được lấy nhiều frame; **86 nhãn-frame không phải 86 đối tượng độc lập**. Tập chọn có chủ đích, thiên về biển và chưa chứng minh đại diện toàn bộ bộ dữ liệu.

Hai nguồn được giữ riêng để truy nguyên. `source_table` và `source_row` trỏ về nguồn ghép; `review_hash` là phiên bản khi rà, `current_hash` là SHA-256 XML working lúc tổng hợp. Mọi hash hiện tại đã được kiểm trên 116 dòng. Với 86 dòng nguồn snapshot, đã tái tạo lại các XML c06/c08/c10 theo nhật ký keyframe để khớp SHA lúc rà và so toàn bộ shape thấy được của mỗi track; c02 track đã kiểm không đổi so với official. Chi tiết xem `QC_TONG_HOP_SNAPSHOT.md`. 30 dòng bổ sung dùng XML đúng hash hiện tại; chi tiết xem `QC_BO_SUNG_DEN_VACH.md`. Các đường dẫn `raw/` trong trường evidence là ảnh kiểm cục bộ, có thể chứa thông tin nhạy cảm và không được đăng công khai.

Không dùng số lượng pass làm bằng chứng 0 lỗi hoặc tính tỷ lệ lỗi tổng thể: còn 30 dòng chưa có kết luận cuối và những nhãn ngoài mẫu chưa được kiểm đầy đủ. QCD-25–27 và đối chiếu hai clip chung với team-gold có phạm vi khác và cần theo dõi riêng. Không dùng bảng này đơn lẻ để quyết định Release.
