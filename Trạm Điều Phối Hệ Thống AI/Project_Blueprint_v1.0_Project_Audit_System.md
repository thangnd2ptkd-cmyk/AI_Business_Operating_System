# PROJECT BLUEPRINT v1.0 — "PROJECT AUDIT SYSTEM"

Đây KHÔNG phải Standard, KHÔNG phải Working Protocol, KHÔNG phải Framework chi tiết.
Đây là bản đồ tổng thể — chỉ dùng để biết đang ở đâu trong toàn bộ dự án.

Được viết dưới lăng kính **Working Model v0.1** (đã chốt, đóng băng chờ evidence):
**Concept** (khái niệm) → **Capability** (năng lực đo được qua thực thi) → **Process** (chuỗi bước thực thi) → **Artifact** (sản phẩm cụ thể, đóng băng tại 1 thời điểm).

---

## PHẦN A — CÁC BƯỚC CHI TIẾT

### Bước 1 — Framework (Khung Nền)

1. **Tên bước:** Framework (Khung Nền)
2. **Mục tiêu:** Xác lập khái niệm nền cho toàn hệ thống kiểm toán — đơn vị kiểm toán là gì, các tầng nội dung nào tồn tại, khoảng trống thông tin nào cần lấp — trước khi đi vào đo lường chi tiết.
3. **Đầu vào:** Mô tả thực tế của Nguyễn Thăng về bản chất 3 Project (ví dụ cụ thể về hoạt động bên trong).
4. **Công việc phải thực hiện:**
   - Xác định đơn vị kiểm toán = 1 Claude Project
   - Xác định 2 tầng: Nội dung (theo Luật 4 sẵn có: LUẬT/DỮ LIỆU ĐẦU VÀO/TRI THỨC ĐÃ CHƯNG CẤT/LỊCH SỬ-DI SẢN) + Vận hành (hoạt động đang chạy)
   - Xây Information Gap Map — 7 nhóm A–G (Ownership, Maturity, Dependency & Impact, Input/Output Boundary, Duplication, Internal Governance, Maintenance Load)
5. **Đầu ra:** Định nghĩa đơn vị kiểm toán; 2 tầng nội dung; Information Gap Map 7 nhóm.
6. **Tiêu chí hoàn thành:** Cả 3 đầu ra trên được Nguyễn Thăng xác nhận rõ ràng. **(Đã hoàn thành.)**
7. **Loại công việc:** One-time.
8. **Vai trò trong hệ thống:** Là nền cho Standard và mọi Unit Audit — nếu không thống nhất trước, mỗi lần audit sẽ hiểu khái niệm khác nhau, không so sánh được.
9. **Nếu bỏ qua:** Standard không có khái niệm chung; các lần audit không nhất quán, không thể ghép lại thành Cross-Project Audit.
10. **Rủi ro dễ mắc:** Mở rộng phạm vi lên tầng Program/Vision trước khi hoàn thành Framework (đã từng xảy ra trong phiên và bị chặn lại).
11. **AI được phép:** Đề xuất cấu trúc khái niệm, phản biện, cảnh báo khi phạm vi bị đẩy quá xa.
12. **AI tuyệt đối không được:** Tự quyết định định nghĩa thay Nguyễn Thăng; tự thêm nhóm vào Gap Map mà không xác nhận; tự mở tầng Program/Vision.
13. **Điều kiện chuyển sang bước tiếp theo (→ Standard):** 3 đầu ra của Framework đã được xác nhận. **Không** yêu cầu Gap Map phải có cách đo chi tiết cho cả 7 nhóm trước khi bắt đầu Standard (theo nguyên tắc đã thống nhất: để Standard trưởng thành qua chính Unit Audit, không chờ hoàn thiện lý thuyết).

---

### Bước 2 — Standard v1 (Bộ Tiêu Chuẩn — Bản Đầu Tiên)

1. **Tên bước:** Standard v1 (Bộ Tiêu Chuẩn — Bản Đầu Tiên)
2. **Mục tiêu:** Biến Framework (khái niệm) thành tiêu chí đo được cụ thể cho ít nhất 1 nhóm trong Gap Map, đủ để bắt đầu 1 Unit Audit thật.
3. **Đầu vào:** Information Gap Map (từ Bước 1); dữ liệu thật (3 bản kiểm kê Project) để thử nghiệm tiêu chí.
4. **Công việc phải thực hiện:**
   - Chọn 1 nhóm trong Gap Map để thao tác hóa thành tiêu chí đo được (đã làm: Nhóm B — Maturity, 3 mức Khởi tạo/Thử nghiệm/Đã chốt)
   - Áp thử tiêu chí lên dữ liệu thật (Validation) trên cả 3 Project
   - Ghi nhận thành Standard phiên bản v1
