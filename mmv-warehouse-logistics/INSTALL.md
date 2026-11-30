# Cài / chuyển máy / chuyển tài khoản

Gói nội bộ MMV, phiên bản 2026-10-15. Không chứa mật khẩu, token, file tồn kho thật hay chứng từ khách. Có danh bạ liên hệ và quy tắc công ty: chỉ chia sẻ người/tài khoản được phép, không đưa lên repo/public marketplace. Trước thay bản cũ hãy lưu backup; không merge hai bản trùng tên mà bỏ sót tài liệu mới.

## Máy này

Skill được cài tại `C:\Users\Admin\.codex\skills\mmv-warehouse-logistics`. Tên gọi `$mmv-warehouse-logistics`, nhãn MMV Warehouse & Logistics. Gốc mmv-warehouse-excel plugin không bị sửa; dùng bản mới khi có cả hai. Mở chat mới/restart app nếu không hiện. Không ghi đè mọi skill hệ thống.

## Codex ở máy khác

Giải nén ZIP và dùng thư mục `mmv-warehouse-logistics` (bên trong có SKILL.md) tại nơi phiên bản ứng dụng máy đích hỗ trợ. Đường dẫn máy hiện tại ở trên đã được kiểm tra; cấu hình máy khác có thể khác. Nhờ ứng dụng/agent máy đích kiểm tra nơi discovery, không chép hai bản trùng tên vào nhiều nơi. Hướng dẫn đường dẫn trong tài liệu cũ không phải bảo đảm hiện hành cho mọi sản phẩm.

Đăng nhập cùng account không chứng minh file skill cục bộ đã đồng bộ. Dùng ZIP qua ổ/cloud riêng được phép rồi cài ở máy đích. File company và các tool/runtime phải reconnect riêng.

## ChatGPT tài khoản khác

Nếu giao diện có quản lý/import Skill/Plugin, dùng gói theo định dạng giao diện đó hỗ trợ; ZIP chuẩn Agent Skill không đảm bảo mọi giao diện có nút import hay tự cài được. Không bịa đã upload vào account.

Phương án không phụ thuộc import skill: upload file `MMV_Warehouse_Logistics_Huong_dan_day_du_2026-10-15.md` đính kèm vào chat/Project của tài khoản đích và nói: “Dùng tài liệu này làm hướng dẫn Warehouse & Logistics MMV; chỉ đọc file công ty, không sửa nếu tôi chưa cho phép. Yêu cầu hiện tại: …”. Đó là dùng instruction tài liệu, KHÔNG phải cài skill native hay cấp công cụ đọc file.

Muốn phân phối account-wide bằng plugin cần tính năng/plugin packaging hỗ trợ, quyền workspace và nơi lưu riêng được xác định; phiên này chưa triển khai account-wide sync. Không đưa dữ liệu công ty lên public hoặc làm thay đổi tài khoản khác khi chưa có quyền.

## Phụ thuộc helper

Python 3 + openpyxl cho audit_inventory.py. Các quy tắc còn lại không đòi helper. Runtime PDF/Word/Excel được chọn theo môi trường; assets/mmv_logo.png có thể dùng in.

Docs đã tham khảo: https://learn.chatgpt.com/docs/build-skills và https://developers.openai.com/plugins/concepts/skills (2026-10-09); feature/account availability có thể đổi, verify ở máy đích.
