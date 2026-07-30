# PROJECT AUDIT REPORT — CGCT_v2
## Unit Audit #1 · Ngày audit: 30/07/2026

> **Về cấu trúc bản này:** Blueprint v1.0 nhắc "Project Audit Report" 4 lần (dòng 58, 65, 116, 117) nhưng không định nghĩa cấu trúc của nó ở bất kỳ đâu. Cấu trúc dưới đây là **bản đề xuất của AI cho Report đầu tiên**, chưa phải template đã chốt. Sau Unit Audit #2, nên rút template chính thức từ chỗ giao nhau của các bản — theo đúng cách mô hình Maturity được rút từ nhãn tự khai thật.
>
> Đây KHÔNG phải Standard, KHÔNG phải bản kiểm kê. Đây là kết quả áp Standard hiện hành lên 1 Project.

---

## 1. ĐỊNH DANH & PHẠM VI

| Mục | Nội dung |
|---|---|
| Đơn vị kiểm toán | 1 Claude Project = CGCT_v2 (Chuyên Gia Chống Thấm) |
| Tên tự khai trong file | "Hệ luyện Chuyên gia & Chưng cất Tri thức Chống thấm" |
| Số file gốc | **30** file, toàn bộ `.docx` |
| Số thư mục | **12** (gồm thư mục gốc) |
| File mtime mới nhất | `handoff.docx` — 24/06/2026 20:48 |
| Khoảng lặng | Không file nào thay đổi từ 24/06 đến 30/07 = **36 ngày** |
| Standard áp dụng | Maturity 3 mức (Khởi tạo / Thử nghiệm / Đã chốt) — 1/7 nhóm Gap Map |

---

## 2. PHƯƠNG PHÁP & GIỚI HẠN

**Đã làm:**

- Mở và đọc nội dung **30/30 file gốc** (không dựa vào bản kiểm kê 28/07)
- Đối chiếu độc lập với bản kiểm kê 28/07 để phát hiện lệch
- Đếm mã băm MD5 để xác nhận các cặp file trùng nhãn
- Đếm số đoạn, số từ, số bảng từng file
- Truy tìm nhãn tự khai trạng thái trong toàn văn từng file

**Không làm được:**

- Không đo được tần suất mở/đọc file — hệ thống không lưu dấu vết truy cập
- Không xác định được ngày tạo thật: bản kiểm kê ghi 12/30 file có metadata `created` = 2013-12-23, là giá trị mặc định của công cụ sinh file
- Không đọc được nội dung ảnh nhúng (2 file có ảnh: `T1_Nhom4_BaiLam.docx` 1,4 MB / 24 ảnh; `Ca_001` 1,2 MB / 2 ảnh)
- Không quan sát được hoạt động diễn ra ngoài file (trao đổi trong chat, việc trên giấy)

**Cách gán Maturity — tiêu chí tôi đã dùng:**

Standard hiện hành chỉ ghi "3 mức, rút từ nhãn tự khai thật", không ghi quy tắc gán chi tiết. Tôi đã tự cụ thể hóa như sau và **ghi ra đây để anh kiểm**:

| Mức | Căn cứ gán |
|---|---|
| Đã chốt | File tự khai là bản chuẩn/đã chốt/tài sản tái dùng, hoặc được luật trong Project nâng thành ràng buộc bắt buộc |
| Thử nghiệm | File tự khai đang chạy thử / chưa phải chân lý / chờ Nguyễn Thăng chốt lại / là giả định |
| Khởi tạo | File tự khai là khung khởi tạo / sơ bộ / chưa đầy đủ / chờ nạp dần |
| Không xác định được | Không có nhãn tự khai trạng thái, **hoặc** có 2 nhãn xung đột trong cùng file |

*[Suy luận] Việc cụ thể hóa này là của AI, không có trong Standard. Nếu anh sửa tiêu chí, kết quả mục 4 sẽ đổi theo.*

---

## 3. TẦNG NỘI DUNG — ÁP LUẬT 4