5. **Đầu ra:** Standard v1 — tài liệu ghi cách đo cụ thể (hiện tại: mô hình Maturity đã qua Validation).
6. **Tiêu chí hoàn thành:** Ít nhất 1 nhóm trong Gap Map đã được thao tác hóa VÀ validate trên dữ liệu thật. 6 nhóm còn lại được phép ghi "chưa thao tác hóa" — không bắt buộc đủ 7/7.
7. **Loại công việc:** One-time (cho việc ban hành phiên bản v1 cụ thể) — nhưng **nội dung** của Standard sẽ được thay thế liên tục qua Capability "Improve Standard" ở Bước 5.
8. **Vai trò trong hệ thống:** Cung cấp bộ tiêu chí để Unit Audit sử dụng.
9. **Nếu bỏ qua:** Unit Audit không có tiêu chí nhất quán, mỗi lần đánh giá theo cảm tính khác nhau.
10. **Rủi ro dễ mắc:** Cố chờ đủ 7/7 nhóm hoàn thiện trước khi bắt đầu — đây là lỗi tư duy đã tự phát hiện và tự sửa trong phiên (đợi Framework "hoàn thiện" mới chạy, thay vì để Framework trưởng thành qua chạy thật).
11. **AI được phép:** Đề xuất cách đo, chạy thử, ghi nhận kết quả Validation trung thực kể cả khi lộ ra lỗi mô hình.
12. **AI tuyệt đối không được:** Tự công bố Standard "hoàn chỉnh" khi mới qua 1 lần Validation; tự đặt ngưỡng số liệu không có nguồn.
13. **Điều kiện chuyển sang bước tiếp theo (→ Unit Audit):** Có Standard v1 với ít nhất 1 nhóm đã thao tác hóa — **không** cần đủ cả 7 nhóm.

---

### Bước 3 — Unit Audit (Kiểm Toán Đơn Vị) — *Capability*

1. **Tên bước:** Unit Audit (Kiểm Toán Đơn Vị)
2. **Mục tiêu:** Áp Standard hiện hành lên 1 Project cụ thể, tạo ra 1 Project Audit Report.
3. **Đầu vào:** Standard phiên bản hiện hành; dữ liệu thật của 1 Project (kiểm kê + nội dung gốc nếu cần đo sâu hơn).
4. **Công việc phải thực hiện:**
   - Quét/kiểm kê nội dung Project
   - Áp từng tiêu chí đã có trong Standard (hiện tại: gán mức Maturity)
   - Ghi rõ "Không xác định được" cho các nhóm chưa có tiêu chí đo
   - Ghi nhận mọi ca lệch/mâu thuẫn phát hiện được trong quá trình audit
5. **Đầu ra:** 1 Project Audit Report cho Project đó; các ca lệch phát hiện được chuyển thẳng vào Evidence Log.
6. **Tiêu chí hoàn thành:** Report hoàn thành cho Project đó, có ghi rõ phần đã đo được và phần chưa đo được — không cần "đầy đủ" mọi nhóm mới coi là xong.
7. **Loại công việc:** **Repeatable** — chạy lại cho từng Project, và có thể lặp lại định kỳ cho cùng 1 Project khi cần cập nhật.
8. **Vai trò trong hệ thống:** Là nguồn cung cấp bằng chứng thật (evidence) duy nhất cho việc hiệu chỉnh Standard; là đầu vào cho Cross-Project Audit sau này.
9. **Nếu bỏ qua:** Standard mãi mãi chỉ là lý thuyết, không bao giờ được kiểm chứng hay trưởng thành.
10. **Rủi ro dễ mắc:** Audit gộp nhiều Project cùng lúc khi Standard chưa nhất quán (đã bị chặn trong phiên; giữ nguyên tắc mỗi lần 1 Project).
11. **AI được phép:** Thực hiện quét, áp tiêu chí, ghi Report, chủ động khai báo phần "không xác định được".
12. **AI tuyệt đối không được:** Tự chế thêm dữ liệu khi file không có nhãn rõ; tự kết luận đánh giá tốt/xấu vượt ngoài phạm vi tiêu chí đã có trong Standard.
13. **Điều kiện chuyển tiếp:** Mỗi ca lệch/mâu thuẫn phát hiện được trong lúc audit → tự động chuyển vào Evidence Log, không cần điều kiện gì thêm (đây là luồng liên tục, không phải cổng chờ).

