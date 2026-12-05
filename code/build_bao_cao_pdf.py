from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import simpleSplit
from reportlab.lib.pagesizes import A4, landscape

pdfmetrics.registerFont(TTFont('Segoe','C:/Windows/Fonts/segoeui.ttf'))
pdfmetrics.registerFont(TTFont('SegoeBold','C:/Windows/Fonts/segoeuib.ttf'))
navy=HexColor('#14283d'); teal=HexColor('#007e80'); muted=HexColor('#506174'); light=HexColor('#eaf5f3')
def text(c,x,y,s,size=10,font='Segoe',color=navy,maxwidth=None,leading=None):
 c.setFont(font,size);c.setFillColor(color)
 lines=simpleSplit(s,font,size,maxwidth) if maxwidth else [s]
 for line in lines:
  c.drawString(x,y,line);y-=leading or size*1.4
 return y

def panel(c,x,y,w,h,title,body):
 c.setFillColor(light);c.roundRect(x,y-h,w,h,8,fill=1,stroke=0)
 yy=text(c,x+15,y-23,title,12,'SegoeBold',teal)
 for s in body: yy=text(c,x+15,yy-6,s,10,'Segoe',navy,w-30,14)-7

def make_guideline():
 c=canvas.Canvas('guideline_v0.pdf',pagesize=A4);w,h=A4
 c.setTitle('Guideline v0 - Road/SVM Day 20')
 c.setFillColor(teal);c.rect(0,h-7,w,7,stroke=0,fill=1)
 y=text(c,40,h-44,'GUIDELINE v0',22,'SegoeBold');y=text(c,40,y-2,'Nhãn phần tử đường trên video | 10 clip × 20 frame',11,'Segoe',teal)
 y=text(c,40,y-10,'Hai clip chung: c01 và c03. JPG 001 tương ứng frame XML 0.',9,'Segoe',muted)
 y=text(c,40,y-8,'Lý do chọn 5 lớp: mô tả không gian xe chạy, tín hiệu giao thông và vùng qua đường thường bị che.',9,'Segoe',navy,w-80,12)
 rows=[('lane','Polyline; style, color. Bám tim vạch; các đoạn đứt cùng vạch giữ ID.'),('drivable','Polygon. Bám mép đường thấy được; dừng trước lề, dải phân cách, vùng gạch chéo.'),('traffic_light','Box; color động. Ôm đầu đèn; giữ ID khi đèn thực đổi màu.'),('traffic_sign','Box; group. Ôm từng mặt biển, tách biển phụ khi nhận diện được.'),('crosswalk','Polygon. Bao cụm sọc cùng lối qua đường trong phần còn nhận diện.')]
 y-=12
 for i,(a,b) in enumerate(rows):
  c.setFillColor(light if i%2==0 else HexColor('#f7f9f9'));c.rect(40,y-31,w-80,31,fill=1,stroke=0)
  text(c,48,y-13,a,9,'SegoeBold');text(c,145,y-13,b,8.6,'Segoe',navy,w-195,11);y-=31
 y-=15;y=text(c,40,y,'Vòng đời track',12,'SegoeBold')
 y=text(c,40,y-2,'Bắt đầu khi đủ bằng chứng. Occluded khi bị che một phần nhưng vẫn nhận diện; outside tại frame đầu mất hẳn. Chỉ nối lại ID khi chắc cùng vật. Đặt keyframe quanh thay đổi và rà nội suy.',9,'Segoe',navy,w-80,12)
 y-=10;y=text(c,40,y,'Thuộc tính và vùng ngoài phạm vi',12,'SegoeBold')
 y=text(c,40,y-2,'Chỉ đổi màu khi đèn thay đổi thật; unknown khi chưa rõ thuộc tính, off khi xác nhận đèn tắt. Bỏ qua người, xe, phản quang, vạch dừng, mũi tên, quảng cáo, chữ/GPS, gương và thân xe quay.',9,'Segoe',navy,w-80,12)
 y-=10;y=text(c,40,y,'Ba frame thử quy tắc',12,'SegoeBold')
 y=text(c,40,y-2,'c01/011: đèn và bộ đếm; c02/016: vạch sau xe buýt; c08/011: vùng gạch chéo và biển.',9,'Segoe',navy,w-80,12)
 y-=12;text(c,40,y,'Dùng cvat_labels.json; tiếp tục đối chiếu Road v2.0 của lớp trước khi chốt.',8,'Segoe',muted)
 c.save()

def slide(c,i,title,sub):
 w,h=landscape(A4);c.setFillColor(white);c.rect(0,0,w,h,stroke=0,fill=1)
 c.setFillColor(teal);c.rect(0,h-7,w,7,stroke=0,fill=1)
 text(c,42,h-53,title,25,'SegoeBold');text(c,42,h-78,sub,11,'Segoe',muted)
 c.setStrokeColor(HexColor('#d2dfe3'));c.line(42,40,w-42,40)
 text(c,42,22,'DAY 20  |  BẢN TIẾN ĐỘ · HOLD · 05/12/2026',8,'Segoe',muted)
 c.setFont('SegoeBold',9);c.setFillColor(teal);c.drawRightString(w-42,22,f'{i}/5')
 return w,h