| Phân loại | Số file | File |
|---|---|---|
| **LUẬT** | 1 | `_LUAT_REPO_CGCT_v2.docx` |
| **DỮ LIỆU ĐẦU VÀO** | 1 | `Bai_lam/T1_Nhom4_BaiLam.docx` |
| **TRI THỨC ĐÃ CHƯNG CẤT** | 13 | 01, 03, 04; `_PHIEU_NHAP_KHO`; `T1_Nhom4_Hien_Tuong_Tham` (Bản 3); `ChungCat_N4`; `HUONG_DAN_Tu_Duy`; `SOP_N9`; `So_Tay_Dan_Dat`; `SOP_Tra_Loi_Comment`; `ThuVien_Comment`; `Ke_Hoach_Xay_Kenh`; `Playbook_Khoi_Dong_TikTok` |
| **LỊCH SỬ / DI SẢN** | 10 | 9 file trong `_handoff_archive/` + `T1_Nhom4_Hien_Tuong_Tham_v2_backup.docx` |
| **Không rõ** | 5 | `00_Dinh_Huong`; `02_Bo_Cau_Hoi_Danh_Gia`; `handoff.docx`; `KichBan_CongTrinh_HaNoi`; `Ca_001` |
| **TỔNG** | **30** | |

**Lý do 5 file "Không rõ":**

1. `00_Dinh_Huong_Chuyen_Gia_Chong_Tham.docx` — có mục "0. Giả định nền — Trạng thái kiểm chứng" gắn nhãn verify cho từng nhận định (đặc điểm tri thức chưng cất), nhưng `_LUAT_REPO` mục R2 xếp nó là SSOT và file 01 tự khai dẫn xuất từ nó (đặc điểm chi phối của LUẬT). Hai đặc điểm cùng tồn tại.
2. `02_Bo_Cau_Hoi_Danh_Gia.docx` — chứa đồng thời khung 12 bảng câu hỏi do dự án thiết kế (tri thức chưng cất) và 96 câu trả lời tự đánh giá của Nguyễn Thăng (dữ liệu đầu vào), trong cùng 1 file.
3. `handoff.docx` — vừa là bản ghi trạng thái đang sống, vừa chứa quy ước đã chốt, vừa chứa nhật ký phiên đã qua.
4. `Truyen_thong/KichBan_CongTrinh_HaNoi_2026-06-17.docx` — sản phẩm áp dụng cho một công trình cụ thể; chính `handoff.docx` mục 12 đặt nó ở lớp riêng, khác `Tri_thuc_chung_cat/` = SOP tái dùng.
5. `Ca_Thuc_Te/Ca_001...docx` — **lệch với bản kiểm kê**, xem ca **E010** ở mục 6.

**Đối chiếu với bản kiểm kê 28/07:** khớp 29/30 file. Lệch duy nhất ở `Ca_001` (bản kiểm kê xếp DỮ LIỆU ĐẦU VÀO; tôi xếp Không rõ vì file tự khai loại C).

---

## 4. ÁP STANDARD — MATURITY

**Diện áp dụng:** LUẬT (1) + TRI THỨC ĐÃ CHƯNG CẤT (13) = **14 file**