---

### Bước 4 — Evidence Log (Nhật Ký Bằng Chứng) — *Artifact sống*

1. **Tên bước:** Evidence Log (Nhật Ký Bằng Chứng)
2. **Mục tiêu:** Gom lại toàn bộ ca lệch/mâu thuẫn/lỗi mô hình phát hiện được qua các lần Unit Audit — làm căn cứ duy nhất để quyết định có sửa Standard hay không.
3. **Đầu vào:** Ca lệch phát hiện được từ Unit Audit (Bước 3).
4. **Công việc phải thực hiện:** Ghi ID, Project, file, hiện tượng, loại hiện tượng, giả thuyết liên quan (chưa kết luận) cho mỗi ca mới phát sinh.
5. **Đầu ra:** Bảng Evidence Log (hiện tại: E001–E004).
6. **Tiêu chí hoàn thành:** Không có "xong" — đây là Artifact sống, luôn được cập nhật.
7. **Loại công việc:** **Continuous.**
8. **Vai trò trong hệ thống:** Là căn cứ duy nhất kích hoạt Bước 5 (Improve Standard).
9. **Nếu bỏ qua:** Standard sẽ bị sửa dựa trên cảm tính/suy luận lý thuyết thay vì bằng chứng thật — đúng rủi ro đã tự phát hiện và tự sửa nhiều lần trong phiên.
10. **Rủi ro dễ mắc:** Tự đặt ngưỡng "đủ bằng chứng để sửa" quá sớm khi dữ liệu còn quá ít (đã xảy ra và tự rút lại trong phiên).
11. **AI được phép:** Ghi nhận ca mới trung thực, phân loại loại hiện tượng, nêu giả thuyết liên quan — không kết luận.
12. **AI tuyệt đối không được:** Tự kết luận "cần sửa Standard" khi chưa đủ ca lặp lại theo tiêu chí Nguyễn Thăng chốt; tự đặt số ngưỡng không có nguồn.
13. **Điều kiện chuyển sang bước tiếp theo (→ Improve Standard):** Khi Nguyễn Thăng xác nhận đã đủ bằng chứng. **Ngưỡng cụ thể — chưa đặt, cố ý để trống.**

---

### Bước 5 — Improve Standard (Hiệu Chỉnh Standard) — *Process*

1. **Tên bước:** Improve Standard (Hiệu Chỉnh Standard)
2. **Mục tiêu:** Cập nhật Standard dựa trên bằng chứng đã tích lũy đủ trong Evidence Log.
3. **Đầu vào:** Evidence Log đã đạt ngưỡng đủ (do Nguyễn Thăng xác nhận).
4. **Công việc phải thực hiện:** Xem xét từng giả thuyết liên quan trong Evidence Log; quyết định sửa Concept (tiêu chí) hoặc Process (cách đo) hoặc cả hai; ban hành Standard phiên bản mới.
5. **Đầu ra:** Standard vN+1 (Artifact mới, thay thế bản cũ).
6. **Tiêu chí hoàn thành:** Standard mới được ban hành, có ghi rõ thay đổi gì so với bản trước và dựa trên ca nào trong Evidence Log.
7. **Loại công việc:** **Repeatable** — lặp lại mỗi khi có đủ evidence mới.
8. **Vai trò trong hệ thống:** Nuôi lại Unit Audit ở vòng kế tiếp bằng 1 Standard tốt hơn — khép vòng lặp sống.
9. **Nếu bỏ qua:** Standard đứng yên mãi mãi dù có bằng chứng cho thấy nó sai; Unit Audit sau sẽ lặp lại đúng lỗi cũ.
10. **Rủi ro dễ mắc:** Sửa Standard chỉ dựa trên 1 ca duy nhất, chưa đủ để coi là quy luật (đã tự cảnh giác trong phiên — ca E001 và E003 khác loại hiện tượng, chưa đủ để gộp).
11. **AI được phép:** Đề xuất phương án sửa, trình bày ưu/nhược từng phương án theo khung cân bằng lựa chọn.
12. **AI tuyệt đối không được:** Tự quyết định sửa mà không có xác nhận của Nguyễn Thăng; tự hạ thấp ngưỡng bằng chứng cần thiết để sửa nhanh hơn.
13. **Điều kiện chuyển sang bước tiếp theo (→ Unit Audit tiếp theo):** Standard mới ban hành xong → quay lại Bước 3, khép vòng lặp.

---

### Bước 6 — Cross-Project Audit (Kiểm Toán Liên Dự Án) — *Capability*

