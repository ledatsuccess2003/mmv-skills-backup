# Tem, Packing List và PDF

## Lấy thông tin

Đọc PO/DO/list đúng thứ tự nguồn, giữ item như 3.1/3.2, description đầy đủ, Art No./P/N, Unit, Qty, PO/WO/DO. Catalogue Art No. không phải mã tồn kho. Không lấy Qty PO thành giao đủ khi chỉ giao một phần. Không đoán sender/receiver từ supplier.

Excel/CSV: header mapping và merged cells; Word DOCX: bảng/paragraph/ảnh; PDF text: xác nhận cột và dòng; scan/ảnh: OCR Anh+Việt và so nguồn. DOC cũ phải convert an toàn, không thực thi macro. Hiện review có nguồn sheet/page/row, cảnh báo số phân cách mơ hồ, Qty/Code chưa chắc và dòng chọn/bỏ. Xác nhận trước nhập thay dữ liệu.

CO và Export Declaration không tạo tem hàng cho case FASSMER; totals/terms/signature không là goods. Qty hàng khác số bản tem: mặc định 1 tem/item, thể hiện Qty lô. Khi dặn mỗi đơn vị một tem thì tạo đúng số Qty và Qty mỗi tem=1, Unit đúng nguồn. Không mặc định Pc nếu set/pcs/khác. Cho sửa số tem và Qty/tem riêng; Qty phân số không làm số bản lẻ.

## Bốn loại

1. Tem nhỏ: logo, Mermaid Maritime Vietnam Co., Ltd., ITEM, DESCRIPTION, ART NO nếu có, UNIT, QTY; optional PO/WO và 1–2 cột đổi tiêu đề. Lời cuối đã yêu cầu Art No trở lại, không theo lời “khỏi cần” cũ. True size 40×60, 50×50, 50×60, 50×70, 60×50, 70×50 mm hoặc custom.
2. Tem kiện lớn A4/A5/A6: chọn bình chữa cháy / cuộn cáp-hàng nặng / pallet. Thêm 3–4 dòng tự do cho hợp đồng, pallet/kiện, serial… chỉ hiện khi có title+value. Không tự suy mọi hàng nặng có yêu cầu xử lý giống nhau.
3. Packing List A4/A5/A6 (Letter chỉ nếu nguồn/yêu cầu): theo mẫu người dùng, sender cố định, recipient/attn/address, date, PO/WO/ref, package no, description, Qty/Unit, kích thước và net/gross theo mẫu, tổng đúng và chỉ dữ liệu thật, packing types, optional fields. Multi-page repeat header, không bỏ dòng.
4. Packaging Label A4/A5/A6: sender/logo cố định, To/address/attn, PO, WO, Package, dimensions (L×W×H), gross weight, contents, remark, optional fields. Hàng đợi nhiều item không lẫn recipient/job.

Mẫu công ty `.docx/.xlsx/.pdf` là authority về layout, không phải tự thiết kế thay toàn bộ. Đọc/render mẫu thật; nếu file không truy cập được, xin file lại, không tuyên bố giống mẫu chỉ từ tên. Tất cả 4 loại phải upload, review, chỉnh tay, chọn danh bạ và tải PDF được.

## Layout/khổ giấy

Tính nhất quán mm→pt (72/25.4) hoặc mm→pixel theo dpi. Measure text/wrap trước vẽ; dành vùng logo/header/footer, không chữ đè nét, không crop/ellipsis im lặng. Giữ mọi từ source description, chỉ normalize whitespace không đổi nội dung. Auto-fit có giới hạn chữ đọc được, thiếu chỗ báo rõ/khổ lớn hơn, không chặn 60×50 bằng một ngưỡng tùy ý khi thực tế đo vừa.

PDF A4=210×297; A5=148×210; A6=105×148 mm. Chọn native thì MediaBox là đúng khổ. Chọn in lên A4 thì 2 A5 mỗi mặt, 4 A6 mỗi mặt (do rounding ISO không coi chính xác diện tích 1/4). 4 trang A5 chỉ vừa 1 tờ A4 khi 2 mặt, không phải 4 A5 cùng một mặt ở nguyên kích thước. Orientation xoay trang/reflow phù hợp, không tự resize label mm. Duplex long/short-edge là option và driver phải bật tương ứng; PDF không ép phần cứng.

Nét cắt mảnh chung theo ô, không khung bo góc dư khó cắt. Chừa printer safe margin, không đặt đường cắt ngoài vùng in. In Actual size/100%, one PDF page/face; không Fit hoặc n-up thêm nếu PDF đã ghép. Có calibration ruler 100 mm và mẫu rectangles để đo bằng thước sau in.

## Xem trước đúng bản tải

Render chính PDF đã tạo, không HTML mô phỏng. Tự hiện ban đầu và debounce khoảng 650ms khi sửa; không tự tải. Revision mới làm PDF cũ vô hiệu; discard job cũ, queue mới. Download chờ current revision và reuse blob, không generate lại gây khác preview. Đổi page/zoom không rebuild. Dữ liệu invalid thì không cho tải file cũ, sửa đúng tự recover. Hiện rõ đang xử lý/lỗi, chọn được mọi trang. Không hứa kích thước thực trên màn hình bằng cm vì display zoom/DPI khác.
