# Đổi mã và đối chiếu chốt kho MMV

Dùng quy trình này khi thay mã trên OUT, bổ sung phiếu còn thiếu vào Movement, chuyển ghi chú kỳ sau, lọc Movement 2 hoặc kiểm số tồn cuối kỳ. Đọc file mới nhất được chỉ định và làm trên bản sao.

## Đổi mã và đồng bộ đúng dòng

1. Chốt phạm vi kỳ theo yêu cầu và tiêu đề phiếu. OUT có thể chứa chứng từ lưu từ nhiều tháng, còn Movement chỉ chứa kỳ đang chốt. Khi yêu cầu gắn với chốt một tháng, chỉ thay mã cho phiếu thuộc kỳ đó, trừ khi người dùng yêu cầu rõ ràng thay cả lịch sử. Lấy đúng mã, tên và ĐVT của mã thay thế từ Material. Nếu ĐVT không tương đương, cần đối chiếu quy đổi trước khi đổi mã. Kiểm đủ tồn mã mới nếu người dùng yêu cầu ghi giảm trên Movement 2.
2. Đọc OUT theo số phiếu đầy đủ (gồm cả hậu tố), job (kể cả hậu tố chữ), mã, ĐVT và Qty. Đếm số lần xuất hiện của từng khóa. Coi Qty trống là một trạng thái riêng: vẫn đồng bộ dòng và mã, không tự đặt Qty bằng 0 hay 1. Nếu tiêu đề Việt và Anh lệch số phiếu, dùng số có chứng cứ khớp Movement hoặc nguồn chứng từ khác và ghi rõ ngoại lệ.
3. Ghép những dòng khớp toàn khóa trước. Với các dòng còn dư hai phía, kiểm xem SIV, mã, ĐVT và Qty có khớp nhưng đổi job hay không. Khi chỉ có một cặp đáng tin cậy, sửa job theo OUT thay vì thêm dòng trùng. Nếu có nhiều ứng viên, dùng tên tàu, ngày và vị trí trên phiếu để kiểm; giữ ngoại lệ nếu chưa đủ chứng cứ. Chỉ bổ sung các dòng thật sự thiếu và giữ nguyên các dòng nhập.
4. Thay mã trên OUT và Movement, giữ Qty và đơn vị chứng từ với quy đổi ĐVT tương đương như `pc`/`pcs` và `m`/`mtr`. Nếu người dùng yêu cầu mã thay thế phải được ghi giảm kho, bỏ ghi chú loại trừ trên đúng các dòng đổi mã và đưa chúng trở lại Movement 2, kể cả các dòng vốn đã bị loại. Dùng tên mới nguyên văn Material. Kiểm toàn bộ phát sinh theo mã mới và xác nhận không còn dòng thuộc phạm vi bị gắn nhầm ex-stock hay ghi chú chuyển kỳ.

## Ghi chú chuyển kỳ và chọn nguyên dòng

- Dùng các nhãn loại trừ người dùng đã xác nhận, mặc định thường là `ex-stock`. Khi có yêu cầu, thêm nhãn chính xác như `trừ vào tháng 12`. Áp dụng ngoại lệ theo job đầy đủ trước khi đổi Remark. Ví dụ, chuyển ghi chú sang ex-stock trừ một job thì chỉ đổi ở các job còn lại, giữ nguyên câu ghi chú trên job ngoại lệ và loại cả hai nhóm khỏi Movement 2 nếu người dùng yêu cầu. Không đụng dữ liệu kỳ sau khi chỉ chốt kỳ hiện tại.
- Thay đổi chữ Remark giữa hai nhóm cùng bị loại không đổi Issue. Tính lại từ các dòng Movement 2 dự kiến trước khi xử lý phần âm. Nếu cần chọn nguyên dòng để bù phần âm theo yêu cầu, chọn tổ hợp Qty đủ bù và nhỏ nhất, ưu tiên giữ các dòng vừa bổ sung và bảo vệ các dòng có ghi chú khác hoặc mã người dùng yêu cầu ghi giảm. Không tự tách một phiếu, sửa Qty hoặc tạo giao dịch chỉ để Closing về 0. Nếu số dư dương có từ nguồn hoặc không thể khớp 0 theo nguyên dòng, báo cụ thể.
- Dựng hai Movement 2 từ cùng tập dòng giữ lại trong Movement, theo thứ tự giao dịch gốc. Bản nháp dùng số hàng Movement làm tọa độ và để trống cả dòng bị loại. Bản chốt chỉ chứa dòng giữ lại và không có hàng trống xen giữa, từ hàng dữ liệu đầu đến hàng cuối. Cập nhật vùng lọc/định dạng có điều kiện/tọa độ cửa sổ khi hàng dịch. Giữ ô gộp, kiểu số, chiều cao và phần in của phiếu.

## QC độc lập trên file đã lưu

1. Mở lại file giao. So OUT và Movement theo đa tập khóa, tính cả Qty trống có mã. Kiểm thêm tên mô tả, ngày, tàu, SIV đầy đủ và các job đã sửa. Báo dòng thiếu hoặc thừa theo số phiếu, hàng, mã và Qty. Không kết luận theo tổng Qty hoặc dựa vào bản ghi của quá trình tạo file.
2. Lấy Movement trừ đúng tập Remark đã xác nhận. So tất cả cột và thứ tự với Movement 2, kể cả dòng nhập và cờ tiêu hao. Kiểm hai bản có cùng giao dịch giữ lại, vị trí trống trong bản nháp trùng đúng hàng đã loại, và bản chốt liền hàng. Đối chiếu tổng Issue bằng phép tính `Movement − ex-stock − nhóm chuyển kỳ = Movement 2` khi cả hai nhóm cùng bị loại. Tổng cột này chỉ dùng đối chiếu kỹ thuật vì gồm nhiều ĐVT.
3. Cộng lại Receipt theo mã từ Movement và Issue theo mã từ Movement 2. So với cột Receipt/Issue và `Closing = Beginning + Receipt − Issue` theo từng mã. So thêm tổng cột đã lưu, kiểm mã xuất/nhập thiếu trong Material, mã âm và lỗi công thức. Nếu ô tổng Beginning có #N/A do dòng trống cuối sheet còn công thức tra cứu, phân biệt lỗi tổng với kết quả từng mã. Khi được giao kiểm tra sau bàn giao, chỉ đọc và báo kết quả; nếu gửi đường dẫn, nói rõ đó là bản đã giao hay bản mới đã sửa.
4. Báo cáo kèm phải truy lại được số phiếu, mã cũ/mới, Qty, dòng OUT/Movement, vị trí nháp, job và Remark. Ghi số dòng thêm, sửa job, phục hồi từ nhóm loại, loại vào từng nhóm; nêu Closing còn dương/âm và ngoại lệ trong nguồn.

Chạy `python scripts/check_stock_close.py file.xlsx --siv-prefix 2611 --exclude ex-stock --exclude "trừ vào tháng 12" --draft nhap.xlsx` để QC độc lập. Thay `2611` và các nhãn theo kỳ. Công cụ đọc kết quả công thức đã lưu, không ghi file và không thay bước kiểm nguồn số liệu của tồn đầu.
