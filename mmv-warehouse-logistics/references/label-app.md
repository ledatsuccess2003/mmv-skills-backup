# Hệ thống intem: bản bàn giao kỹ thuật

Snapshot đã kiểm tra 2026-10-09: https://intem.vercel.app; GitHub PRIVATE https://github.com/ledatsuccess2003/intemmermaid; source cũ `label-maker` trong workspace phiên chat; commit auto-preview `5359eba`. Đây là tham chiếu lịch sử, verify HEAD và deployment hiện tại trước sửa. Không chứa token/credentials; máy mới phải có quyền repo/project.

Static app: dist/index.html, app.js (state/form), pdf-layout.js (measured rendering), print-layout.js (N-up/duplex), import.js (reader/OCR/review queues), exact-preview.js (PDF.js blob rendering), styles.css. Reuse renderer same PDF preview/download. Cache-bust scripts sau update.

Import browser-local: XLSX CE, JSZip DOCX XML, PDF.js, Tesseract Anh/Việt; worker/core/lang same-origin, không gửi tài liệu tới AI server. Scan không đủ chắc phải review. Giới hạn snapshot: 30MB/file, 60 pages PDF, 10k rows/sheet, 200 cols, 1k labels, 100MB DOCX decompression; verify thực code nếu thay đổi.

QA: npm test (98 layout/geometry cases tại snapshot), scripts/qa-import.cjs (14 cases lúc kiểm), scripts/qa-fassmer.cjs (60×50 &70×50 one/item/per-unit), scripts/qa-auto-preview.cjs (4 modes/edit/download/recovery). Phải chạy lại khi sửa, không lấy số pass cũ thành pass mới. QA_URL server phù hợp; Chrome/Playwright runtime phải cài.

Deployment khi yêu cầu: kiểm git diff/dirty, không ghi đè sửa của người dùng; commit/push đúng private remote; deploy label-maker root (`vercel deploy --prod --yes`), không chọn nhầm project. Xác nhận READY + alias; verify asset hash/version và Console/Network/UI phù hợp. Vite env nếu dùng sau này cần rebuild; không đặt secret vào client bundle. Giữ Vercel access protection, không disable để QA. Dữ liệu form/recipient localStorage không tự cloud sync.

Không kèm toàn bộ vendor/app trong gói skill nhỏ. Repo private là nơi lấy source runnable; nếu không có quyền thì vẫn dùng quy tắc của skill để tạo file, không tuyên bố app đã được cài. Bản skill không làm website hiện tại thay đổi.
