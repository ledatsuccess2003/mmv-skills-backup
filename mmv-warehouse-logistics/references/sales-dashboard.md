# Dashboard hàng supply cho Sales và Bidding

Các mục dưới đây là yêu cầu sản phẩm trong chat, không chứng minh đã deploy/cấu hình xong. Kiểm source, backend, domain và trạng thái live trước báo hoàn thành.

## Nội dung và dữ liệu

Giao diện sáng, chữ lớn, logo công ty, danh sách mã–tên–số lượng–ĐVT và HSD nếu có; không giá tiền. Nhãn danh sách “Danh sách các hàng supply”; nội dung đồng hành Sales AND Bidding. Có biểu đồ dựa mã hàng và trạng thái, không cộng đơn vị khác nhau thành một tổng Qty; không bịa lịch sử biến động từ một snapshot.

Nguồn là sheet Hàng quan trọng. Quy tắc mới nhất: Qty hiển thị = max(0, Qty gốc), nhưng giữ Qty gốc và cảnh báo cho admin; không ghi 0 đè Excel/database gốc. Số lỗi/rỗng/mơ hồ không được âm thầm thành 0. HSD rỗng là chưa có, không tự bịa. Nhiều lô phải giữ HSD/lô, không lấy một ngày cho tất cả.

Admin phải đăng nhập trước khi thấy vùng paste/upload và quyền công bố. Mật khẩu đã xuất hiện trong chat không đưa vào skill, client bundle, log hay ZIP; dùng secret server-side, hash/session và rate limit phù hợp. Không hỏi lại/gửi công khai mật khẩu trong báo cáo.

Paste Excel hoặc upload PDF: đọc bảng, preview mã–tên–ĐVT–Qty–HSD, số dòng/lỗi, xác nhận trước publish. PDF nhiều trang/wrapped text/OCR cần review, không hứa chính xác tuyệt đối. Sự kiện publish thành công mới ghi updated_at phía server (hiển thị Asia/Ho_Chi_Minh), người cập nhật/phương thức/version; không lấy giờ mở trang hoặc chọn file làm giờ công bố. API phải xác thực cả server, không chỉ ẩn nút.

Publish dùng storage dùng chung có tính bền vững và transaction/atomic update, không chỉ localStorage. Khi lỗi giữ bản đã công bố trước; chống upload trùng, cache cũ, thay đồng thời; có rollback và backup. Test từ browser Sales khác thấy phiên bản mới và timestamp sau refresh/poll. Excel local D: không tự truy cập được từ Vercel; tự đồng bộ cần connector/agent có quyền riêng. Không dùng timer frontend thay thế kết nối dữ liệu.

Lịch hiển thị người dùng yêu cầu: 09:00 thứ Hai và thứ Năm. Đây là lịch vận hành dự kiến, không chứng minh có scheduler hoặc admin đã cập nhật đúng giờ. Tách “lịch dự kiến”, “lần cập nhật thành công gần nhất”, “dữ liệu quá hạn”. Không tự tạo automation khi chỉ sửa nội dung.

## Link nội bộ và hướng dẫn

Nút file tồn đầy đủ/Rental/Viking Exchange phải hiện đường dẫn và nút copy, tự copy khi người dùng bấm nếu quyền clipboard cho phép; fallback chọn text và báo đúng kết quả. Nội dung: “Mến mời quý anh chị truy cập vào đường dẫn File Explorer:”. Đường dẫn D: là thư mục nội bộ trên máy có OneDrive, không là link web truy cập công khai. Máy Sales có thể khác root; không hứa bấm mở được trên mọi máy.

Có nút ? hướng dẫn ban đầu: cách tìm/lọc, hiểu tồn tham khảo, HSD, copy path, lần cập nhật và liên hệ kho. Disclaimer theo yêu cầu: danh sách để tham khảo chào hàng; trước xuất bán vẫn theo quy trình công ty và kiểm QC. Còn tồn không đồng nghĩa đã reserve, đạt QC hoặc sẵn giao. Câu chúc Sales có thể dùng khi được yêu cầu, không thay thông tin kiểm soát.

## Verify và bảo mật

Không public dữ liệu công ty chỉ vì người dùng muốn URL. Xác nhận phạm vi truy cập/team, bảo vệ deployment phù hợp. GitHub/Vercel/database: không lưu token/secret vào repo; tích hợp/gói trả phí/điều khoản do người có quyền chấp nhận. Sau sửa cần build/deploy đúng project và kiểm flow login→import→preview→publish→Sales read, Console/Network, dữ liệu âm/lỗi, timestamp và persistence. Không nhận domain warehousemmv/warehousemermaid đã có khi chưa kiểm.
