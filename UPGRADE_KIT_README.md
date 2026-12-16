# THT Customer Survey v11 — Upgrade Kit

Bộ nâng cấp này được thiết kế trên source hiện có của repository `dtt0990/survey_2.0`.

## Vì sao đây là bộ build thay vì một website viết lại từ đầu?

Repository hiện tại có một `index.html` lớn chứa cả giao diện khảo sát, logic khảo sát, Dashboard, Smart Insights và Issue/Action workflow. Viết lại trang từ đầu có nguy cơ làm mất các nghiệp vụ đang chạy. Vì vậy, kit này giữ nguyên source hiện tại và chỉ:
- bổ sung lớp giao diện mobile-first v11;
- thêm cải thiện thao tác cảm ứng và dashboard trên điện thoại;
- thay lưu bản nháp có chứa tên/email từ `localStorage` sang `sessionStorage` theo tab;
- giữ nguyên API URL, payload khảo sát và logic Apps Script.

## Cách tạo gói upload hoàn chỉnh

1. Tải repository hiện tại từ GitHub: `https://github.com/dtt0990/survey_2.0` → **Code → Download ZIP**.
2. Giải nén repository vào một thư mục trên máy tính.
3. Giải nén Upgrade Kit vào thư mục repository. Bên trong sẽ có thư mục `THT_Survey_v11_Upgrade_Kit`.
4. Mở thư mục `THT_Survey_v11_Upgrade_Kit`, sao chép **toàn bộ 6 file bên trong** và dán trực tiếp vào thư mục gốc repository (cùng cấp với `index.html`, `CNAME`, `assets/`). Không xóa các file hiện hữu.
5. Mở Terminal/Command Prompt tại thư mục gốc repository và chạy:

   Windows:
   ```powershell
   py apply_v11.py
   ```

   macOS:
   ```bash
   python3 apply_v11.py
   ```

6. Script kiểm tra source, sao lưu `index.html` cũ thành `index.html.pre-v11.bak`, cập nhật `index.html`, thêm CSS/JS và tạo:
   - `_UPLOAD_THT_SURVEY_V11/` — thư mục upload đã hoàn chỉnh;
   - `THT_Customer_Survey_v11_GitHub_Ready.zip` — gói ZIP có nội dung đặt trực tiếp ở root GitHub.

7. Upload **toàn bộ nội dung bên trong** `_UPLOAD_THT_SURVEY_V11/` lên branch `main` trong một commit (hoặc giải nén `THT_Customer_Survey_v11_GitHub_Ready.zip` rồi upload nội dung). Giữ nguyên `CNAME`, `assets/`, `.github/` và `.nojekyll` nếu repository đang có.

## Backend / Google Apps Script

Frontend giữ nguyên Apps Script endpoint hiện tại và contract `submitSurvey`, `getCustomers`, Dashboard và Workflow. API hiện được xác nhận trả:
`{"success":true,"version":"2026-12-10-customer-review-v9"}`

**Không cần thay `Code.gs`, `Workflow.gs`, deploy Apps Script hoặc đổi Library version cho bản nâng cấp giao diện này.** Chỉ thay backend khi có một yêu cầu nghiệp vụ/API riêng và đã kiểm tra tương thích.

## Rollback

Nếu cần quay lại:
1. Khôi phục `index.html.pre-v11.bak` thành `index.html`.
2. Xóa `mobile-ux-v11.css` và `mobile-ux-v11.js` khỏi root.
3. Commit lại các thay đổi rollback lên GitHub.

## Lưu ý

- `app.js` và `style.css` ở root được giữ nguyên để không làm mất tài liệu/source cũ. Entry point đang sử dụng là `index.html` với CSS/JS tích hợp bên trong.
- Không xóa hoặc thay đổi Google Sheets Master.
- Checklist kiểm thử nằm trong `MOBILE_QA_CHECKLIST.md`.
