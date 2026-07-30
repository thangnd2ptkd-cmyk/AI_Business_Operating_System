# EVIDENCE LOG v1.0
## Nhật Ký Bằng Chứng — Project Audit System

| | |
|---|---|
| **Trạng thái** | **Accepted** |
| **Loại artifact** | Artifact sống — Continuous. Không có "xong" (Blueprint Bước 4 mục 6) |
| **Ngày hợp nhất** | 30/07/2026 |
| **Số ca** | 12 (E001–E012) |
| **Vai trò** | Căn cứ **duy nhất** kích hoạt Bước 5 — Improve Standard (Blueprint Bước 4 mục 8) |

**Nguồn hợp nhất:**

- E001–E004 — trích từ `Session_Deliverable_v0.1_2026-07-28.md` mục 7
- E005–E012 — trích từ `Project_Audit_Report_CGCT_v2_2026-07-30.md` mục 6

**Hai file nguồn giữ nguyên nguyên trạng.** File này là bản hợp nhất, không thay thế chúng.

**Nguyên tắc ghi:** ghi nhận hiện tượng, phân loại, nêu giả thuyết liên quan — **không kết luận** (Blueprint Bước 4 mục 11). Trường "Giả thuyết liên quan" là suy luận chưa được kiểm chứng, không phải phát hiện.

---

## PHẦN 1 — BẢNG 12 CA

### E001

| Trường | Nội dung |
|---|---|
| **Project** | Uy Tín Cá Nhân |
| **File** | `00_Luat_du_an.docx` (3 bản: bản hiện hành + 2 bản backup) |
| **Hiện tượng** | Cả 3 bản cùng ghi "v1.1 — 08/07" ở trang đầu nhưng nội dung khác nhau; 3 mã băm MD5 khác nhau |
| **Loại hiện tượng** | Nhãn phiên bản/ngày trùng nhưng nội dung lệch |
| **Giả thuyết liên quan** | Số phiên bản tự khai không đủ tin cậy khi đứng một mình |

### E002

| Trường | Nội dung |
|---|---|
| **Project** | Uy Tín Cá Nhân |
| **File** | `06_Gap_mat_truc_tiep/Anh_Manh/Kich_ban_Anh_Manh.docx` |
| **Hiện tượng** | Tự ghi "v1 08/07/2026" nhưng chưa có dấu "ĐÃ THỰC HIỆN" — trong khi các kịch bản khác cùng loại (chị Hương, chị Hoài) đã có dấu này |
| **Loại hiện tượng** | Nhãn phiên bản và xác nhận thực chiến lệch nhau |
| **Giả thuyết liên quan** | Cần tách trục "phiên bản tài liệu" khỏi trục "đã kiểm chứng thực tế" — hai thứ này đang bị gộp vào một thang |

### E003

| Trường | Nội dung |
|---|---|
| **Project** | Quản Trị Thị Trường |
| **File** | `01_CONG_THUC_CHUNG/Khung_chinh_sach_thuong_mai_ATARA_va_doi_chieu_doi_thu.docx` |
| **Hiện tượng** | Tự ghi "SSOT · v1.1" đồng thời tự ghi "Mọi ô để TRỐNG cho Nguyễn Thăng điền"; Mục 1 ghi "Nguyễn Thăng điền chính sách hiện hành" |
| **Loại hiện tượng** | 1 file mang 2 nhãn mâu thuẫn |
| **Giả thuyết liên quan** | Thang 3 mức có thể không đủ khi 1 file ở trạng thái lai (đã đóng khung nhưng chưa có nội dung) |

### E004

| Trường | Nội dung |
|---|---|
| **Project** | Quản Trị Thị Trường |
| **File** | `02_TINH/Da_Nang/_Kich_ban/README.md` |
| **Hiện tượng** | Mục "Hiện có" tự liệt kê **2 file**; thư mục thực tế chứa **7 file** nội dung (5 file tạo sau ngày README được sửa) |
| **Loại hiện tượng** | Tài liệu tự mô tả sai lệch với hiện trạng thật |
| **Giả thuyết liên quan** | Có thể cần 1 trạng thái riêng ngoài 3 mức — "không đồng bộ / stale" |