1. **Tên bước:** Cross-Project Audit (Kiểm Toán Liên Dự Án)
2. **Mục tiêu:** So sánh các Project Audit Report đã tích lũy, tìm chồng chéo, khoảng trống — chuẩn bị nền cho AI Business Operating System.
3. **Đầu vào:** Nhiều Project Audit Report đã hoàn thành qua Unit Audit (Bước 3).
4. **Công việc phải thực hiện:** Đối chiếu Report giữa các Project theo Nhóm A (Ownership), E (Duplication) và các nhóm khác; xác định ranh giới, chồng chéo, khoảng trống.
5. **Đầu ra:** Cross-Project Audit Report.
6. **Tiêu chí hoàn thành:** **Chưa xác định** — nằm ngoài phạm vi các phiên đã qua, thuộc tương lai.
7. **Loại công việc:** **Repeatable, định kỳ** (trigger khi tích đủ Unit Audit Report — điều kiện cụ thể chưa đặt).
8. **Vai trò trong hệ thống:** Là bước cuối trước khi thiết kế AI Business Operating System — mục tiêu cuối cùng của toàn dự án.
9. **Nếu bỏ qua:** Sẽ không bao giờ nhìn được bức tranh tổng thể — quay lại đúng vấn đề gốc khiến dự án này ra đời.
10. **Rủi ro dễ mắc:** Thực hiện Cross-Project Audit khi Standard giữa các Project chưa nhất quán (đã cảnh báo trong phiên — không audit gộp khi Standard chưa ổn định).
11. **AI được phép:** Tổng hợp, so sánh, cảnh báo chồng chéo.
12. **AI tuyệt đối không được:** Tự thiết kế AI Business Operating System thay Nguyễn Thăng — Cross-Project Audit dừng lại ở "phát hiện", không tự nhảy sang "thiết kế hệ thống".
13. **Điều kiện để bắt đầu:** Đã tích lũy đủ số Unit Audit Report cần thiết. **Ngưỡng cụ thể — chưa đặt.**

---

### Lớp bao trùm (không phải bước tuần tự) — Working Protocol

- Không nằm trong chuỗi 6 bước trên, mà bao quanh toàn bộ, ảnh hưởng đến **cách** AI thực hiện mọi bước.
- Loại: **Continuous.**
- Trạng thái hiện tại: Working Protocol Draft v0.1 — đang thử nghiệm, chưa chính thức hóa.
- Vai trò: tự phát hiện lỗi tư duy (mở rộng phạm vi quá mức, suy luận vượt bằng chứng, tạo cảm giác tiến triển giả) trong lúc thực hiện các bước trên — không tự sinh ra Artifact nghiệp vụ nào.

---

## PHẦN B — SƠ ĐỒ ROADMAP (Mermaid)

```mermaid
flowchart TD
    F["Bước 1: Framework<br/>(One-time)"] --> S["Bước 2: Standard v1<br/>(One-time — ban hành phiên bản)"]
    S --> UA["Bước 3: Unit Audit<br/>(Repeatable)"]
    UA --> EL["Bước 4: Evidence Log<br/>(Continuous)"]
    EL -->|"đủ bằng chứng<br/>(ngưỡng: Nguyễn Thăng chốt)"| IS["Bước 5: Improve Standard<br/>(Repeatable)"]
    IS --> UA
    UA -->|"tích lũy đủ Report<br/>(ngưỡng: chưa đặt)"| CPA["Bước 6: Cross-Project Audit<br/>(Repeatable, định kỳ)"]
    CPA -.->|"phát hiện mới có thể<br/>quay lại làm evidence"| EL

    WP["Working Protocol Draft v0.1<br/>(Continuous — lớp bao trùm)"] -.-> F
    WP -.-> S
    WP -.-> UA
    WP -.-> EL
    WP -.-> IS
    WP -.-> CPA
```

---

## PHẦN C — BẢNG TRẠNG THÁI TỔNG THỂ

