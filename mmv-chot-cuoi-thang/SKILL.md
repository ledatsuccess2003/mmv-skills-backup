---
name: mmv-chot-cuoi-thang
description: Chốt file tồn kho MMV theo tháng; đối chiếu OUT, Movement, Movement 2, Material; phân bổ vật tư tiêu hao theo số bè/ngân sách, cờ x, lọc ex-stock, giữ form và QC Closing; truy serial và đối chiếu nhận, giao đổi bè theo tháng.
---

# MMV chốt cuối tháng

Cập nhật năng lực phân bổ tiêu hao và bài học QC: 23/11/2026.

## Nguyên tắc

- Chỉ làm trên bản sao được người dùng chỉ định; không ghi file công ty khi chưa được phép rõ ràng.
- Khi người dùng cho phép phân bổ tiêu hao ước tính, sửa Qty trong OUT trước rồi đồng bộ; không yêu cầu chứng cứ thực cấp cho từng Qty của chính phương án ước tính đã được cho phép. Giữ nhật ký và không gọi đây là kiểm kê vật lý. Đọc [references/consumable-allocation.md](references/consumable-allocation.md).
- OUT là chứng từ nguồn. Movement giữ nguyên số phiếu đầy đủ, mã, đơn vị và Qty theo OUT; không đổi Qty thành 0 để né tồn âm. Kiểm tra cả dòng trùng, hậu tố phiếu và dòng có mã nhưng thiếu STT.
- Remarks `ex-stock` chỉ dùng khi có căn cứ hoặc người dùng xác nhận cho **dòng cụ thể**. Tồn âm không tự chứng minh ex-stock. Không nối `ex-stock` vào ghi chú sẵn có rồi lọc theo giá trị chính xác; giữ ghi chú gốc và báo cần quyết định.
- Movement 2 chứa những dòng Movement được ghi giảm kho. Dòng đã xác nhận `ex-stock` không chuyển sang Movement 2. Bản nháp để hàng trống để nhìn vị trí; bản chốt xóa nguyên hàng và đánh lại số dòng liên tiếp, không để khoảng trắng.
- Nếu phải giữ nguyên Qty Movement và chỉ loại nguyên dòng, một số Closing có thể dương hoặc vẫn âm; ghi kết quả thật, không tự bịa Receipt hoặc sửa Qty.

## Đối chiếu trước khi sửa

1. Ghi hash, thời điểm và tên sheet của file nguồn. Đọc cả công thức lẫn cached values; xác định Material lấy Receipt và Issue từ sheet nào.
2. Đối chiếu OUT→Movement theo SIV đầy đủ, mã, Qty, job và số dòng, dùng multiset để không mất dòng trùng hợp lệ. Báo sai khác; không tự xóa dòng chỉ vì không tìm thấy bằng một khóa chưa đủ.
3. Đối chiếu Movement→Movement 2 theo từng dòng, giữ nguyên các ghi chú nguồn và phân biệt `ex-stock` với `issue in Oct`, `Xuất bù` hay ghi chú khác.
4. Kiểm tra Receipt theo từng mã: tổng Movement có thể lớn hơn Material nếu mã nhận không tồn tại trong Material. Không tự gán mã gần giống.

## Tạo và kiểm tra bản nháp/chốt

- Bảo toàn OUT, IN và các sheet ngoài phạm vi. Giữ công thức Material; cập nhật cached totals trên bản sao hoặc tính lại bằng Excel phù hợp.
- Bất biến bắt buộc: `SUM(Movement!Issue) − SUM(Qty của từng nhóm Remark được loại) = SUM(Movement 2!Issue)`. Lọc theo giá trị Remark đầy đủ đã xác nhận, thường là `ex-stock`. Khi yêu cầu loại thêm nhóm chuyển kỳ, đối chiếu số dòng và Qty riêng cho từng nhóm.
- Dùng multiset xác nhận Movement 2 chính xác bằng các dòng Movement không bị loại. Bản nháp có đúng N hàng trống; bản chốt có 0 hàng trống xen giữa và đúng N dòng ít hơn. Kiểm tra row/cell references, filter range, công thức, tổng Receipt/Issue và Closing từng mã.
- Báo cáo Word ghi nguồn, giả định, mọi dòng bị loại, số phiếu/mã/Qty, vị trí nháp/chốt, trước/sau, các số âm hoặc dương còn lại, và các mục cần xác minh. Không gọi phương án số học là tồn vật lý chính xác 100%.

## Bài học kiểm soát

Ví dụ ngày 29/10/2026: ghi chú `Xuất bù t 5; ex-stock` tại một dòng Qty 2 không xuất hiện trong bộ lọc giá trị đúng `ex-stock`, làm tổng đã loại nhìn thấy thấp hơn tổng thật 2. Phải khôi phục ghi chú nguồn và giữ dòng đó ở Movement 2 nếu chưa được xác nhận ex-stock. Một chênh Receipt 140 từng đến từ hai mã nhận không có trong Material; kiểm tra theo mã trước khi sửa công thức.

## Phân bổ tiêu hao cho job service bè

Đọc [references/consumable-allocation.md](references/consumable-allocation.md) trước khi phân bổ/sửa phiếu tiêu hao, đánh x hoặc báo cáo tồn/giá trị cuối kỳ. Tài liệu nằm trong skill này để sử dụng độc lập. Nó bao gồm khoảng 180–250 nghìn/bè (1–3 bè), 160–200 nghìn/bè (4–8 bè), 130–180 nghìn/bè (từ 9 bè), trần 2,5 triệu/job của nhiệm vụ đã chỉ định và nguyên tắc áp yêu cầu mới hơn.

Script `scripts/check_consumable_sync.py` chỉ đọc file và bắt cả dòng cùng SIV/job chưa phân loại; không dùng riêng số 333 dòng x từng khớp làm chứng nhận toàn bộ file. Kiểm giá, số bè, công thức Closing và hiển thị phải làm riêng.

## Đổi mã và xử lý ghi chú chuyển kỳ

Đọc [references/stock-close-reconciliation.md](references/stock-close-reconciliation.md) trước khi đổi mã trên OUT, bổ sung phiếu, chuyển Remark theo ngoại lệ job hoặc so bản nháp với bản chốt. Tài liệu hướng dẫn dùng công cụ kiểm tra độc lập sau khi lưu file.

## Sổ bè Exchange theo tháng

Đọc [references/liferaft-exchange-chain.md](references/liferaft-exchange-chain.md) khi chốt sổ bè riêng, bổ sung lô nhận, truy nguồn theo serial hoặc đối chiếu giao đổi giữa các kỳ. Giữ đúng kỳ nhận và kỳ giao của từng chứng từ.