| # | File | Mức | Nhãn tự khai làm căn cứ |
|---|---|---|---|
| 1 | `_LUAT_REPO_CGCT_v2.docx` | **Đã chốt** | R4 ghi "chốt 2026-06-17"; đủ mục A–E, P1–P4, R1–R4; không có ô trống |
| 2 | `01_Ma_Tran_Nang_Luc_v2.docx` | **Không xác định được** | Hai nhãn xung đột — xem ca **E011** |
| 3 | `03_Bao_Cao_Gap_Analysis.docx` | **Thử nghiệm** | "mức dưới đây là ĐÁNH GIÁ CỦA AI… Anh đối chiếu cảm nhận và chốt lại" |
| 4 | `04_Roadmap_4_Thang.docx` | **Không xác định được** | Không có nhãn tự khai trạng thái tổng thể của file |
| 5 | `Tai_lieu_chuan/_PHIEU_NHAP_KHO...docx` | **Khởi tạo** | "danh mục tiêu chuẩn cần TỰ TÌM nạp vào"; 2 thư mục con đích vẫn rỗng |
| 6 | `Tai_lieu_hoc/T1_Nhom4_Hien_Tuong_Tham.docx` | **Đã chốt** | "Bản 3 — chuẩn trích nguồn P1.1 mới"; `handoff` ghi Nhóm 4 ĐÃ CHẤM ĐẠT, CỔNG R1 ĐÃ MỞ |
| 7 | `Tri_thuc_chung_cat/ChungCat_N4...docx` | **Đã chốt** | Tự khai "Loại: TRI THỨC ĐÃ CHƯNG CẤT (C) — rút gọn từ tài liệu học Bản 3 + bài làm đã chấm" |
| 8 | `Tri_thuc_chung_cat/HUONG_DAN_Tu_Duy...docx` | **Thử nghiệm** | "Là khung tư duy, không phải chân lý cố định — điều chỉnh theo bối cảnh" |
| 9 | `Tri_thuc_chung_cat/SOP_N9...docx` | **Đã chốt** | Tự khai "(C) — tài sản tái dùng (SOP)"; được R4 nâng thành ràng buộc |
| 10 | `Truyen_thong/So_Tay_Dan_Dat_Kich_Ban.docx` | **Đã chốt** | Tự khai "(C) — tài sản tái dùng… BẮT BUỘC"; R4 bổ sung ràng buộc (4) 17/06 |
| 11 | `Truyen_thong/SOP_Tra_Loi_Comment.docx` | **Đã chốt** | Tự khai "(C) — quy trình tái dùng" |
| 12 | `Truyen_thong/Comment/ThuVien_Comment_va_Catalog.docx` | **Khởi tạo** | "Các mục C, D dưới đây là KHUNG KHỞI TẠO sơ bộ, chưa đầy đủ" |
| 13 | `Ke_Hoach_Kenh/Ke_Hoach_Xay_Kenh_TikTok_Facebook.docx` | **Khởi tạo** | "[Khung khởi tạo — Luật 16: có thể bổ sung trụ khi chạy thực tế]" |
| 14 | `Ke_Hoach_Kenh/Playbook_Khoi_Dong_TikTok.docx` | **Thử nghiệm** | "Chưa có dữ liệu kênh thật thì mọi nhịp/đối tượng ở đây là giả định, ship rồi chỉnh" |

**Kết quả:**

| Mức | Số file | Tỷ lệ |
|---|---|---|
| Đã chốt | 6 | 42,9% |
| Thử nghiệm | 3 | 21,4% |
| Khởi tạo | 3 | 21,4% |
| Không xác định được | 2 | 14,3% |
| **Tổng** | **14** | **100%** |

**Độ phủ mô hình: 12/14 = 85,7%.**

*[Quan sát] Lần Validation ở phiên 28/07 gán rõ được ~48% trên 64 file của cả 3 Project. Lần này trên riêng CGCT_v2 đạt 85,7%. Chênh lệch này có thể do CGCT_v2 có thói quen tự khai nhãn loại "(C)" ngay dòng đầu file — 5 file dùng đúng quy ước này. **Không suy rộng thành kết luận về mô hình**: 1 Project không đủ để nói mô hình tốt hay xấu.*

---

## 5. GAP MAP A–G — NHÓM NÀO ĐO ĐƯỢC

| Nhóm | Tên | Trạng thái tại Unit Audit #1 |
|---|---|---|
| A | Ownership | **Không xác định được** — Standard chưa thao tác hóa nhóm này |
| B | Maturity State | **Đã đo** — xem mục 4 |
| C | Dependency & Impact | **Không xác định được** — chưa có tiêu chí. *Ghi nhận: dữ liệu thô đã tồn tại (file 01 tự khai dẫn xuất từ 00; `ChungCat_N4` neo `T1_Nhom4` Bản 3; `SOP_Tra_Loi_Comment` neo `So_Tay` mục G + `ChungCat_N4`). Chưa đo vì chưa có cách đo.* |
| D | Input/Output Boundary | **Không xác định được** — chưa có tiêu chí |
| E | Duplication / Overlap | **Không xác định được** — chưa có tiêu chí. *Ghi nhận: đã thấy 9 nhóm file cùng chủ đề khác nội dung; các ca có mâu thuẫn nhãn đã chuyển sang mục 6.* |
| F | Internal Governance | **Không xác định được** — chưa có tiêu chí. *Ghi nhận: Project có file luật riêng 8 luật + 4 cổng cứng (R1, R4, P4, cổng kiểm P1.1).* |
| G | Maintenance Load | **Không xác định được** — chưa có tiêu chí. *Ghi nhận: 10/30 file là LỊCH SỬ/DI SẢN (33,3%); 9 bản handoff lưu trữ trong 12 ngày.* |

**1/7 nhóm đo được.** Đúng như Blueprint Bước 3 mục 6 cho phép — không cần đủ mọi nhóm mới coi là xong.

