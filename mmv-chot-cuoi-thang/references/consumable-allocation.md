# Phân bổ vật tư tiêu hao cho job service bè và chốt tháng

Áp dụng khi lập/sửa phiếu CONSUMABLE MATERIAL, phân bổ theo số bè/chi phí, đánh dấu tiêu hao, đồng bộ OUT–Movement–Movement 2 hoặc lập kiểm đếm Closing. MMV Warehouse có đầy đủ năng lực này; bản trong skill chốt tháng dùng độc lập. Cập nhật từ yêu cầu và kết quả làm việc đến 23/11/2026.

## 1. Phạm vi và căn cứ cho phép

- Phân biệt số xuất có chứng cứ với phân bổ tiêu hao ước tính. Người dùng đã giải thích tiêu hao tại công ty có thể không xác định được chính xác cho từng job và cho phép tự giảm/phân bổ OUT. Trong nhiệm vụ được cho phép đó, thực hiện trên bản riêng, ghi rõ ước tính và giữ nhật ký; không hỏi lại từng Qty chỉ vì không có chứng cứ tiêu hao riêng cho từng job.
- Sự cho phép này không tự mở rộng thành quyền sửa mọi kỳ hoặc ghi đè file công ty. Đọc yêu cầu hiện tại, chọn đúng file mới nhất, ghi hash/thời điểm, bảo toàn bản nguồn. Không biến số ước tính thành xác nhận xuất thật hay biên bản kiểm kê.
- Khi có file mới: so schema và giao dịch mới; ghép thay đổi đã duyệt theo phiếu đầy đủ + job + mã + đơn vị + lần xuất/dòng gốc. Không chép đè nguyên sheet từ bản cũ, không dùng chỉ số hàng cũ. Dòng ghép không duy nhất phải kiểm tra bằng ngày/tên/Qty và chứng từ.
- Nghiên cứu nhân viên cũ theo kỳ/mẫu người dùng yêu cầu. Ví dụ yêu cầu tháng 1–8/2026 và năm 2025 thì không lấy tháng 10 do người dùng xuất làm chuẩn cũ. Đếm bè bằng số nhận diện khác nhau trong cùng phạm vi job; phân biệt Service/Supply và job có nhiều phiếu. Không đếm lặp một bè qua nhiều phiếu. Chưa tìm thấy bè ≠ job có 0 bè.

## 2. Định mức chi phí theo số bè

Mặc định nghiệp vụ đã được người dùng chỉ định dưới đây; yêu cầu mới hơn có ưu tiên. Tính toàn bộ phiếu tiêu hao của cùng job, không cấp trần riêng cho từng phiếu rồi cộng vượt trần job.

| Bè đã service/job | Khoảng VND/bè | Khoảng tổng trước VAT |
|---|---:|---:|
| 1–3 | 180.000–250.000 | số bè × khoảng đơn giá |
| 4–8 | 160.000–200.000 | số bè × khoảng đơn giá; 8 bè tối đa 1.600.000 |
| Từ 9 | 130.000–180.000 | số bè × khoảng đơn giá, đồng thời tối đa 2.500.000/job |

