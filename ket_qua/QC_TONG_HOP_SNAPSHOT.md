# Tổng hợp QC theo snapshot

## Phạm vi và phương pháp

Đơn vị thống kê là **một nhãn trên một frame**, không phải một đối tượng vật lý độc lập. Dữ liệu gồm toàn bộ 78 dòng từ `qc_private_a.csv` và `qc_private_b.csv`, cộng 8 dòng kiểm bổ sung c09. Các dòng pending/fixed vẫn được giữ, không chỉ chọn dòng đạt. Ảnh/video được trợ lý AI rà theo yêu cầu, không giả danh người trong nhóm.

| Kết quả | Số nhãn-frame |
| --- | ---: |
| Đạt trong phạm vi mẫu | 71 |
| Cần kiểm tiếp | 14 |
| Đã sửa, chờ kiểm lại | 1 |
| Tổng số dòng | 86 |

71 dòng đạt phân bố c02: 4, c04: 16, c06: 13, c08: 18, c09: 8, c10: 12; các lớp: drivable 16, lane 4, traffic_sign 51. Chỉ gồm 11 track; 16 dòng c04 thuộc cùng một track. Các clip c05, c07, các lớp traffic_light và crosswalk chưa có dòng đạt trong bảng này. Mẫu chọn có chủ đích, bị tập trung vào biển và chưa đại diện toàn bộ bộ dữ liệu.

Không suy tỷ lệ lỗi toàn bộ dataset, không gán 0 lỗi cho 71 dòng đạt rồi kết luận Release. 14 dòng pending và 1 dòng sửa chờ rà chưa có kết quả cuối; QC các clip/lớp còn thiếu, đối chiếu ảnh và QCD vẫn phải tiếp tục. `qc_independent_final_samples.csv` và `qc_temporal_c07_c09.csv` giữ các nhận xét một phần, không tự nâng thành pass.

## Đối chiếu snapshot

- Bảng [qc_tong_hop_snapshot.csv](qc_tong_hop_snapshot.csv) giữ SHA lúc rà (`review_hash`), SHA XML hiện tại (`current_hash`), tên/dòng CSV nguồn và kết quả gốc.
- c02 track 1 được so đầy đủ hình theo từng frame với `official/day20_c02_ann1.xml`: không đổi; các sửa sau thuộc track 2. c04 có hash trùng bản đã rà.
- c06, c08 và c10: tái tạo file lúc rà bằng cách hoàn tác đúng các thay đổi keyframe được ghi trong `c06_lane_keyframes.json`, `keyframe_preservation.json`, `c10_polygon_keyframes.json`; SHA tái tạo khớp chính xác SHA được ghi lúc rà. c08 cần chuẩn hóa CRLF thành LF để tái tạo byte ban đầu.
- So `load_tracks` giữa snapshot và XML hiện tại: nhãn, toàn bộ shape frame nhìn thấy, thuộc tính và trạng thái che khuất của từng track có dòng pass đều giống nhau. Điều này không chứng minh ảnh hoặc track khác đã đạt.
- Với c09, tự xem crop hai biển chỉ dẫn track 0 và 1 trên đủ 20 frame, ghi 8 mẫu frame 0/5/10/15; nhận diện biển, box, group guide, ID và che khuất trong phạm vi nhìn thấy. QCV-23 không áp dụng box. SHA lúc rà trùng XML hiện tại. Ảnh crop ở `raw/c09_sign0_temporal_qc.jpg`, `raw/c09_sign1_temporal_qc.jpg` có thể chứa dữ liệu nhạy cảm, không chia sẻ công khai.

## Hash XML hiện tại

- `c02`: `4db9ed46488044d1047c5be7f14ca7c070079ed33d28b0b695759200b2097cbc`
- `c04`: `f351563ceed9cbcf164ccc6e44fabd56353465909eddbcbf520c3636f4cba560`
- `c06`: `584b3c1e4117b2ef11f14432079bc36938620f4602a2a1af193ab8c70773335e`
- `c08`: `b2286682a14136c5e9c3fdbfa0debeb82b8a6b17e93fbde37a3f295635d52f2d`
- `c09`: `0bb83b1ae0dd16ea93168922f11a9a067b4a9f642ffc81228480a664ee84340f`
- `c10`: `3c86d6a488fa4b96834d924f7f4617feda78f124a7d512b1072d235c3104c057`