### E005

| Trường | Nội dung |
|---|---|
| **Project** | CGCT_v2 |
| **File** | `handoff.docx` (hiện hành) + toàn bộ 9 file trong `_handoff_archive/` — **10 file** |
| **Hiện tượng** | Cả 10 file đều ghi "6 luật trong `_LUAT_REPO_CGCT_v2`". Đọc file luật thật: có **8 luật** (P1, P2, P3, P4 + R1, R2, R3, R4), cộng P1.1 là luật con. R4 tự ghi "chốt 2026-06-17" → con số 6 có thể đúng ở thời điểm 05/06 rồi bị đóng băng qua 10 phiên bản handoff liên tiếp |
| **Loại hiện tượng** | Tài liệu tự mô tả sai lệch với hiện trạng thật |
| **Giả thuyết liên quan** | Con số cứng trong tài liệu trạng thái không tự cập nhật khi tài liệu nguồn thay đổi. Có thể cần thay con số bằng tham chiếu, hoặc thêm trường "đối chiếu lần cuối" |

### E006

| Trường | Nội dung |
|---|---|
| **Project** | CGCT_v2 |
| **File** | `handoff.docx` ↔ `_handoff_archive/handoff_2026-06-17.docx` |
| **Hiện tượng** | Cả hai mở đầu bằng "Cập nhật: 2026-06-12" với cùng phần mô tả, nhưng 64 đoạn/2.775 từ vs 34 đoạn/1.180 từ; MD5 khác nhau |
| **Loại hiện tượng** | Nhãn phiên bản/ngày trùng nhưng nội dung lệch |
| **Giả thuyết liên quan** | Cùng E001 — ngày tự khai không đủ tin cậy khi đứng một mình. *Xem góc ngược Phần 3.* |

### E007

| Trường | Nội dung |
|---|---|
| **Project** | CGCT_v2 |
| **File** | `_handoff_archive/handoff_2026-06-05.docx` ↔ `_handoff_archive/handoff_2026-06-08_0210.docx` |
| **Hiện tượng** | Cùng ghi "Cập nhật: 2026-06-05", cùng 29 đoạn/472 từ, MD5 khác nhau (`c9bf7c91…` vs `5c91dd0a…`). Không file nào tự khai là backup của file kia; tên file gợi ý hai mốc khác nhau |
| **Loại hiện tượng** | Nhãn phiên bản/ngày trùng nhưng nội dung lệch |
| **Giả thuyết liên quan** | Cùng E001. *Xem góc ngược Phần 3.* |

### E008

| Trường | Nội dung |
|---|---|
| **Project** | CGCT_v2 |
| **File** | `_handoff_archive/handoff_2026-06-05.docx`, `_handoff_archive/handoff_2026-06-08_0210.docx` |
| **Hiện tượng** | Cả hai tham chiếu `_LUAT_REPO_CGCT_v2.**md**` (3 lần mỗi file). File đuôi `.md` **không tồn tại** trong Project — file luật thật là `.docx`. Từ bản `handoff_2026-06-08_pre-bailam` trở đi đã đổi sang `.docx` |
| **Loại hiện tượng** | Tham chiếu tới file không tồn tại |
| **Giả thuyết liên quan** | Tham chiếu bằng tên file kèm đuôi bị vỡ khi file đổi định dạng. Có thể cần quy ước tham chiếu không kèm đuôi, hoặc cơ chế rà tham chiếu chết |

### E009

| Trường | Nội dung |
|---|---|
| **Project** | CGCT_v2 |
| **File** | 4 file trong `_handoff_archive/`: `handoff_2026-06-08_0210`, `handoff_2026-06-09_0449`, `handoff_2026-06-12`, `handoff_2026-06-17` |
| **Hiện tượng** | Ngày trong TÊN file lệch ngày "Cập nhật" trong NỘI DUNG: `06-08_0210`→nội dung 06-05; `06-09_0449`→06-08; `06-12`→06-09; `06-17`→06-12 |
| **Loại hiện tượng** | Nhãn ngày ngoài lệch nhãn ngày trong |
| **Giả thuyết liên quan** | "Ngày lưu file" và "ngày nội dung phản ánh" là hai trục khác nhau đang bị dùng lẫn. Có thể cần quy ước tên file ghi ngày lưu, nội dung ghi ngày phản ánh, và nói rõ hai thứ khác nhau |