- Job ít bè phải thấp hơn job nhiều bè. Khoảng 2–2,5 triệu chỉ phù hợp job đủ nhiều bè và vẫn phải nằm trong khoảng theo số bè. Trần cũ 7,5 hoặc 8,5 triệu không thay thế trần cuối 2,5 triệu của nhiệm vụ này.
- Chọn mức giữa khoảng làm điểm xuất phát. Phân bổ theo nhóm sử dụng hợp lý: bảo hộ, vệ sinh, băng keo/đóng gói, cọ/sơn/keo, đánh dấu; rải các mã hợp lý theo tính chất job. Không máy móc mỗi job một đơn vị mọi mã; không đẩy giá trị bằng một vật tư đắt mà không có cơ sở sử dụng.
- Dùng số lượng phù hợp ĐVT/đóng gói. Không chia lẻ cuộn, đôi hoặc chai chỉ để khớp tiền nếu nghiệp vụ không cho phép. Mã, tên Anh và ĐVT chuẩn theo Material; giữ tên nguồn có xung đột để kiểm tra, không tự đổi mã gần giống.
- Hàng chưa có giá: xuất ít trong phạm vi ước tính được cho phép; theo dõi riêng. Không nhập giá 0, tự bịa giá rẻ hoặc coi phần chi phí thiếu giá đã nằm trong trần. Nếu cần dự phòng chi phí, ghi rõ giả định và nguồn riêng.
- Giá theo đúng PO, mã, quy cách, ĐVT và VAT; phiếu IN/remarks số PO giúp xác định ánh xạ. Chuyển hộp/cuộn/đôi/mét chỉ khi có hệ số được chứng minh. MMV10120080 từng được người dùng xác nhận 250.000 VND/cuộn cho nhiệm vụ tháng 10/2026; không coi đó là giá vĩnh viễn hoặc giá mọi lô.
- Sau phân bổ, kiểm **cả cận dưới và cận trên** từng job. Nếu không thể đáp ứng vì thiếu số bè/giá, quy cách nguyên đơn vị, thiếu tồn hay xung đột trần, báo đúng phần chưa đạt; không gọi mọi job đạt chỉ vì tổng có giá dưới trần.
- Mục tiêu giảm tồn (ví dụ còn 25%, 20%, 15%, 5%) là mục tiêu phụ theo mã, sau tính phù hợp và ngân sách job. Ghi rõ mẫu số: Closing trước điều chỉnh hay Beginning + Receipt. Không âm thầm đổi mẫu số; tỷ lệ xuất + tỷ lệ tồn không khớp 100% phải nêu rõ. Không sửa Receipt/Beginning để đạt tỷ lệ.

## 3. Thứ tự nhập và xóa dòng

1. Lập nhật ký cũ/mới theo phiếu/job/mã/ĐVT, số dòng nguồn và lý do. Sửa Qty ở **OUT trước**. Dòng không còn xuất phải xóa nguyên dòng trong bảng vật tư của phiếu, rồi đánh lại STT 01, 02…; không để dòng trống hoặc dòng Qty=0 thay cho việc bỏ hàng.
2. Đồng bộ nguyên dữ liệu phiếu tiêu hao đã sửa sang Movement: số phiếu đầy đủ kể cả hậu tố, ngày, mã, tên, ĐVT, Qty, job, tàu. Không giảm thêm/đổi thành 0 chỉ ở Movement.
3. Tiêu hao đã phân bổ phải được sao nguyên sang Movement 2. Không tự gắn ex-stock cho phần này. Nếu có note ex-stock từ nguồn, kiểm tra căn cứ và yêu cầu hiện tại trước khi bỏ note; không âm thầm áp quy tắc tiêu hao lên các dòng khác.
4. Nếu người dùng có cột “Vật tư tiêu hao”, tìm header thực tế ở cả hai sheet (tháng 10 từng ở N). Đánh đúng `x` cho **dòng thuộc phiếu CONSUMABLE MATERIAL**, không đánh theo mã toàn sheet: cùng mã có thể xuất trong phiếu sửa bè, Supply hoặc job khác.
5. Nếu nhiều loại phiếu dùng chung SIV, phải thêm job/mã/nguồn dòng để phân biệt. Một bản ghi thiếu trong Movement/M2 chỉ được bổ sung từ phiếu OUT đã xác định, và phải ghi nhật ký; không tự thêm dòng chỉ để tổng khớp.
6. Các giao dịch khác: ex-stock được giữ nguyên Qty trong Movement, loại đúng dòng khỏi Movement 2 theo căn cứ/người dùng đã xác nhận. Bản chốt xóa nguyên dòng, các giao dịch liên tục. Chỉ tạo bản nháp có khoảng trống **trong Movement 2** khi người dùng yêu cầu để xem vị trí; OUT của cả nháp/chốt vẫn không có dòng trống giữa vật tư.

## 4. Giữ đúng form — bài học từ lỗi thực tế

