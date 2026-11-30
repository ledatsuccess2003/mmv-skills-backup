# Kiểm tra OUT → Movement → Movement 2 → Material

## Hiểu đúng luồng

Theo người dùng: OUT có thể được tạo để Sales báo giá dù chưa cấp hàng; copy sang Movement để kiểm tra; chỉ phần được xác nhận ghi giảm thật mới chuyển Movement 2 để Material tính tồn. Tên sheet thực tế có thể là `Movement `, `Movement 2`, `Movement (2)` hoặc khác. Phải đọc header và công thức từng file, không áp tên cứng.

Người dùng cần điều tra cách xử lý lịch sử tại Movement trước khi chuyển Movement 2: những dòng ex-stock, note khác, giảm Qty, đổi mã hoặc bị bỏ để Closing không âm. Đây là đối tượng điều tra, KHÔNG là SOP được phép lặp lại. Không kết luận note là nguyên nhân loại dòng hoặc chủ ý gian lận chỉ vì tương quan.

## Audit đầy đủ

1. Lập manifest mọi tháng trong phạm vi, đường dẫn, thời điểm/hash, tên sheet, số dòng đọc, file lỗi/không truy cập. Không báo 100% khi còn tháng/sheet/dòng chưa đọc được.
2. Giữ dữ liệu thô cả OUT, Movement, Movement 2, Material và mọi remarks/comment/note/màu có ý nghĩa. Preserve số phiếu đầy đủ, ngày, mã, tên, ĐVT, Receipt/Issue, job, vessel, nguồn sheet/row. Ảnh màu chỉ hỗ trợ, không chứng minh xuất thật.
3. Ghép theo loại phiếu+số đầy đủ+job+SKU+ĐVT+Qty+nguồn dòng; dùng multiset hoặc phân bổ dòng để không mất dòng trùng hợp lệ. Tách exact match, missing M2, only M2, changed Qty/code/unit/job, duplicate và ambiguous. Matching gần đúng chỉ tạo candidate để review.
4. Tổng hợp mọi note nguyên văn, kể cả rỗng, biến thể ex-stock, viết tắt, màu, ghi chú bên cạnh. Mỗi dòng có khóa chứng từ và link nguồn. Không chỉ liệt kê danh sách code duy nhất vì một code có thể được xử lý khác ở các phiếu.
5. Kiểm code trùng Material, mã orphan, sai ĐVT/whitespace, thiếu cache, phạm vi SUMIF kéo thiếu, nhập muộn, điều chuyển, trả lại/reversal. Không gộp khác đơn vị thành tổng vật lý.
6. Tái dựng biến động và Closing theo mã/ĐVT/cutoff trên bản báo cáo riêng. Bảng tác động phải cho biết mỗi dòng bị loại/sửa làm Issue thay đổi bao nhiêu. Nếu chạy tình huống “đưa lại dòng”, ghi rõ giả định và tránh tính hai lần.
7. Phân biệt: “không chuyển sang M2” đã quan sát; “nếu chuyển thì âm” tính toán có điều kiện; “đã xuất thật” cần bằng chứng vật lý/chứng từ; “cố tình né âm” là động cơ chưa thể khẳng định từ Excel.

## Workbook đầu ra

Theo yêu cầu, có raw evidence, toàn bộ đối chiếu dòng, bảng missing/changed/only-M2/ambiguous, note nguyên văn, tổng hợp từng tháng và mã+ĐVT, tác động tới Material và mục cần xác minh. Số input phải phân loại hết, ghi rõ một-nhiều và cặp chưa chắc. Nguồn từng dòng phải truy lại được. Không sửa inventory nguồn, không tự xóa dòng hoặc lập phiếu bù.

## Quy tắc kiểm soát được đề xuất

Xuất thật không được biến mất vì làm tồn âm. Thiếu tồn phải xác minh nhận hàng chưa ghi, sai mã/đơn vị/kỳ, tồn đầu và ghi nhận thực tế. Nếu chỉ báo giá thì gắn trạng thái riêng, không giảm tồn. ex-stock là chữ nguồn, không phải mặc định “không trừ kho”. Bất kỳ loại trừ nào cần lý do nghiệp vụ, chứng cứ và người duyệt.