### E010

| Trường | Nội dung |
|---|---|
| **Project** | CGCT_v2 |
| **File** | `Ca_Thuc_Te/Ca_001_Nut_San_Be_Tong_Duong_Dan_Sinh.docx` |
| **Hiện tượng** | File tự khai "Loại: tri thức chưng cất (C)". Bản kiểm kê 28/07 xếp nó là DỮ LIỆU ĐẦU VÀO. Nhãn tự khai nằm trong đoạn mô tả **mục đích folder**, không phải nhãn riêng của file → không phân định được nhãn thuộc folder hay thuộc file |
| **Loại hiện tượng** | Nhãn tự khai lệch phân loại của người quan sát |
| **Giả thuyết liên quan** | Nhãn khai ở cấp folder bị hiểu là nhãn của từng file bên trong. Có thể cần yêu cầu mỗi file tự khai loại riêng, không dựa vào nhãn folder |

### E011

| Trường | Nội dung |
|---|---|
| **Project** | CGCT_v2 |
| **File** | `01_Ma_Tran_Nang_Luc_v2.docx` |
| **Hiện tượng** | Cùng file mang 2 nhãn xung đột: "Ma trận **chưa chấm điểm**. Chấm điểm thuộc Bước 3" và "Danh sách 10 nhóm **chưa chắc** tuyệt đối đầy đủ (Luật 16)" — đồng thời "Nhóm 10: anh **đã chốt** giữ" và "[**Đã chốt** từ File 00]" cho các ngưỡng định lượng |
| **Loại hiện tượng** | 1 file mang 2 nhãn mâu thuẫn |
| **Giả thuyết liên quan** | Cùng E003 — thang 3 mức không đủ cho file trong đó **một phần đã chốt, một phần chưa**. Có thể cần gán Maturity ở cấp mục thay vì cấp file |

### E012

| Trường | Nội dung |
|---|---|
| **Project** | Artifact của Project Audit System mô tả CGCT_v2 |
| **File** | `_KIEM_KE_NOI_DUNG_PROJECT_2026-07-28.docx` |
| **Hiện tượng** | Mục A ghi "Số thư mục: 11 (gồm thư mục gốc)". Đếm thật ngày 30/07: **12** thư mục (gồm gốc). Các số khác của bản kiểm kê (30 file, mtime mới nhất 24/06, 2 thư mục rỗng) đều khớp |
| **Loại hiện tượng** | Tài liệu tự mô tả sai lệch với hiện trạng thật |
| **Giả thuyết liên quan** | Cùng E004. Ca này đáng chú ý vì nó xảy ra trên **artifact của chính hệ kiểm toán** — không chỉ trên dữ liệu bị kiểm toán |

---

## PHẦN 2 — BẢNG ĐẾM LOẠI HIỆN TƯỢNG

| # | Loại hiện tượng | Ca | Số lần lặp |
|---|---|---|---|
| 1 | Nhãn phiên bản/ngày trùng nhưng nội dung lệch | E001, E006, E007 | **3** |
| 2 | Tài liệu tự mô tả sai lệch với hiện trạng thật | E004, E005, E012 | **3** |
| 3 | 1 file mang 2 nhãn mâu thuẫn | E003, E011 | **2** |
| 4 | Nhãn phiên bản vs xác nhận thực chiến lệch nhau | E002 | 1 |
| 5 | Tham chiếu tới file không tồn tại | E008 | 1 |
| 6 | Nhãn ngày ngoài lệch nhãn ngày trong | E009 | 1 |
| 7 | Nhãn tự khai lệch phân loại của người quan sát | E010 | 1 |
| | **TỔNG** | | **12** |

**Phân bố theo Project:**

| Project | Ca | Số ca |
|---|---|---|
| CGCT_v2 | E005, E006, E007, E008, E009, E010, E011 | 7 |
| Uy Tín Cá Nhân | E001, E002 | 2 |
| Quản Trị Thị Trường | E003, E004 | 2 |
| Artifact hệ kiểm toán | E012 | 1 |
| **TỔNG** | | **12** |