---

## 6. CA LỆCH PHÁT HIỆN → EVIDENCE LOG (E005–E012)

Tiếp nối E001–E004 trong Session Deliverable v0.1 mục 7. **Ghi nhận, không kết luận** (Blueprint Bước 4 mục 11).

| ID | File | Hiện tượng | Loại hiện tượng | Trùng loại cũ? |
|---|---|---|---|---|
| **E005** | `handoff.docx` + toàn bộ 9 file `_handoff_archive/` | Cả 10 file đều ghi "6 luật trong `_LUAT_REPO_CGCT_v2`". Đọc file luật thật: có **8 luật** (P1, P2, P3, P4 + R1, R2, R3, R4) cộng P1.1. R4 tự ghi "chốt 2026-06-17" → con số 6 có thể đúng ở thời điểm 05/06 rồi bị đóng băng qua 10 phiên bản handoff | Tài liệu tự mô tả sai lệch với hiện trạng | **Trùng E004** |
| **E006** | `handoff.docx` ↔ `_handoff_archive/handoff_2026-06-17.docx` | Cả hai mở đầu "Cập nhật: 2026-06-12", nhưng 64 đoạn/2.775 từ vs 34 đoạn/1.180 từ; MD5 khác | Nhãn ngày trùng, nội dung lệch | **Trùng E001** |
| **E007** | `_handoff_archive/handoff_2026-06-05.docx` ↔ `handoff_2026-06-08_0210.docx` | Cùng ghi "Cập nhật: 2026-06-05", cùng 29 đoạn/472 từ, MD5 khác (`c9bf7c91…` vs `5c91dd0a…`) | Nhãn ngày trùng, nội dung lệch | **Trùng E001** |
| **E008** | `handoff_2026-06-05.docx`, `handoff_2026-06-08_0210.docx` | Cả hai tham chiếu `_LUAT_REPO_CGCT_v2.**md**` (3 lần mỗi file). File đuôi `.md` **không tồn tại** trong Project — file luật thật là `.docx`. Từ bản `06-08_pre-bailam` trở đi đã đổi sang `.docx` | Tham chiếu tới file không tồn tại | **Loại mới** |
| **E009** | 4 file `_handoff_archive/` | Ngày trong TÊN file lệch ngày "Cập nhật" trong NỘI DUNG: `06-08_0210`→nội dung 06-05; `06-09_0449`→06-08; `06-12`→06-09; `06-17`→06-12 | Nhãn ngày ngoài lệch nhãn ngày trong | **Loại mới** |
| **E010** | `Ca_Thuc_Te/Ca_001...docx` | File tự khai "Loại: tri thức chưng cất (C)". Bản kiểm kê 28/07 xếp nó là DỮ LIỆU ĐẦU VÀO. Nhãn tự khai nằm trong đoạn mô tả **mục đích folder**, không phải nhãn riêng của file → không phân định được | Nhãn tự khai lệch phân loại của người quan sát | **Loại mới** |
| **E011** | `01_Ma_Tran_Nang_Luc_v2.docx` | Cùng file mang 2 nhãn xung đột: "Ma trận **chưa chấm điểm**. Chấm điểm thuộc Bước 3" và "Danh sách 10 nhóm **chưa chắc** tuyệt đối đầy đủ" — đồng thời "anh **đã chốt** giữ", "[**Đã chốt** từ File 00]" | 1 file mang 2 nhãn mâu thuẫn | **Trùng E003** |
| **E012** | `_KIEM_KE_NOI_DUNG_PROJECT_2026-07-28.docx` | Mục A ghi "Số thư mục: 11 (gồm thư mục gốc)". Đếm thật: **12** | Tài liệu tự mô tả sai lệch với hiện trạng | **Trùng E004** |

### Trạng thái Evidence Log sau Unit Audit #1

| Loại hiện tượng | Ca | Số lần |
|---|---|---|
| Nhãn phiên bản/ngày trùng nhưng nội dung lệch | E001, E006, E007 | **3** |
| Tài liệu tự mô tả sai lệch với hiện trạng | E004, E005, E012 | **3** |
| 1 file mang 2 nhãn mâu thuẫn | E003, E011 | **2** |
| Nhãn phiên bản vs xác nhận thực chiến lệch nhau | E002 | 1 |
| Tham chiếu tới file không tồn tại | E008 | 1 |
| Nhãn ngày ngoài lệch nhãn ngày trong | E009 | 1 |
| Nhãn tự khai lệch phân loại người quan sát | E010 | 1 |

