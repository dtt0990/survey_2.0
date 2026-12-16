# Ghi chú triển khai và kiểm thử

## Những gì được thay đổi
- Bố cục Home và Customer Survey trên màn hình nhỏ.
- Mobile hero dùng nền navy, digital-line pattern; không tải ảnh hero dung lượng lớn trên mobile.
- Progress header dạng glass sticky.
- Mobile navigation cố định ở đáy màn hình, có safe-area cho iOS.
- Likert buttons, fields, dashboard tabs, KPI và bảng dữ liệu có kích thước chạm/đọc phù hợp.
- Thêm focus-visible và đồng bộ `aria-current` cho bước đang hoạt động.
- Bản nháp được lưu trong `sessionStorage`, không còn lưu dài hạn trong `localStorage`.

## Những gì không thay đổi
- Cấu trúc câu hỏi và nhóm câu hỏi.
- Cách tính điểm, CSAT, Risk, Overall và dữ liệu Legacy.
- Company lookup và logic công ty mới.
- Luồng làm rõ câu trả lời thấp / N/A.
- Super Admin, phân quyền bộ phận, Smart Insights, Issue & Action.
- Apps Script API endpoint và Google Sheets Master.

## Điều kiện chấp nhận
- Không có lỗi JavaScript trong Console.
- Không có horizontal overflow trên viewport 360–430px.
- Không che nút Submit bằng thanh điều hướng cố định.
- Không phát sinh thay đổi số lượng câu hỏi, payload hoặc tên tab Sheets.
- Tất cả luồng quản trị vẫn hoạt động.
