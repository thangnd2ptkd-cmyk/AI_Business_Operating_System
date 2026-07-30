# SESSION DELIVERABLE v0.1
Ngày: 28/07/2026
Đây KHÔNG phải Project Audit Framework, KHÔNG phải Project Audit Standard.
Đây là bản ghi lại sản phẩm của 1 phiên co-design duy nhất, dùng làm điểm khởi đầu cho phiên kế tiếp.

---

## 1. Mục tiêu ban đầu của phiên

Nguyễn Thăng muốn kiểm toán các Claude Projects hiện có, để dần xây một AI Business Operating System — nơi mỗi Project đóng vai trò như một phòng ban có sứ mệnh, phạm vi, quyền hạn, đầu vào, đầu ra, ranh giới rõ ràng.

Trong phiên, mục tiêu này được thu hẹp và làm rõ dần qua nhiều lần điều chỉnh phạm vi (xem mục 4), cuối cùng dừng ở: xây **Project Audit Framework** — bắt đầu từ đơn vị nhỏ nhất (1 Project), không mở lên tầng Standard hoàn chỉnh hay tầng Program/Vision trong phiên này.

---

## 2. Những gì đã được xác minh bằng dữ liệu thật

- Nguyễn Thăng hiện có 3 Claude Projects: **CGCT_v2 (Chuyên Gia Chống Thấm)**, **Xây Uy Tín Cá Nhân & Giao Tiếp Thực Chiến**, **Hệ Thống Quản Trị Thị Trường Chống Thấm & Đối Tác Toàn Quốc**.
- Cả 3 Project đã được kiểm kê khách quan (inventory) bằng 1 prompt thống nhất, tạo ra 3 file kiểm kê thật (30 file / 53 file / 62 file).
- Áp thử mô hình Maturity 3 mức (Khởi tạo → Thử nghiệm → Đã chốt) lên 64 file thuộc diện áp dụng (loại LUẬT và TRI THỨC ĐÃ CHƯNG CẤT): gán rõ được 31 file (~48%), 27 file không xác định được, 4 ca lỗi/mâu thuẫn mô hình được phát hiện trực tiếp từ dữ liệu (xem mục 7).
- Có 1 dòng chữ thật trong file `Bo_cong_cu_dam_phan_ban_A.docx` (Project Uy Tín Cá Nhân) tự khai đã "chắt từ Module đàm phán chung (bản B v1.2), rửa sạch dữ liệu Project B" — bằng chứng thật cho thấy có khả năng từng tồn tại việc chuyển nội dung giữa các Project. **Chưa xác minh Project B là project nào** — để dành cho Cross-Project Audit sau.

---

## 3. Những gì chỉ là giả thuyết (chưa kết luận)

- Cần thêm trạng thái Maturity thứ 4 là "Không đồng bộ / Stale" — mới có 1 ca chứng minh (README Đà Nẵng).
- LUẬT (loại A) cần thang Maturity riêng, khác với tri thức thường — mới có 1 ca gợi ý (00_LUAT_PROJECT.md sửa 8 lần).
- Cần bắt buộc mọi file tự ghi nhãn trạng thái ở dòng đầu để tăng độ phủ mô hình — chưa kiểm chứng, mới là suy luận.
- Ngưỡng "lặp lại đủ nhiều để xem xét sửa Framework/Standard" — **chưa được đặt ra**, cố ý để trống, chờ dữ liệu.

**Nguyễn Thăng đã quyết định: không kết luận 3 giả thuyết đầu ngay, chỉ tích lũy thêm bằng chứng trước.**

---

## 4. Những quyết định đã chốt trong phiên

Theo đúng trình tự thời gian:

1. Đơn vị kiểm toán = 1 Claude Project (Unit Audit), audit tuần tự từng Project, Cross-Project Audit làm sau cùng.
2. Không mở rộng lên tầng Program/Vision — Project Audit Framework là điểm khởi đầu chính thức của toàn bộ công việc.
3. Framework có 2 tầng: **Tầng Nội dung** (theo Luật 4 sẵn có: LUẬT / DỮ LIỆU ĐẦU VÀO / TRI THỨC ĐÃ CHƯNG CẤT / LỊCH SỬ-DI SẢN) và **Tầng Vận hành** (hoạt động đang chạy để tạo ra nội dung — học, phản biện, luyện tập).
4. Information Gap Map — 7 nhóm A–G (Ownership, Maturity State, Dependency & Impact, Input/Output Boundary, Duplication/Overlap, Internal Governance, Maintenance Load) — đã xác nhận toàn bộ.
5. Có thể gộp file 3 Project vào 1 không gian lưu trữ (Project mới trên claude.ai) mà không bắt buộc phải audit gộp cùng lúc — audit độc lập trước, gộp sau vẫn khả thi.
6. Mô hình Maturity 3 mức (Khởi tạo / Thử nghiệm / Đã chốt), rút từ nhãn tự khai thật trong 3 Project, đã qua bước Validation trên dữ liệu thật.
7. Kết quả Validation được chấp nhận, nhưng **chưa sửa mô hình ngay** — chuyển sang tích lũy Evidence Log trước.
8. Working Protocol Draft v0.1 (6 mục, xem mục 6) — áp dụng thử, chưa chính thức.
9. Không đặt ngưỡng "đủ lặp lại để sửa" ở phiên này — cố ý để trống.

