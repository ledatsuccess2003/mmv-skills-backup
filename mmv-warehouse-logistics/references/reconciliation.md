# Đối chiếu tồn và Hammar

## Material khác Movement 2

Không chỉ trừ hai tổng rồi đoán. Ghi rõ file/thời điểm, tổng hiển thị, công thức tổng SUM/SUBTOTAL/AGGREGATE, filter và hidden. SUBTOTAL có thể chỉ tính dòng đang lọc; chỉ so cùng phạm vi/cutoff và đơn vị. Số tổng nhiều unit chỉ dùng checksum, không phải số lượng vật lý đồng nhất.

Đọc J/K Material và H/I Movement thực tế: range SUMIF/SUMIFS, sheet link, điều kiện mã/Ngày, reference kéo thiếu/ghi đè, mã trùng Material, mã Movement không có danh mục, whitespace/NBSP, số/mã dạng text, Qty text, dấu phân cách, manual calculation, cached cũ, filter, duplicate entries. Bảo toàn mã nguồn; normalized matching chỉ phục vụ dò, không tự gộp mã khác.

Tạo bảng từng mã: Material row/Receipt/Issue, Movement rows/Receipt/Issue, delta M−Movement; dòng không khớp, công thức liên quan, nguyên nhân có bằng chứng. Mỗi dòng Movement phải được chứng minh góp vào Material 0/1/n lần. Tổng delta mã + missing rows phải giải thích đúng delta đầu cột. Đọc OUT/IN nếu cần phân biệt thiếu voucher với thiếu journal.

Trong ảnh lịch sử: 29,429−29,414=15 Receipt, Issue 16,571.5 bằng nhau; ảnh trước đó có delta khác. Không lấy ảnh các thời điểm khác nhau làm bằng chứng cùng snapshot; phải đọc file hiện tại read-only.

## DO đã giao nhưng chưa xuất

1. Khóa cutoff kiểm kê, mã/model/unit/serial chính xác và số đầu/tăng/giảm/chốt. Tìm chứng từ từ đầu năm tới cutoff, không bỏ Service/Exchange/Supply. Chỉ rental có HRU cũ đi kèm được loại theo yêu cầu người dùng, nhưng replacement HRU mới cho rental cần chứng cứ riêng, không loại theo tên job mù quáng.
2. Lập manifest mọi file/thư mục tháng: DO Excel/Word/PDF/scan, RO, WO, cert, attachments và revision. Tìm biến thể Hammar/Hama/H20/HRU/hydrostatic release và mã. Mở bảng và từng ô phù hợp; OCR nếu chỉ ảnh. Không chỉ search filename hay chữ H20.
3. Ghép DO→WO→OUT→Movement→Movement 2→Material, các tháng 1–9 (hoặc cutoff được giao). Phân biệt chưa có OUT, OUT chưa vào Movement, Movement ghi sai mã và xuất trùng. DO và voucher cùng nghiệp vụ không tính hai lần. Revision/DO hủy chưa giao không tính giao thật.
4. Báo từng file/sheet/row/page, ngày, WO/DO, mã, model/serial, Qty DO, Qty voucher, Qty journal, thiếu bao nhiêu, chứng cứ giao ký nhận và mức chắc chắn. “Không thấy” phải kèm phạm vi đã tìm và file đọc lỗi/chưa có.
5. Chưa có signed delivery hoặc chứng cứ stock ownership thì là candidate, không kết luận mất cắp hay tự lập phiếu bù. Cần tài liệu xác nhận, kiểm kê/điều chỉnh được duyệt nếu không thể xác định xuất job.

## Case quan trọng: VIK1017759

Người dùng xác nhận Hammar H20 without shackle, cuối tháng 9/2026 Excel 13, thực tế 11, thiếu 2. Tháng 10 xuất 4 là nghiệp vụ KHÁC, không lấy để giải thích thiếu tháng 9. HLX và HRU khác không phải mã này; kiểm model + catalogue + serial, không đồng nhất mọi H20 RX với VIK1017759.

WO25-1266/DO25-1266-1 từng bị đề xuất trong điều tra trước; người dùng đã bác bỏ vì HRU khác. KHÔNG tái dùng làm đáp án hay nguyên nhân đã xác minh. Chỉ xem lại khi có bằng chứng mới chứng minh đúng model/mã và giải thích được lời bác bỏ. Tình trạng thiếu 2 CHƯA ĐƯỢC giải quyết chắc chắn trong chat. Serial từng nêu trong giả thuyết không phải chứng cứ đủ để booking.

Vấn đề ngày: người dùng nói “năm 2006” trong bối cảnh 2026; xác nhận theo nguồn và cutoff, không tự quét một năm khác rồi kết luận.
