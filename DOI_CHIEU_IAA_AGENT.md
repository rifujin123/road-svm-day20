# Đối chiếu độc lập hai clip chung

Đã xem ảnh chồng nhãn ann1 official, ann2 v0 và ann3 v0 tại frame XML 0, 9, 14 (tương ứng JPG 001, 010, 015), và riêng crosswalk c01 tại frame XML 4, 5, 6, 9, 12, 15, 17, 18, 19. Đây là kiểm tra mẫu, chưa chứng minh chất lượng toàn bộ clip. Các preview chứa biển số/người nên chỉ lưu dưới raw và không chia sẻ nguyên trạng.

## Phát hiện

- c01: Có cụm vạch qua đường quan sát được ở phía xa, rõ trong các frame mẫu 5–19. Ann1 official và ann3 v0 không có track crosswalk; ann2 có track. Chưa khẳng định chính xác thời điểm bắt đầu do vạch nhỏ và xe che. Cần rà shape tại toàn bộ frame, nhất là 4–6.
- c03: Ba bản có polygon crosswalk khác biên đáng kể trên frame 0 và 9. Đèn trên cùng phía trái có box khác phạm vi; cần phóng lớn và so với định nghĩa nhóm. Ở frame 14 crosswalk đã mất khỏi ảnh; cần đối chiếu frame 12–14 để xác định outside.
- Nguồn ann1 c01 đã khởi tạo từ draft, ann1 c03 từ XML v1 và được sửa; ann3 c03 đã sửa lại. Không thể coi các số đo là IAA của ba bản độc lập từ đầu.

## Ứng viên team-gold

Đã tạo `cvat_export/team_gold_candidate/` với manifest SHA-256. c01 dựa trên ann1 official, thêm track crosswalk từ ann2 v1 (track 1 thành track 5). c03 khởi tạo từ ann1 official, sau đó đã sửa box biển track 5, điều chỉnh biên crosswalk và cố định keyframe; xem `RA_SOAT_TEAM_GOLD.md` và manifest. Hai bản là **ứng viên**, chưa phải team-gold chính thức: cần kiểm 20 frame và ba bất đồng chính, chú ý tính đầy đủ của các lớp, ID, outside, occlusion và thuộc tính. Metadata task vẫn mang tên task ann1 vì giữ nguồn XML; không được suy diễn là export task team-gold riêng.

Không dùng hai ứng viên làm mốc độc lập để đo IAA, vì chúng được tạo từ chính các bản annotator.
