# Vật tư tiêu hao, rental/exchange, workshop và forecast

## Vật tư tiêu hao

Kho không biết chính xác mọi vật tư cho từng job: tách direct issue có bằng chứng khỏi pooled consumption và ước tính. Khi người dùng đã cho phép tự giảm/phân bổ ước tính cho job service bè, thực hiện trên bản riêng theo [consumable-allocation.md](consumable-allocation.md), ghi nguồn/giả định và đồng bộ từ OUT; không hỏi lại từng Qty vì thiếu chứng cứ xuất thật của chính phương án ước tính đó. Không trình bày phân bổ ước tính thành xuất thật/kiểm kê đã chứng minh. Tồn thực tế = tồn đầu + nhập thật − xuất/tiêu hao thật; thiếu không có chứng cứ thì báo điều tra/điều chỉnh được duyệt.

Để nghiên cứu nhân viên cũ: đọc IN/OUT/Movement/Material tháng 1–7 hoặc 1–9 được yêu cầu, ghép WO+DO theo job Service/Supply/Exchange/Rental, equipment, capacity, số bè/thiết bị. Bao tay, WD40, keo, nhãn… chỉ tính đúng mã/đơn vị; không bịa định mức. Loại duplicate, trả lại, reversal. Báo nguồn và coverage cả job không có vật tư.

Thống kê n job, Qty/job và Qty/thiết bị, median/range/outlier, tháng, denominator, job type; nhóm chưa phân loại riêng. Mẫu ít không thành quy luật. Đề xuất drivers (giờ công, số thiết bị, độ bẩn, công việc) có log/duyệt, đối chiếu physical stock. Phân bổ chi phí kế toán khác số lượng xuất kho; không nhập proposal vào OUT khi chưa duyệt.

Giao Word hướng dẫn + Excel raw evidence/job/detail/pattern/proposal/open questions. Phiếu dự thảo ghi DỰ THẢO, phương pháp/nguồn/giả định. Người dùng có thể kiểm đếm và xác nhận trước booking. List kiểm đếm/mua hàng “chỉ tên tiếng Việt” thì không thêm English/code/giá nếu không được yêu cầu; tên kỹ thuật mơ hồ phải xác nhận, kẻ dòng rõ.

## Rental và Exchange

Không gộp hai nghiệp vụ:
- Rental: tài sản MMV cho thuê rồi RO nhận về; theo asset/serial, số lượng, customer/job, DO đi, RO về, ngày dự kiến/thực tế, tình trạng, service due, phụ kiện/HRU đi cùng, vị trí, billable days theo hợp đồng. Nhận về không phải nhập mua mới; HRU cũ đi kèm không là issue mới VIK1017759.
- Exchange: bè giao/nhận đổi; theo serial bè đi và bè về khác nhau, ownership, DO/RO, điều kiện swap, ngày, kiểm tra, service/repair, nhập/xuất phù hợp quy định thật. Không mặc định đã trả chỉ vì DO có chữ Exchange; phải có RO đúng thiết bị.
- Service: tài sản khách nhận vào→workshop→hoàn trả; phụ tùng/vật tư MMV thay mới tách khỏi chính thiết bị khách. Theo phiếu giao nhận, serial, WO, scope thực tế.

Tạo register riêng với trạng thái có chứng cứ, pending overdue, đối chiếu DO/RO cặp, phụ kiện trả thiếu, serial trùng, rental còn ngoài kho, exchange chưa nhận lại. Tối ưu bằng dashboard và danh sách việc cần làm, không sửa sổ tài sản/costing khi chưa được phép.

## Hàng dự án ngoài workshop

Mẫu: STT, ngày nhận, Job, PO, NCC, mã, tên hàng, SL nhận, SL đã cấp, SL còn, khu vực, phụ trách, lần kiểm cuối, ghi chú, ảnh minh họa. Embed ảnh thật trong ô/khung tương ứng, resize giữ tỷ lệ; không chỉ dẫn link ảnh dễ mất. Kiểm tra ảnh ở đúng dòng sau mở lại. Nhận trực tiếp cho job chưa nhập kho chính phải tách trạng thái, tránh tạo stock chính hai lần.

Case ảnh người dùng đã xác nhận dùng WO26-0969 theo nhãn thùng; không dùng handwriting không rõ để đổi job. Case này không áp dụng cho lô khác.

## HSD/forecast

Theo từng lô và qty, không một ngày HSD cho cả mã có nhiều lô. FEFO khi phù hợp; cảnh báo hết hạn/sắp hết/ngưỡng tồn, ngày tham chiếu rõ. Forecast dựa tiêu thụ sạch theo kỳ, lead time thực tế, safety stock, open PO đã xác nhận và tồn usable; lead time mặc định chỉ là tham khảo có thể sửa. Không đề xuất mua dựa tồn âm chưa điều tra.
