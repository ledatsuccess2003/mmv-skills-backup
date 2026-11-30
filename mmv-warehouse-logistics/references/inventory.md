# IN/OUT, SIT và Movement

## Khảo sát trước khi nhập

Liệt kê tên sheet nguyên văn (kể cả dấu cách cuối). Đọc header, vị trí tổng, vùng công thức và print area. Cấu trúc cũ thường: Material F Code, G Description, H Unit, I Beginning, J Receipt, K Issue, L Closing; Movement A ITEMS, B SRV, C SIV, D DATE, E CODE, F DESCRIPTION, G UNIT, H RECEIPT, I ISSUE, J JOB CODE, K VESSEL, L REMAKS; header Movement dòng 4, dữ liệu dòng 5. Đây chỉ là gợi ý, phải xác nhận trong từng tháng.

SIT IN/SIT OUT: chưa có định nghĩa/cấu trúc xác minh trong chat. Tìm đúng sheet/chứng từ, đọc tiêu đề và quan hệ công thức; hỏi nếu không phân biệt được nhận/trả, sở hữu hoặc stock-in-transit. Không mặc định nhập vào kho chính.

## Trích phiếu

- Khối thường bắt đầu ISSUE VOUCHER-No hoặc RECEIVING VOUCHER-No, kết thúc trước phiếu kế tiếp. Giữ số gốc/hậu tố, ngày, người nhận/giao, supplier, job, vessel, liferaft/serial, remarks, row nguồn.
- Nhận dòng theo có mã hàng ở cột Code, KHÔNG đòi STT có số. Loại header, chữ ký, tổng và ghi chú; kiểm tra dòng có mã nhưng Qty rỗng/text, merge hoặc công thức.
- Không tự sửa số phiếu trùng/nhảy/khác tháng. Báo cả phiếu gõ sai tháng nằm giữa vùng cần xử lý; không âm thầm bỏ.
- Ngăn nhập trùng theo loại phiếu + số đầy đủ + mã + số dòng nguồn + Qty + job. Một mã xuất nhiều dòng không đồng nghĩa trùng; so sánh multiset, không dùng set làm mất dòng lặp.

## Ghi và tạo phiếu

- Giữ thứ tự nguồn OUT/IN, không tự sort theo ngày. STT từ 1 cho mỗi khối phiếu. Nếu nhập cả hai, OUT trước, IN cuối theo quy ước cũ trừ khi file/người dùng quy định khác.
- Receipt đi SRV+RECEIPT, Issue đi SIV+ISSUE; không nhập cùng hai hướng cho một nghiệp vụ. Giữ job/vessel/supplier theo cấu trúc thật.
- Chỉ nối phần chưa nhập nếu yêu cầu “sau phiếu X”; tìm khối cuối X, đối chiếu phần đã có. Không chạy script mặc định xóa sạch Movement.
- Copy style từ dòng cùng loại; bảo toàn kiểu ngày đang dùng nếu được yêu cầu, không đổi mã hoặc số phiếu sang số làm mất zero.
- Work Order là yêu cầu; DO/RO là chứng từ giao/nhận, voucher là ghi sổ. Không tự suy từ mọi dòng Service rằng không có vật tư: kiểm tra SOW, DO và vật tư thay thế.
- Cấp số mới bằng quy ước thực tế và số cao nhất hợp lệ của tháng/loại; giữ hậu tố theo thiết bị. Không áp đặt mẫu 2608N01 nếu file đang dùng kiểu khác.
- Quy tắc set pháo/thùng trong bối cảnh cũ: 1 set of 12 pcs = 12 pháo + 1 thùng IK355810; 4 set of 3 pcs = 12 pháo + 4 thùng. Chỉ áp dụng khi chứng từ xác nhận kèm thùng, đối chiếu mã Material hiện tại.

## ex-stock và lọc

Đọc [movement-audit.md](movement-audit.md) khi kiểm cách xử lý âm: chữ ex-stock hoặc note KHÔNG tự là căn cứ bỏ một dòng xuất thật khỏi Movement 2. Không giảm Qty đến 0 chỉ để Closing không âm. Luồng OUT có thể chứa báo giá, cần phân biệt trạng thái thực tế.

- Remarks ghi đúng `ex-stock` khi đã được yêu cầu; không tự áp dụng cho mọi xuất kho. “export” trong lời nói có thể là “ex-stock”: đọc ví dụ/ảnh, hỏi nếu ý nghĩa còn mơ hồ.
- Chỉ tô vàng ô CODE và DESCRIPTION của dòng tương ứng được phép đánh dấu, không tô cả hàng. Ghép theo chứng từ+job+mã+Qty+dòng, không tô mọi lần xuất cùng mã.
- Lọc riêng lô MỚI đã làm, không gom ex-stock cũ. Với sheet khác (kể cả “50 sheet” chưa rõ tên), xác nhận đúng sheet và phạm vi trước.
- Chỉ thay trạng thái AutoFilter; không dùng hide rows cố định, split hoặc freeze kỳ lạ để mô phỏng lọc. Header/tổng vẫn nhìn và cuộn bình thường. Không unhide cột/hàng có sẵn ngoài yêu cầu.
- Người dùng tự xóa dòng vàng ở Movement 2: KHÔNG xóa thay. Kiểm tra Material lấy từ đâu để ngăn ghi kép, nhưng giải thích/đề xuất trước, không chỉnh công thức ngoài phạm vi.
- Hướng dẫn hiện tất cả: Data > Clear xóa điều kiện lọc nhưng giữ mũi tên; Data > Filter tắt bộ lọc. Nếu dòng còn ẩn, phân biệt hidden thủ công trước khi unhide.

## Bảo toàn kỹ thuật

Load công thức để sửa (`data_only=False`); mở bản cached chỉ để đối chiếu. Không save bản `data_only=True`. Cache missing không phải zero. Openpyxl không tính công thức; chỉ recalculation trên bản được phép. Kiểm tra macro, images, external links, validations và Excel repair trước chọn công cụ.

Báo cáo riêng dùng snapshot giá trị DATA_MATERIAL/DATA_MOVEMENT và công thức nội bộ. Không tạo link ngoài hỏng; không xóa hoặc đổi link ngoài nguồn khi chỉ điều tra. Formula bắt đầu '=' là công thức thật trừ khi cố ý đặt text; chuỗi có #N/A không tự nó chứng minh file hỏng. Lỗi Excel thực cần kiểm tra data type/công thức/OOXML.

Trước/sau: so tên/thứ tự sheet, toàn bộ phạm vi ô (không cắt ở 30 cột hoặc min số dòng), values/formulas/style/merge/dimensions/filter/print setup/images khi liên quan. Đối với OOXML có thành phần không được thư viện bảo toàn, ưu tiên Excel native hoặc sửa part có kiểm soát trên bản sao. Không tuyên bố “0 khác biệt” nếu chỉ so value vài cột.