| ID | Thành phần | Đã có | Đang làm | Chưa làm | Ghi chú |
|---|---|---|---|---|---|
| 1 | Framework (Bước 1) | ✅ | | | 3 đầu ra đã xác nhận: đơn vị kiểm toán, 2 tầng, Gap Map 7 nhóm |
| 2 | Standard v1 (Bước 2) | | 🔶 | | 1/7 nhóm (Maturity) đã thao tác hóa + validate; 6/7 nhóm còn lại chưa |
| 3 | Unit Audit (Bước 3) | | 🔶 | | Đã chạy 1 phần (kiểm kê + Maturity) trên cả 3 Project, chưa phải Unit Audit đầy đủ theo Standard hoàn chỉnh |
| 4 | Evidence Log (Bước 4) | ✅ (đang tiếp tục) | 🔶 | | 4 ca (E001–E004), Continuous — không có "xong" |
| 5 | Improve Standard (Bước 5) | | | ⬜ | Chưa đủ evidence theo xác nhận của Nguyễn Thăng |
| 6 | Cross-Project Audit (Bước 6) | | | ⬜ | Chưa bắt đầu, chờ đủ số Unit Audit Report |
| 7 | Working Protocol | | 🔶 | | Draft v0.1, đang thử nghiệm qua các phiên |
| 8 | Working Model v0.1 (4 tầng) | ✅ | | | Đã chốt, đóng băng, chờ evidence để thay đổi |
| 9 | Session Deliverable v0.1 | ✅ | | | Đã tạo, file .md riêng |
| 10 | Manh mối "Project B" (cross-project) | | | ⬜ | Đã ghi nhận, cố ý chưa xử lý — để dành Bước 6 |

---

## PHẦN D — TỰ KIỂM TRA BLUEPRINT (theo đúng 6 tiêu chí yêu cầu)

**1. Có bước nào trùng nhau không?**
Có 1 điểm dễ gây nhầm: phần "chạy thử Maturity trên cả 3 Project" (thuộc Bước 2 — Standard, mục đích là Validation để tạo Standard) và Bước 3 — Unit Audit (mục đích là áp Standard đã có để tạo Report) **nhìn bề ngoài giống nhau về thao tác** (đều là quét + gán mức Maturity). Đã làm rõ trong Bước 2/3: đây không phải trùng lặp, mà là 2 mục đích khác nhau — 1 cái để *tạo ra* tiêu chí, 1 cái để *áp dụng* tiêu chí đã có. Không sửa cấu trúc, chỉ cần giữ rõ ràng ranh giới này khi thực hiện.

**2. Có bước nào thiếu không?**
Có — thiếu 1 hành động tường minh: "xác nhận đủ evidence" giữa Bước 4 và Bước 5. Hiện đang mô tả như 1 phần của điều kiện chuyển bước (mục 13 của Bước 4), không phải 1 bước riêng — giữ nguyên như vậy vì đây là quyết định của Nguyễn Thăng, không phải 1 bước AI có thể tự thực hiện, nên không cần tách thành bước độc lập.

**3. Có bước nào chỉ là suy luận chưa có bằng chứng không?**
Có — Bước 6 (Cross-Project Audit): toàn bộ mục tiêu, công việc, DoD đều là suy luận từ mục tiêu ban đầu của dự án, chưa từng được chạy thử. Đã ghi rõ "Tiêu chí hoàn thành: Chưa xác định" để không tạo cảm giác sai rằng bước này đã được thiết kế xong.

**4. Có bước nào cần chạy thử trước khi chuẩn hóa không?**
Có — 6/7 nhóm còn lại trong Gap Map (Ownership, Dependency, Input/Output Boundary, Duplication, Internal Governance, Maintenance Load) đều cần chạy qua Bước 3 (Unit Audit) thật trước khi có thể thao tác hóa thành tiêu chí ổn định trong Standard — đúng cách Maturity đã đi qua.

**5. Có bước nào là Capability nhưng đang viết thành Phase không?**
Đã sửa: Bước 3 (Unit Audit) và Bước 6 (Cross-Project Audit) được đánh dấu rõ là *Capability*, không phải Phase có điểm kết thúc — khác với bản roadmap phiên bản đầu (đánh số Phase 3/4/5 nối tiếp), đã tự phát hiện và sửa lại thành vòng lặp trong chính phiên này.

**6. Có bước nào là Artifact nhưng đang viết như Process không?**
Evidence Log (Bước 4) cần lưu ý: **bản thân bảng Evidence Log là Artifact** (tĩnh, đọc lại được tại 1 thời điểm), còn **hành động ghi thêm vào nó là Process**. Đã tách rõ trong Working Model v0.1 nhưng Blueprint này mô tả Bước 4 bằng động từ ("gom lại", "ghi nhận") — cần đọc đúng là: đây là mô tả *quy trình duy trì* Artifact, không phải Artifact tự nó "làm" gì.

---

*Hết Project Blueprint v1.0. Không phải Standard, không phải Working Protocol, không phải Framework chi tiết — chỉ là bản đồ tổng thể. Nguyễn Thăng chốt việc dùng lại bản này ở các phiên sau.*