**Session Deliverable v0.1 mục 7 chốt: "4 ca, 4 loại khác nhau, không có loại nào lặp lại ≥2 lần."** Sau Unit Audit #1: **3 loại đã lặp ≥2 lần.**

Blueprint Bước 4 mục 13 ghi điều kiện mở Bước 5 là *"khi Nguyễn Thăng xác nhận đã đủ bằng chứng — ngưỡng cụ thể chưa đặt"*. Dữ liệu trên là để anh xét, **không phải kết luận đã đủ.**

### Góc ngược — bắt buộc đọc trước khi dùng bảng trên

**E007 và E006 nằm trên file backup / archive.** Một bản lưu trữ giữ nguyên nhãn ngày của thời điểm nó được lưu là **hành vi đúng của việc lưu trữ**, không phải lỗi. Nếu tính như vậy, loại "nhãn trùng nội dung lệch" có thể tụt từ 3 ca xuống 1 ca — và điều kiện mở Bước 5 chưa đạt.

Điểm phân biệt cần anh chốt: **E007 khác các ca backup thông thường** ở chỗ hai file cùng nằm trong `_handoff_archive/`, không file nào tự khai là backup của file kia, và tên file (`06-05` vs `06-08_0210`) gợi ý hai mốc khác nhau trong khi nội dung tự khai cùng một mốc.

**E005 không có góc ngược này.** Nó nằm trên `handoff.docx` — file hiện hành, đang sống, `handoff` tự khai là thứ phải đọc đầu mỗi phiên. Con số sai nằm trong tài liệu đang được dùng để định hướng công việc.

---

## 7. NHỮNG ĐIỀU KHÔNG XÁC ĐỊNH ĐƯỢC

- Ngày tạo thật của 12 file có metadata `created` = 2013-12-23
- Tần suất mở/đọc từng file
- Lý do toàn bộ Project dừng thay đổi từ 24/06/2026 — không suy đoán
- **TREO 3** (`handoff.docx` mục 3: "Thăng tự tích ô tự chấm mức 8 câu Nhóm 4 trong File 02") — quét toàn bộ 12 bảng của File 02, **không quan sát được ô tự chấm nào mang dấu tích**. Không xác định được ô đó chưa tích, hay chưa tồn tại dưới dạng ô
- **TREO 1, TREO 2** đã xử lý ngoài file hay chưa — trong file chưa thấy ghi nhận đã đóng
- Nội dung 26 ảnh nhúng trong `T1_Nhom4_BaiLam.docx` và `Ca_001`
- Nội dung đã trao đổi trong chat nhưng chưa lưu thành file

---

## 8. KHAI BÁO ĐỘ ĐẦY ĐỦ (Luật 16)

Danh sách 8 ca lệch ở mục 6 là **sơ bộ từ dữ liệu hiện có, chưa chắc đầy đủ**. Chúng được tìm bằng cách quét nhãn tự khai và đối chiếu chéo giữa các file — cách này bỏ sót các mâu thuẫn nằm ở tầng nội dung kỹ thuật (ví dụ hai file nói khác nhau về cùng một cơ chế chống thấm), vì audit này không đánh giá tính đúng đắn kỹ thuật.

Bảng Maturity ở mục 4 dựa trên tiêu chí gán **do AI tự cụ thể hóa** (mục 2), không có trong Standard. Nếu anh sửa tiêu chí, kết quả đổi theo.

---

## 9. TỰ ĐÁNH GIÁ RANH GIỚI BƯỚC 2 / BƯỚC 3

Blueprint mục D1 cảnh báo hai bước này "nhìn bề ngoài giống nhau về thao tác". Trong lần audit này, tôi **đã bước sang Bước 2 một lần**: khi cụ thể hóa 4 quy tắc gán Maturity ở mục 2. Đó là bổ sung vào Standard, không phải áp Standard.

Tôi ghi ra thay vì che đi, để anh quyết: giữ 4 quy tắc đó làm phần chính thức của Standard v2, hay bỏ và thay bằng quy tắc của anh.

---

*Hết Project Audit Report — CGCT_v2, Unit Audit #1. Đây là quan sát của AI trên 30 file gốc, không phải sự thật mặc định. Nguyễn Thăng chốt.*
