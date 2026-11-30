# QA / acceptance tests cho thực thi skill

## Kho

- Phiếu có mã+Qty nhưng STT trống: vẫn nhận đúng dòng; title/signature không thành hàng.
- Cùng mã xuất 2 dòng hợp lệ: giữ cả hai, duplicate-detection theo nguồn, không bỏ một dòng.
- Material code trùng 2 dòng hoặc Movement code orphan: chỉ ra row và số chênh, không sửa tự động.
- SUBTOTAL trên filter khác SUM toàn bộ: giải thích phạm vi, không kết luận thiếu kho chỉ từ totals.
- Chỉ yêu cầu điều tra: hash nguồn trước/sau bằng nhau; không Excel save/recalculate file nguồn.
- Thay Movement: tất cả sheet ngoài phạm vi, cấu trúc và công thức liên quan phải được kiểm tra; xlsm macro không mất.
- Lọc ex-stock mới: chỉ hai ô code/name màu vàng, header/tổng/scroll bình thường, clearing filter hiện lại dữ liệu.
- Hammar: tháng 9=13/11; tháng10 issue4 và WO25-1266 HRU khác không được chọn làm đáp án.
- Service có vật tư mới phải xét; rental HRU cũ đi kèm không là issue mới; SIT chưa biết không tự booking.

## In/import

- DO26-0703 ví dụ lịch sử 27 items Qty72; FASSMER 8 goods Qty16 sau loại CO/Export Declaration. Kiểm lại nếu file revision khác; tổng nhiều unit chỉ checksum.
- Mọi item/source words tồn tại, đúng thứ tự/Qty/Unit; 1/item vs per-unit khác số labels và Qty/label.
- True 60×50mm có full FASSMER description/ArtNo/Unit/Qty và không overlap; input dài hơn báo lỗi chứ cắt.
- A4/A5/A6 native đúng MediaBox; A4 imposed đúng2A5/4A6 mỗi mặt; landscape/portrait và duplex sheet count đúng.
- Fields title hoặc value rỗng không hiện; recipient preset edit không mất; sender cố định theo mẫu.
- Mọi trang render được, tiếng Việt không lỗi, line/grid/footer rõ, nét cắt đúng mm. In thước chuẩn100mm tại100% để kiểm printer thực tế.
- Upload Excel/DOCX/text PDF/scan/image vào cả4 modes, review trước apply; unknown weight/package không bịa; errors không dùng dữ liệu cũ.
- Initial/edit preview tự chạy, typing debounce, không auto-download; immediately download sau edit chờ mới; compare blob bytes preview/download; page/zoom không regenerate; invalid Qty phục hồi.

## Trước giao

- Catalogue Anh: code/name/unit đối chiếu Material đúng kỳ, conflict/missing không first-match im lặng; source fallback ghi rõ. Test vị trí và sort không gắn sang mã khác; hãng khác vẫn trống nếu người dùng yêu cầu.
- Audit âm: mọi input row có trạng thái đối chiếu, missing/only-M2/changed/ambiguous tách riêng, note giữ nguyên; không quy động cơ từ việc thiếu dòng.
- Dashboard: âm→0 chỉ ở view Sales; source vẫn âm; null/error không thành0. Login trước import; publish server-side atomic; browser khác thấy version và updated_at thành công; lỗi giữ snapshot cũ.
- Skill portable: không chứa mật khẩu/token, dữ liệu tồn gốc hoặc chuyện nhân sự riêng; link tương đối tồn tại; helper read-only không đổi hash; ZIP có một folder skill và giữ assets/agents/scripts cần thiết.

Mở lại file thật, kiểm list/count/totals/geometry, render và nhìn mẫu dài nhất/đầu/cuối/multi-page. Link tồn tại và usable. Nêu rõ chưa kiểm được printer thật, chưa đọc được file/RO/DO nào và giả định còn lại. Skill validation chỉ chứng minh bundle hợp lệ, không chứng minh mọi nghiệp vụ đã test trên mọi máy.
