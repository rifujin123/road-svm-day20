# Guideline v1 — DỰ THẢO NỘI BỘ, CHƯA ĐƯỢC COACH DUYỆT

**Trạng thái:** Chưa gửi form, chưa có mã CR hoặc phê duyệt. Bản này chỉ chuẩn bị cho nhóm rà; không thay thế guideline đã phê duyệt. Gốc: `guideline_v0.md`, `guideline_v1_draft.md`, `cvat_labels.json`, `DU_THAO_FORM_COACH.md`.

**Phạm vi:** 10 clip × 20 frame; hai clip chung c01, c03. Năm lớp thể hiện không gian xe chạy, tín hiệu điều khiển và vùng qua đường bị che.

| Lớp | Hình / thuộc tính | Quy tắc v0 giữ lại |
| --- | --- | --- |
| lane | Polyline; style, color | Bám tim vạch; các nét đứt cùng vạch giữ ID và thứ tự điểm. |
| drivable | Polygon | Bám mặt đường nhìn thấy; dừng trước lề, dải phân cách, vùng gạch chéo. |
| traffic_light | Rectangle; color động | Ôm từng đầu đèn nhận diện được; giữ ID khi đèn đổi màu thật. |
| traffic_sign | Rectangle; group | Ôm mặt từng biển, tách biển phụ khi nhận diện được. |
| crosswalk | Polygon | Bao cụm sọc cùng lối sang đường còn nhận diện được. |

**Track và thuộc tính:** Bắt đầu khi đủ bằng chứng; occluded nếu bị che một phần nhưng còn nhận diện; outside từ frame đầu mất hẳn. Nối ID nếu chắc cùng vật; đặt keyframe và rà nội suy. Dùng unknown khi chưa rõ thuộc tính; off chỉ khi xác nhận đèn tắt.

**Ngoài phạm vi:** Người, xe, đèn pha, phản quang, chữ/GPS chèn, gương và xe quay, quảng cáo, vạch dừng và mũi tên. Không suy đoán vùng bị che.

**Đề xuất A — chưa duyệt, chưa có CR:** c01/011, c06/020. Bám vỏ đầu đèn; loại bộ đếm/quầng sáng khi tách được. Nếu bị lóa không rõ ranh, ghi ca và chờ quyết định, không lấy quầng sáng làm biên. Rà c01 đèn 1–3, c06 đèn 3–5; chưa kết luận tất cả cần sửa.

**Đề xuất B — chưa duyệt, chưa có CR:** c02/011–020. Chỉ nối lại ID vạch sau xe che khi hướng, vị trí tương đối và thứ tự làn đều phù hợp; thiếu bằng chứng thì track mới và ghi ca. Rà lane c02 1–2.

**Đề xuất C — chưa duyệt, chưa có CR:** c03/008–014. Bao sọc còn nhận diện, không nhập vạch dừng hoặc kéo polygon vào thân xe; occluded khi che một phần, outside từ frame đầu không nhận ra. Rà crosswalk c03 ID 1.

**Sau phản hồi coach:** Ghi mã form và quyết định thật vào changelog; chỉ khi được duyệt mới chốt quy tắc và cập nhật bản chính thức. JPG 001 tương ứng frame XML 0.