def make_present():
 c=canvas.Canvas('present.pdf',pagesize=landscape(A4));c.setTitle('Road/SVM Day 20 - Báo cáo tiến độ')
 w,h=slide(c,1,'Dữ liệu và pre-label','10 clip giao thông Việt Nam, 20 frame mỗi clip')
 panel(c,42,h-110,365,230,'Dữ liệu và nguồn',[
  '10 clip, 200 JPG, rộng 1280 px; overlap: c01 và c03.',
  'Ngày 05/12/2026, cả 10 trang nguồn hiển thị Creative Commons - Ghi công.',
  'Năm lớp: lane, drivable, traffic_light, traffic_sign, crosswalk.'
 ])
 panel(c,425,h-110,365,230,'Model c06 và phép ghép track',[
  'YOLO26n: so với draft, 10 track đầu có 0 cặp giống, 3 cặp khác và 7 không ghép.',
  'So với working: 0 cặp giống, 4 cặp khác, 6 không ghép; phụ thuộc bảng ID.',
  'Chưa có bản model sau sửa được xác minh; không coi track không ghép là vật bị xóa.'
 ])
 c.showPage();w,h=slide(c,2,'Quy trình và phân vai','Vai trò theo bảng phân công của nhóm')
 panel(c,42,h-110,365,245,'Chuỗi thực hiện',[
  'Nguồn và frame → guideline v0 → pre-label → gán và đo đồng thuận.',
  'Đối chiếu ca khó → đề xuất form → round 2 → QC và quyết định.',
  'Round 2 đổi sang kiểm chéo; một số bước gần đây có AI hỗ trợ.'
 ])
 panel(c,425,h-110,365,245,'Thành viên phụ trách',[
  'quangts2531: trưởng nhóm, guideline, c10, tổng hợp.',
  'rifujin123: dữ liệu, ann1, c02/c04 và reviewer vòng 2.',
  'lamtrunghieu03: ann2, c05/c06 và pre-label.',
  'nguyenminhduc221202-ops: ann3, c07/c08 và IAA.',
  'truonggiangbg00-ctrl: reviewer, c09 và changelog.'
 ])
 c.showPage();w,h=slide(c,3,'Đồng thuận v0 → v1','So sánh theo frame cùng lớp; các bản và nguồn được lưu riêng')
 panel(c,42,h-110,365,230,'Micro F1: mốc ann1 cố định',[
  'Ann1 official so với ann2: c01 v0 78,92% → v1 79,57%.',
  'Ann1 official so với ann2: c03 v0 41,67% → v1 40,94%.',
  'Đây là so với một mốc cố định, không phải IAA v1 đủ ba cặp.'
 ])
 panel(c,425,h-110,365,230,'Giới hạn và bước tiếp theo',[
  'Ann1 đã khởi tạo từ bản có sẵn; ann3 c03 từng sửa. Không khẳng định ba bản độc lập từ đầu.',
  'Cần đủ v1 đúng vòng để đo F1, kappa, ID switch và flicker theo cùng cặp và clip.',
  'Hai XML team-gold đang là ứng viên, chưa chốt.'
 ])
 c.showPage();w,h=slide(c,4,'Hai ca khó và form','Ba đề xuất đã soạn; chưa có mã hoặc phản hồi coach')
 panel(c,42,h-110,365,230,'Ca 1: c01 đèn / bộ đếm',[
  'Frame JPG 011: ánh lóa khiến biên đầu đèn và bộ đếm chưa rõ.',
  'Đề xuất bám vỏ đèn nhận diện được; không lấy quầng sáng làm biên.',
  'Đã soạn nội dung Form A; cần gửi kèm bằng chứng đã xử lý riêng tư.'
 ])
 panel(c,425,h-110,365,230,'Ca 2: c03 crosswalk',[
  'JPG 008–014: xe che vạch; mép gần sát nắp xe và vạch ra khỏi ảnh.',
  'Đề xuất bám phần sọc nhận diện, occluded khi che một phần và outside khi mất hẳn.',
  'Đã soạn Form C; chưa có quyết định coach.'
 ])
 c.showPage();w,h=slide(c,5,'Quyết định và bài học','Trạng thái tại thời điểm soạn báo cáo')
 panel(c,42,h-110,365,230,'HOLD',[
  'QC 116 nhãn-frame: 86 đạt phạm vi mẫu, 29 chờ, 1 đã sửa chờ rà. Mẫu còn thiên lệch.',
  'Cần quyết định coach, guideline v1, chốt team-gold và hoàn thiện gói nộp.',
  'Round 2 chưa đủ mọi cặp; không suy rộng tỷ lệ lỗi từ mẫu có chủ đích.'
 ])
 panel(c,425,h-110,365,230,'Bài học',[
  'Nguồn pre-label chung có thể làm số đồng thuận cao; phải ghi rõ nguồn từng bản.',
  'Đổi keyframe có thể làm CVAT nội suy khác: cần nhập/xuất và rà lại.',
  'Chuẩn bị sẵn bằng chứng và quy tắc cụ thể giúp coach xử lý ca khó.'
 ])
 c.save()


make_guideline();make_present()
