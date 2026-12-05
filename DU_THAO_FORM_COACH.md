# Dự thảo câu hỏi gửi coach

Trạng thái: **chưa gửi, chưa có mã form hoặc phê duyệt**. Dùng ảnh đã che mặt, biển số và GPS nếu đính kèm. Frame XML tính từ 0.

## 1. Phân biệt đầu đèn và bộ đếm

- Bằng chứng: c01 ảnh 011; c06 ảnh 020; EC-01, EC-06.
- Quy tắc hiện tại: box đầu đèn thực, không bao bộ đếm.
- Đề xuất: bám vỏ từng đầu đèn; loại bộ đếm và quầng sáng khi tách biệt được.
- Cần coach xác nhận: khi ánh sáng và vỏ hòa lẫn, dùng ranh nào? Ảnh hưởng các track traffic_light liên quan trong c01, c06.

## 2. Nối ID vạch sau khi bị che

- Bằng chứng: c02 ảnh 011–020; EC-02.
- Quy tắc hiện tại: chỉ nối khi chắc cùng đối tượng.
- Đề xuất: kiểm hướng vạch và thứ tự làn trước/sau che; khi không đủ bằng chứng thì không tự suy đoán.
- Cần coach xác nhận: mức bằng chứng tối thiểu để nối ID; ảnh hưởng track lane c02.

## 3. Mép crosswalk và thời điểm outside

- Bằng chứng: c03 ảnh 011–015; EC-03; các XML ann2/ann3 bất đồng.
- Quy tắc hiện tại: bao cụm sọc của cùng lối qua, đánh dấu kết thúc khi không còn nhìn thấy.
- Đề xuất: dựa trên vùng sọc còn nhận diện được, không nhập vạch dừng; đặt outside khi không còn bằng chứng.
- Cần coach xác nhận cách xử lý sọc bị xe che toàn phần và thời điểm outside; ảnh hưởng track crosswalk c03.


## Bản điền theo đúng trường của Google Form

Các mục dưới đây là **dự thảo để người được giao chép vào Form của lớp**, không phải bản đã gửi. `cr_id` do Form tự sinh; `status` và `coach_note` do coach điền. Chưa có mã hay phê duyệt. Tên người gửi điền theo người thực sự gửi; tên nhóm/link ảnh bổ sung từ lớp. Bằng chứng ảnh cần được che biển số, mặt người và GPS trước khi đưa ra ngoài thư mục nhóm.

### Form A · Đèn/bộ đếm bị lóa

- **team / proposer:** điền mã nhóm và tên người thực sự đề xuất.
- **evidence:** `c01`, XML frame 10, JPG `day20_c01_011.jpg`; `c06`, XML frame 19, JPG `day20_c06_020.jpg`; EC-01, EC-06.
- **current_rule:** box bám đầu đèn thực; bộ đếm và quầng sáng ngoài phạm vi khi tách biệt được.
- **problem:** ở c01 đèn track 1, vùng sáng phía trên bị lóa; không xác định chắc là bộ đếm hay một phần vỏ đèn. Hai cách hiểu sẽ tạo box khác nhau và ảnh hưởng so sánh IoU.
- **proposed_rule:** chỉ bao phần vỏ đầu đèn có thể nhận diện liên tục; nếu bộ đếm tách biệt, để ngoài. Khi lóa khiến ranh vỏ không nhận diện được, đánh dấu ca cần rà thay vì dùng quầng sáng làm biên.
- **impact:** rà tối đa 6 track `traffic_light` đang có trong hai bản working c01 (ID 1–3) và c06 (ID 3–5); con số là tập cần rà, không khẳng định cả 6 track phải sửa.
- **status / coach_note / cr_id:** chưa có.

### Form B · Nối track vạch sau khi xe che

- **team / proposer:** điền mã nhóm và tên người thực sự đề xuất.
- **evidence:** `c02`, XML frame 10–19, JPG `011–020`; EC-02, vùng xe buýt che phía phải.
- **current_rule:** chỉ nối lại ID khi có đủ căn cứ cùng một vật; mất hoàn toàn thì outside.
- **problem:** khi vạch lộ lại, có thể nối theo khoảng cách gần nhất hoặc coi là vạch mới; hai cách gây khác ID.
- **proposed_rule:** nối ID cũ chỉ khi cả hướng nét, vị trí tương đối với vạch liền kề và thứ tự làn trước/sau che cùng phù hợp; nếu thiếu bằng chứng thì mở track mới và ghi ca.
- **impact:** rà 2 track lane c02 working (ID 1, 2), tập trung track 2; chỉ số track cần sửa chưa được xác định.
- **status / coach_note / cr_id:** chưa có.

### Form C · Mép crosswalk khi bị xe che / ra khỏi ảnh

- **team / proposer:** điền mã nhóm và tên người thực sự đề xuất.
- **evidence:** `c03`, XML frame 7–13, JPG `008–014`; EC-03. Ứng viên đã chỉnh biên ở frame 7–10; trạng thái occluded 7–11 đã có sẵn; frame 13 outside.
- **current_rule:** bao cụm sọc cùng lối qua trong phần nhận diện được; khi mất hẳn khỏi hình thì outside.
- **problem:** mép polygon có thể cắt phần sọc còn nhìn thấy hoặc kéo vào nắp xe khi vạch đi xuống mép ảnh; có bất đồng thời điểm kết thúc giữa các bản.
- **proposed_rule:** biên bao phần sọc còn nhận diện được, không gộp vạch dừng và không kéo vào thân xe; occluded khi xe che một phần nhưng còn nhận diện, outside tại frame đầu không còn nhận ra cụm.
- **impact:** rà 1 track crosswalk c03 working (ID 1), đối chiếu các bản overlap và candidate; có thể ảnh hưởng các frame 7–13.
- **status / coach_note / cr_id:** chưa có.

Sau khi gửi, ghi mã thật, link/ảnh đã xử lý, quyết định thực tế và ngày duyệt vào `edge_cases.csv`/`changelog.md`; chỉ đưa thay đổi đã duyệt vào guideline v1.