- Dùng workbook mới nhất làm mẫu cho mọi sheet: font, cỡ chữ, căn lề, chiều rộng cột, chiều cao dòng, viền đen, màu, ô gộp, filter, vùng in, chữ ký, sheet ngoài phạm vi. Không dựng lại toàn workbook bằng form Excel chung.
- Xóa/chèn hàng phải dịch đúng row dimensions, merged ranges, cell references, conditional formatting, filter/print area, page breaks và vùng tiêu đề/chữ ký. Giữ ngắt khoảng giữa **hai phiếu**, chỉ bỏ khoảng trống phát sinh **trong danh sách mặt hàng**. Không áp chiều cao 15 hay header 45 cho toàn bộ workbook; sao đúng chiều cao/kiểu theo dòng mẫu và loại dòng. Tên dài cần wrap/chiều cao phù hợp, không để chữ bị che.
- Đã xảy ra lỗi bảng định dạng `cellXfs` chỉ có 905 mục nhưng `cols/col@style` sau lưu trỏ tới 919. Excel có thể sửa file rồi mất viền/căn lề trên cả IN và các sheet chưa chủ ý sửa. Kiểm tra **mọi style index ở cell, row, column**, không chỉ cell.style_id. So style_id giữa hai file không chứng minh cùng hiển thị.
- Khi cần giữ chính xác form của workbook phức tạp, ưu tiên cơ chế giữ nguyên phần OOXML không đổi: styles, theme, shared strings, cols, workbook relationships, hình và sheet không sửa. Nếu vá XML, kiểm tên sheet→relationship→part thực tế, không mặc định sheet4=OUT; shared-string indices phải khớp gói nguồn, ô thêm dùng inline strings hoặc bảng shared strings đúng. Tạo/copy style chỉ khi hợp lệ, không sao nguyên column-dimension object mang style index từ workbook khác.
- Xác minh file đã đóng/lưu và mở lại. Đối chiếu cấu trúc và hiển thị các phiếu đầu/giữa/cuối, phiếu có dòng dài, phiếu ngay sau dòng xóa, OUT và IN, hai Movement; kiểm border đen, font/cỡ, chiều cao, tên/Qty không bị che. Không được gửi “đã chuẩn 100%” dựa duy nhất vào kiểm tra kiểu ô hoặc số dòng. Nếu không có công cụ render/Excel phù hợp, nêu chính xác phần đã kiểm và phần chưa xác minh, thay vì nhận đã kiểm trực quan.

## 5. QC dữ liệu và Closing trước khi giao

- Mở **đúng bản đã lưu**. So đa tập từng dòng theo `(SIV, job, code, tên, ĐVT, Qty)`; kiểm thêm ngày/tàu/ghi chú theo nguồn. Giữ số lần xuất trùng hợp lệ. Đối chiếu nguyên phạm vi phiếu và các dòng thừa/cờ x, không chỉ giao của tập mã hoặc tổng Qty — cách lọc đó có thể giấu dòng bỏ sót.
- Với tiêu hao: OUT = Movement = Movement 2; không thiếu/thừa, không ex-stock sai. Nếu yêu cầu cờ x: số x phải đúng số dòng tiêu hao ở mỗi Movement, và không có x ở dòng ngoài phạm vi. Kiểm STT liên tục và không có hàng rỗng xen giữa.
- Giao dịch ngoài phạm vi phải được giữ nguyên theo đa tập và theo định dạng; các sheet ngoài phạm vi không thay đổi. Ghi khác biệt nguồn mới và thay đổi áp vào, không ghi đè chỉnh sửa mới của người dùng.
- Kiểm tổng Receipt/Issue và bất biến ex-stock **theo tập dòng đã loại thực tế**. Note ghép như `Xuất bù t 5(ex-stock)` không thuộc bộ lọc đúng bằng `ex-stock`; không tự nối note hoặc xóa note gốc. Chênh 2 từng đến từ note ghép, không phải cứ thấy lệch là bịa thêm ex-stock.
- Material phải được tính lại từ công thức thực tế sau đổi Qty. Đọc cả công thức và cached values; `fullCalcOnLoad` không chứng minh kết quả lưu sẵn đã mới. Từng có 41 mã giữ Closing cũ sau sửa OUT/Movement. Khi đánh giá tồn hoặc xuất PDF, tính lại bằng engine phù hợp; nếu tính theo công thức được hỗ trợ phải xác minh đúng tiêu chí SUMIF và lưu rõ cách tính. Giữ công thức, cập nhật kết quả lưu sẵn/tổng trên bản sao khi cần, rồi mở lại so số.
- Công thức thường: Closing = Beginning + Receipt − Issue; Receipt từ Movement, Issue từ Movement 2. Dò đúng header/cột từng file. Để tính tồn của một mã phải tính **mọi giao dịch của mã**, không chỉ dòng x. Kiểm mã trùng, mã nhận không có trong Material, ĐVT khác, nguồn số âm, phạm vi công thức thiếu, các số dạng text và ngày khác kỳ. Không gán Receipt vào mã gần giống.
- Nhật ký cũ/mới phải phân biệt dòng nguồn và dòng hiện tại sau xóa/chèn. Báo kết quả đếm thực tế của nhiệm vụ, không hardcode con số tháng 10. Kết quả ví dụ: bản tháng 10 đã duyệt có 18 phiếu/333 dòng; khi áp lên nguồn mới cần xóa 22 dòng OUT, bổ sung 2 dòng Movement và 3 dòng Movement 2 từ OUT; mỗi sheet có x=333. Đây là mẫu kiểm soát, không phải định mức mọi tháng.
- Lần thử QC rộng hơn ngày 23/11 tìm thấy trong bản tháng 10 hai dòng không có trong OUT tiêu hao hiện tại: `(2610021-2, WO26-1227, MMV1003020, Qty 20)` và `(2610044-17, WO26-1245-1, MMV1003017, Qty 2)`, có ở cả Movement/M2 nhưng không được đánh x. Lọc chỉ các mã còn trong OUT hoặc chỉ dòng x đã bỏ qua chúng. Phải liệt kê dòng chưa phân loại của cùng phiếu/job và kiểm nguồn; không gọi toàn bộ phạm vi khớp chỉ vì 333/333 dòng được chọn khớp, và không tự xóa dòng chưa phân loại khi nhiệm vụ chỉ yêu cầu kiểm tra/cập nhật skill.