*Lệch phân bố cần đọc đúng: CGCT_v2 có 7 ca vì nó là Project duy nhất đã qua Unit Audit đầy đủ trên file gốc. Hai Project kia mới qua kiểm kê. **Không kết luận CGCT_v2 nhiều lỗi hơn.***

---

## PHẦN 3 — GÓC NGƯỢC BẮT BUỘC ĐỌC TRƯỚC KHI DÙNG BẢNG TRÊN

### Về loại hiện tượng 1 (3 ca — số lần lặp cao nhất)

**E007 và E006 nằm trên file backup/archive.** Một bản lưu trữ giữ nguyên nhãn ngày của thời điểm nó được lưu là **hành vi đúng của việc lưu trữ**, không phải lỗi mô hình. **E001** cũng gồm 2 bản backup trong 3 bản.

Nếu tính như vậy, loại 1 có thể tụt từ 3 ca xuống 1 ca hoặc 0 ca — và loại có số lần lặp cao nhất sẽ là loại 2.

**Điểm phân biệt để anh xét:**

- **E007 khác backup thông thường:** hai file cùng nằm trong `_handoff_archive/`, không file nào tự khai là backup của file kia, và tên file (`06-05` vs `06-08_0210`) gợi ý hai mốc lưu khác nhau trong khi nội dung tự khai cùng một mốc.
- **E006 gần với backup thông thường hơn:** một bản là file đang sống, một bản là bản lưu — chênh lệch nội dung có thể chỉ là bản sống đã được viết thêm sau khi lưu.

### Về loại hiện tượng 2 (3 ca)

**Loại này không có góc ngược tương tự.**

- **E005** nằm trên `handoff.docx` — file đang sống, tự khai là thứ phải đọc đầu mỗi phiên. Con số sai nằm trong tài liệu đang được dùng để định hướng công việc.
- **E012** nằm trên bản kiểm kê 28/07 — artifact của chính hệ kiểm toán.
- **E004** nằm trên `README.md` đang dùng.

### Khai báo độ đầy đủ (Luật 16)

12 ca này là **sơ bộ, chưa chắc đầy đủ**. Giới hạn của cách tìm hiện tại:

- Chỉ 1/3 Project đã qua Unit Audit trên file gốc. Uy Tín Cá Nhân và Quản Trị Thị Trường mới qua kiểm kê — ca lệch ở tầng nội dung của hai Project này chưa được quét.
- Cách tìm là quét nhãn tự khai và đối chiếu chéo giữa các file. Cách này bỏ sót mâu thuẫn ở tầng nội dung kỹ thuật (ví dụ hai file nói khác nhau về cùng một cơ chế chống thấm).
- Không đọc được nội dung ảnh nhúng.

---

## PHẦN 4 — TRẠNG THÁI SO VỚI ĐIỀU KIỆN MỞ BƯỚC 5

Blueprint Bước 4 mục 13: *"Điều kiện chuyển sang Improve Standard: khi Nguyễn Thăng xác nhận đã đủ bằng chứng. **Ngưỡng cụ thể — chưa đặt, cố ý để trống.**"*

**Dữ liệu để anh xét:**

| Mốc | Trước Unit Audit #1 | Sau Unit Audit #1 |
|---|---|---|
| Số ca | 4 | **12** |
| Số loại hiện tượng | 4 | **7** |
| Loại lặp ≥2 lần | **0** | **3** (loại 1, 2, 3) |
| Số Project đã audit đầy đủ | 0 | **1/3** |

Session Deliverable v0.1 mục 7 chốt: *"4 ca, 4 loại khác nhau, không có loại nào lặp lại ≥2 lần. Chưa đủ evidence để sửa Framework hoặc Standard."*

Điều kiện đó đã thay đổi. **Đây là dữ liệu, không phải kết luận đã đủ.** Ngưỡng vẫn do anh đặt.

---

*Hết Evidence Log v1.0. Artifact sống — Continuous, được cập nhật sau mỗi Unit Audit. Đây là ghi nhận của AI trên dữ liệu file thật, không phải sự thật mặc định. Nguyễn Thăng chốt.*
