# Rà theo thời gian c07 và c09

Đã xem overlay tất cả 20 frame/clip, cùng ảnh gốc c07 frame 5, 10 và c09 frame 5, 10; đối chiếu trạng thái shape trong XML. Kết quả chi tiết 31 dòng trong `qc_temporal_c07_c09.csv`.

- c07 lane 1/2: có bằng chứng cùng dải vạch qua chuỗi; 8 mẫu được cập nhật **rà thời gian một phần**, chưa phải QC pass toàn diện vì biên và che khuất cần rà sát.
- c07 lane 3: vạch mờ, điểm đầu gần xe máy; tiếp tục chờ kiểm hình và occlusion.
- c09 lane 8: ID liên tục, nhưng line kéo gần về cạnh dưới vượt đoạn sơn thấy được; cần xác nhận quy tắc nối vạch đứt trước khi sửa hoặc đánh đạt.
- c09 lane 9 và polygon drivable: màu tối/vùng tách nhánh chưa đủ bằng chứng để kết luận đủ chính xác trên overlay.

Không thay đổi XML. Ảnh overlay để local `raw/qc_temporal_*` vì có thể chứa thông tin riêng tư/GPS. Không dùng kết quả rà một phần để nâng số QC pass.