### Công cụ đọc-only đi kèm

Chạy `scripts/check_consumable_sync.py <file.xlsx> --prefix <tiền_tố_phiếu_kỳ> --require-flags --json <báo_cáo.json>` khi cần QC phiếu tiêu hao và cờ x; bỏ `--require-flags` nếu không yêu cầu cờ. Script tìm header/tên sheet, đọc OUT, đối chiếu đa tập tên/mã/ĐVT/Qty/job, STT, khoảng trống và các dòng cùng SIV/job chưa phân loại. Tiền tố phiếu chỉ là bộ lọc, không thay xác minh ngày/kỳ. Exit 1 nghĩa QC chưa đạt; không bỏ lỗi để lấy nhãn “passed”. Script không sửa file và không chứng nhận định mức chi phí, tính lại công thức, tồn vật lý hay hiển thị Excel; những bước đó vẫn phải làm riêng. Cần Python có openpyxl; dùng runtime có sẵn của môi trường.

## 6. Báo cáo A4 và kiểm đếm

- Chi phí: theo từng job/phiếu và số bè, Qty × giá/unit; tổng phần có giá, số dòng/mã thiếu giá, cận dưới/trên và phần chưa xác minh. Không cộng Qty khác đơn vị thành một tổng vật lý.
- Kiểm đếm: lấy Closing đã tính lại của Material; bảng có STT, mã, tên Anh, tên Việt, ĐVT, Closing, giá/unit, thành tiền và ô ghi số đếm thực tế. Tên Việt dịch theo Material, không tự thay tên bằng hàng khác từ PO.
- Danh mục kiểm đếm là hợp các danh mục/phiếu được yêu cầu, phải nêu tiêu chí. Không cứng số mã thành 37–45; tháng 10 từng có 54 mã do gồm danh mục tiêu hao và các dòng x. Giá chưa có để trống/“Chưa có”, không coi là 0; tách phần cần xác minh quy cách, tiền trước/sau VAT và cơ sở giá. Giá PO tham khảo không tự là giá kế toán bình quân/FIFO.
- Khổ A4, chọn hướng giấy phù hợp, căn lề và header lặp; chữ đủ đọc, viền rõ, không cắt hàng/chữ/tổng. Render PDF cuối và kiểm từng trang, số trang/khổ giấy và chữ tiếng Việt trước khi gửi. Giao Excel/PDF đúng số bản người dùng yêu cầu, link tải tới file thật với tên phiên bản rõ để tránh mở bản cũ.
