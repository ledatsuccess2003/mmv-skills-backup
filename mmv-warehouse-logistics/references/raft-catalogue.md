# Danh mục phụ tùng service bè và vị trí kho

## Nguồn chuẩn và tên hàng

- Mã, tên Anh, ĐVT chuẩn = nguyên văn Material của kỳ người dùng chọn, kiểm header thật. Không sửa chính tả, hoa/thường, quy cách hoặc space có ý nghĩa để đẹp hơn. Dò normalized được nhưng giá trị giao phải theo nguồn.
- Một mã nhiều dòng khác tên/ĐVT không được lấy first-match im lặng: liệt kê conflict và hỏi/đánh dấu. Mã không có Material không tự thay bằng mã gần giống. Ghi tên từ nguồn khác là “tham khảo/chưa có Material”, ĐVT chưa rõ để xác nhận.
- Nếu kỳ mới bị khóa, báo giới hạn và nguồn fallback cụ thể từng mã. Bản 14/10/2026 dùng ưu tiên Material09/2026 rồi tra ngược 2026/2025; VIK1038214 chưa tìm thấy lúc đó. Đây không phải kết luận mã không tồn tại vĩnh viễn.
- Bản Việt dịch sát nghĩa ngành phao bè, giữ thuật ngữ gốc khi thiếu nghĩa: painter, bowsing, davit, PRV, canister, socket… Không suy hình dạng/chức năng từ tên chung. Tên dịch là cột phụ, không thay code/name/unit master. Cần ảnh/OEM để xác nhận tương thích.

## Hãng bè và chứng cứ

Nhóm theo VIKING, DSB, YULONG, FUJIKURA, RFD, ZODIAC và hãng khác thực có trong nguồn; một sheet/hãng theo yêu cầu. Giữ thứ tự form đã cung cấp, bổ sung có truy nguồn. Xuất hiện trong voucher hoặc mẫu request không chứng minh là BOM bắt buộc, dùng được mọi model/capacity hay phải cấp đủ mỗi lần service.

Tách nguồn: xuất đã ghi sổ; OUT ghi rõ hãng; suy hãng từ cùng voucher/sticker; mẫu request; sticker. Giữ model, capacity, serial và mọi mâu thuẫn sticker hãng khác. Không tự nâng suy luận thành chuẩn kỹ thuật. Số lượng lịch sử không là định mức mặc định.

## Vị trí và form in

File vị trí Viking: đọc cả cột vị trí thật, dù header có thể ghi QTY; xem dữ liệu, không đoán theo header. Ghép exact SKU, giữ vị trí và ghi chú riêng. Nhiều vị trí cùng mã cần phân biệt lô/khu vực; conflict báo review. Hãng khác để trống theo yêu cầu, không tự fill qua chỉ vì chung SKU.

Ghi chú “15 năm thay/lần”, “hết lấy O-ring khác” chưa được kiểm chứng không thành quy định hay quyền thay thế. Mỗi mã có ảnh thật, khu/kệ/tầng/ô và trạng thái kiểm đếm khi người dùng xác nhận, không giả ảnh.

Bố cục tham chiếu: A4 ngang, hai khối mã–tên–ĐVT–vị trí–nguồn. Có bản tiếng Anh riêng vẫn giữ bố cục, vị trí và code. Thiết lập print area/page breaks, font đọc được, wrap/row height và kiểm PDF native. Không ép số trang bằng chữ quá nhỏ; nhiều có thể cần hơn 2 trang nếu đã giải thích. Mỗi sheet in đúng hãng, không sót/nhân đôi SKU ngoài ý muốn.

Một nguồn vị trí được chỉnh (ví dụ master cột O trong workbook đã giao), sheet in liên kết theo ID ổn định, không theo số dòng dễ lệch khi sort. Không tạo hai bảng cùng được gọi là nguồn vị trí chính. Test sửa vị trí và sort rồi restore trên bản riêng; kiểm mã–tên–ĐVT–vị trí vẫn cùng record, không link ngoài.
