# Theo dõi bè VIKING từ nhận kho đến giao đổi

Áp dụng khi cập nhật sổ Exchange theo tháng, truy nguồn bè thiếu trong sổ, hoặc đối chiếu bè giao đi và bè nhận về. Dùng serial từng bè làm khóa, cùng số phiếu, job, loại bè và kỳ phát sinh.

## Nguồn và trình tự

1. **Nhận từ nhà cung cấp hoặc thu hồi từ tàu.** Với DOC/chứng nhận, lấy `Type designation`, `Serial No.` và `Date of manufacture` cùng trang. Với RO, đọc từng dòng bảng, kể cả mục `Collect liferaft`, và lưu số RO, tàu, WO, tháng nhận, loại, serial và tháng sản xuất. Tách tháng nhận, tháng sản xuất và ngày kiểm định. Phiếu chỉ ghi tháng thì giữ độ chính xác đến tháng.
2. **Ghi đúng kỳ và vai trò của serial.** Khi RO là lần thu về kho, thêm mỗi bè vào một dòng của sheet tháng nhận, ghi nguồn RO/tàu ở cột ghi chú phù hợp. Giữ cột tàu/job giao đi và cột bè nhận đổi trống đến khi có phát sinh tương ứng. Nếu cùng RO có những bè khác, rà đủ toàn bộ bảng khi được giao cập nhật lô. Một serial có thể xuất hiện qua nhiều kỳ trong sổ theo dõi, nhưng chỉ có một dòng cho cùng lần nhận hoặc giao đi trong một kỳ.
3. **Truy nguồn khi DO xuất hiện trước trong dữ liệu đang xem.** Tìm serial trong cả cột serial giao và serial nhận trên các sheet, DO các năm được yêu cầu, RO và chứng nhận có liên quan. Tìm trong nội dung, không dựa vào tên file. Với Word `.doc` cũ có thể dò nội dung để lấy ứng viên rồi mở bằng Word ở chế độ chỉ đọc để xác nhận bảng và tên tàu. Đọc bảng theo hàng khi một dòng DO ghi nhiều serial. Báo phạm vi và tài liệu chưa đọc được nếu có. Chỉ điền tháng sản xuất khi đúng serial có nguồn rõ.
4. **Giao đổi và ghép bè nhận về.** Điền tàu và Job Order vào dòng của serial giao đi trong kỳ giao. Ghép DO–RO theo job và tàu, rồi theo loại/sức chứa. Có thể bỏ hậu tố đời như `E` khi đối chiếu loại tương đương có căn cứ, giữ nguyên tên loại trên chứng từ. Nếu nhiều bè cùng loại, kiểm cặp serial đã ghi trong sổ và xác nhận tháng sản xuất theo RO. Khi thiếu bằng chứng phân biệt, ghi rõ cặp chưa xác định thay vì mặc định thứ tự hai phiếu giống nhau. Điền serial và tháng sản xuất bè về ở `RETURNED RAFT` và `Mfg of OLD RAFT`. Ghi tình trạng hư hỏng có nêu trong RO.
5. **Xử lý DO chưa có RO.** Rà thư mục RO theo job, tàu và biến thể tên. Khi người dùng quy ước giao đổi thiếu RO là “Đổi mất luôn”, tô vàng toàn dòng trong phạm vi bảng, ghi đúng trạng thái và để cột bè nhận về trống. Nếu chưa có quy ước này, ghi tình trạng thiếu RO theo chứng từ hiện có. Khi đã tìm thấy RO, gỡ dấu “Đổi mất luôn” cũ trên đúng dòng được xác nhận và giữ các dấu khác. RO thu kho cho thấy nguồn nhận, còn tồn thực tế hiện tại phải đối chiếu lần giao đi sau đó hoặc kiểm kê.

## Cập nhật sổ và QC

- Nếu được chỉ định sửa một sheet tháng, giới hạn thay đổi ở sheet đó. Với bản chốt nối nhiều kỳ, giữ tháng nhận làm dấu vết lịch sử và xem lần giao đổi là nghiệp vụ của kỳ giao. Bè cùng lô chưa thấy DO được theo dõi riêng, giữ trạng thái đúng theo bằng chứng.
- Thêm liền sau STT cuối của bảng, giữ mẫu ngày dạng tháng/năm, kiểu ô serial, viền, công thức và bố cục. Mở rộng bộ lọc/vùng in khi thêm dòng, dời các ghi chú dưới bảng nguyên vẹn khi cần. Làm trên bản sao nếu mục tiêu là gửi lại file.
- Mở lại file giao để đối chiếu từng serial, loại, tháng sản xuất, RO/DO, tàu, WO, kỳ và STT. Đếm số bè trên chứng từ so với số dòng thêm hoặc ghép. Kiểm các dòng tô vàng, cặp nhận về, trùng theo kỳ và những sheet ngoài phạm vi.
