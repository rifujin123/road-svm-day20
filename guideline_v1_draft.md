# Đề xuất chỉnh guideline v1

**Điều phối form:** `quangts2531`. **Cập nhật guideline và changelog sau phê duyệt:** `truonggiangbg00-ctrl`. Ba đề xuất dưới đây đang ở trạng thái dự thảo.

| Đề xuất | Bằng chứng | Quy tắc v0 | Quy tắc đề xuất | Track cần rà khi được duyệt |
| --- | --- | --- | --- | --- |
| 1 · Cụm đèn và bộ đếm | `c01/011`, `c06/020` | Ôm đầu đèn thực | Đặt cạnh box theo vỏ của từng đầu đèn. Bỏ ô số và quầng sáng khi chúng tách được khỏi vỏ. | `traffic_light`, c01 ID 1–3, c06 ID 3–5 trong bản nháp. |
| 2 · Nối ID sau xe che | `c02/011–020` | Nối lại khi chắc cùng vật | Yêu cầu hướng vệt sơn và thứ tự làn so với vạch liền kề cùng phù hợp trước khi nối. Ghi điểm mất hẳn và điểm xuất hiện lại. | `lane`, c02 ID 2, đặc biệt quanh lúc bus rời bên phải. |
| 3 · Mép crosswalk bị che | `c03/011–015` | Bao vùng sọc cùng lối qua | Chốt hai đầu theo cụm sọc còn nhận biết, không nối polygon vào vạch dừng. Đặt `outside` khi hết bằng chứng trên ảnh. | `crosswalk`, c03 ID 1, đoạn cuối track. |

Mã form và phản hồi coach sẽ được điền vào `edge_cases.csv` và `changelog.md` sau khi có phản hồi.