---

## 5. Những việc cố ý chưa làm

- Chưa xây Project Audit Standard (bộ tiêu chí đánh giá chi tiết).
- Chưa thực hiện Unit Audit hoàn chỉnh cho bất kỳ Project nào (mới dừng ở bước kiểm kê + validation mô hình Maturity).
- Chưa mở Cross-Project Audit (so sánh, tìm chồng chéo, tìm khoảng trống giữa 3 Project) — kể cả manh mối "Project B" ở mục 2 cũng cố ý chưa truy tiếp.
- Chưa định nghĩa "chồng chéo" (Overlap) và "phụ thuộc" (Dependency) một cách chi tiết — mới dừng ở tên gọi trong Gap Map.
- Chưa xây tầng Program/Vision (đã cố ý dừng theo quyết định #2 ở mục 4).
- Chưa đặt ngưỡng "đủ lặp lại để xem xét sửa Framework/Standard".
- Chưa nâng Working Protocol Draft v0.1 thành bản chính thức.

---

## 6. Working Protocol Draft v0.1 (thử nghiệm, KHÔNG phải Global Law)

*Chỉ gồm phần thật sự mới, đã lọc bỏ phần trùng với Global Law hiện có (Luật 6, 15, 18, 20, 25, 28).*

1. **Self-check trước khi trả lời:** Câu trả lời đang đóng 1 việc hay đang mở thêm câu hỏi mới không cần thiết? Có đang tạo bảng/phân loại đẹp mà không neo vào sản phẩm cuối không? Có đang phản biện lại đúng 1 điểm Nguyễn Thăng đã giữ vững trước đó không?
2. **Dừng và hỏi lại khi:** phát hiện mâu thuẫn giữa 2 quyết định Nguyễn Thăng đã chốt trong cùng phiên. (Các trường hợp khác đã có sẵn trong Luật 6/28, không lặp lại ở đây.)
3. **Dấu hiệu mở rộng phạm vi quá mức:** câu hỏi hiện tại trả lời được bằng dữ liệu đã có nhưng lại bị đẩy thêm 1 tầng khái niệm mới; ≥2 lựa chọn "A hay B" liên tiếp mà lựa chọn nào cũng dẫn tới hỏi tiếp; đề xuất không xuất phát từ 1 dữ liệu cụ thể mà từ suy luận trừu tượng "để cho chắc".
4. **Dấu hiệu suy luận vượt quá bằng chứng:** gộp 1 quan sát từ 1 Project thành "quy luật chung cho cả 3" khi mới thấy đúng 1 lần.
5. **Dấu hiệu "cảm giác tiến triển" thay vì sản phẩm:** có bảng/phân loại mới nhưng không có file/quyết định nào chốt xong; 1 khái niệm được nhắc lại nhiều lượt liên tiếp mà không tiến thêm về bản chất; số câu hỏi cuối lượt tăng trong khi số quyết định thật không tăng tương ứng.
6. **4 nguyên tắc vận hành cụ thể:**
   - Nếu đã phản biện việc mở rộng phạm vi 1 lần và Nguyễn Thăng giữ nguyên quyết định → đi theo, không phản biện lại đúng điểm đó lần 2.
   - Nếu nhiều lượt liên tiếp trôi qua mà chưa có sản phẩm cụ thể nào chốt xong → tự nêu cảnh báo theo mục 5 (heuristic minh họa, không phải ngưỡng cứng).
   - Khi có ≥2 phương án hợp lý ngang nhau → tự chọn 1, nói rõ lý do, tiếp tục — không hỏi lại trừ khi rơi vào mục 2.
   - Đầu mỗi cụm việc lớn → tự nêu ngắn gọn đang ở bước nào, sản phẩm ra là gì.

**Tiêu chí duy nhất được phép mở rộng phạm vi (theo Luật 18, cụ thể hóa cho phiên này):**
(a) không mở rộng thì câu trả lời sẽ sai; (b) thiếu 1 điều kiện nền tối thiểu để hiểu đúng; (c) Nguyễn Thăng chủ động yêu cầu và giữ vững sau khi nghe phản biện 1 lần. Ngoài 3 trường hợp này: mặc định không mở rộng.

---

## 7. Evidence Log (E001–E004)

| ID | Project | File | Hiện tượng | Loại hiện tượng | Giả thuyết liên quan (chưa kết luận) |
|---|---|---|---|---|---|
| E001 | Uy Tín Cá Nhân | `00_Luat_du_an.docx` (3 bản) | Cùng ghi "v1.1 — 08/07" nhưng nội dung khác nhau (3 mã băm khác nhau) | Nhãn phiên bản trùng nhưng nội dung lệch | Số phiên bản tự khai không đủ tin cậy một mình |
| E002 | Uy Tín Cá Nhân | `Kich_ban_Anh_Manh.docx` | Tự ghi "v1" nhưng chưa có dấu "ĐÃ THỰC HIỆN" | Nhãn phiên bản và xác nhận thực chiến lệch nhau | Cần tách trục "phiên bản tài liệu" khỏi trục "đã kiểm chứng thực tế" |
| E003 | Quản Trị Thị Trường | `Khung_chinh_sach_thuong_mai_ATARA...docx` | Tự ghi "SSOT · v1.1" đồng thời tự ghi "mọi ô để TRỐNG cho Nguyễn Thăng điền" | 1 file tự mang 2 nhãn mâu thuẫn | Thang 3 mức có thể không đủ khi 1 file ở trạng thái lai |
| E004 | Quản Trị Thị Trường | `README.md` (Đà Nẵng, `_Kich_ban/`) | Tự liệt kê "2 file" nhưng thực tế có 7 file | Tài liệu tự mô tả sai lệch với hiện trạng thật | Có thể cần 1 trạng thái riêng ngoài 3 mức ("không đồng bộ") |

**Trạng thái Log tại điểm dừng của phiên:** 4 ca, thuộc 4 loại hiện tượng khác nhau (không có loại nào lặp lại ≥2 lần). Chưa đủ evidence để sửa Framework hoặc Standard. Chờ evidence mới từ lần Project Audit tiếp theo.

---

## 8. Những lỗi tư duy Claude đã tự phát hiện trong phiên, và cách tự kiểm

| Lỗi tự phát hiện | Biểu hiện cụ thể trong phiên | Cách tự kiểm áp dụng |
|---|---|---|
| Trộn tầng "mục tiêu audit" với "loại đầu ra audit" | Đưa ra lựa chọn Descriptive vs Evaluative trước khi mục tiêu quản trị được xác định | Tự nhận lỗi, rút lại, quay về đúng tầng câu hỏi |
| Xu hướng "phản biện xong vẫn đi theo" không có điểm dừng tường minh | Đi theo 3 lần mở rộng phạm vi liên tiếp (Standard → Framework → Program) trước khi phản đối mạnh ở tầng Program | Đặt quy tắc "1 lần mở rộng" trong Working Protocol Draft (mục 6) |
| Tạo cảm giác tiến triển bằng bảng/phân loại mà không neo vào sản phẩm | Nhiều lượt đưa ra bảng đẹp (lựa chọn A/B/3, Information Gap Map mở rộng D–G) mà tiến độ thật chưa tăng tương ứng | Thêm mục 5 (dấu hiệu cảm giác tiến triển) vào Working Protocol Draft |
| Tự đặt câu hỏi mở rộng không cần thiết ngay sau khi vừa rút lại 1 câu hỏi sai | Hỏi "ngưỡng đủ lặp lại là bao nhiêu" ngay sau khi thừa nhận chưa phải lúc đặt ngưỡng; sau đó lại hỏi "có ca nào thêm không" khi chưa có dữ liệu mới | Tự đóng trạng thái thay vì hỏi, theo đúng góp ý của Nguyễn Thăng — đã sửa ngay trong phiên (2 lần liên tiếp) |

---

## 9. Điểm dừng của phiên

Phiên dừng lại ở đây, với các trạng thái treo sau (đều CỐ Ý, không phải bỏ dở):

- Project Audit Framework: đã có 2 tầng nội dung + mô hình Maturity đã qua Validation — **chưa hoàn chỉnh, chưa thành Standard**.
- Evidence Log: 4 ca, đang chờ tích lũy thêm, không xử lý thêm ở phiên này.
- Working Protocol Draft v0.1: đang trong giai đoạn thử nghiệm qua các phiên tiếp theo, chưa chính thức hóa.
- Ngưỡng "đủ lặp lại để sửa" Framework/Standard: cố ý chưa đặt.
- Manh mối "Project B" (từ file `Bo_cong_cu_dam_phan_ban_A.docx`): cố ý chưa truy, để dành Cross-Project Audit.

---

## 10. Việc đầu tiên nên làm ở phiên kế tiếp

Theo đúng nguyên tắc "đóng việc đang dang dở trước, không mở thêm chủ đề mới" đã được củng cố xuyên suốt phiên này:

**Tiếp tục thực hiện Unit Audit thật (không chỉ kiểm kê + validation mô hình) cho 1 Project cụ thể** — áp dụng Working Protocol Draft v0.1 trong quá trình đó để kiểm tra xem nó có thực sự giảm lỗi lặp lại hay không, đồng thời tiếp tục bổ sung Evidence Log nếu phát sinh ca mới.

Không mở tầng Program/Vision. Không xây Standard hoàn chỉnh trước khi có thêm ít nhất 1 Unit Audit đầy đủ.

---

*Hết Session Deliverable v0.1. Đây là bản ghi lại phiên, không phải luật, không phải chuẩn — Nguyễn Thăng chốt việc dùng lại nó ở phiên sau.*
