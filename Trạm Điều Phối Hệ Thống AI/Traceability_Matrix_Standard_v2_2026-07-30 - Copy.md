# BẢNG TRUY VẾT — STANDARD v2
## Traceability Matrix · 15 quy tắc

| | |
|---|---|
| **Trạng thái** | **Hoàn thành — tài liệu tham chiếu.** Đã phục vụ xong quyết định Accept Standard v2 ngày 30/07/2026. Không còn là artifact đang thực hiện |
| **Đối tượng kiểm** | `Standard_v2_2026-07-30.md` — **không sửa một chữ nào** |
| **Ngày lập** | 30/07/2026 |
| **Mục đích** | Làm rõ nguồn gốc từng quy tắc. Không tạo quy tắc mới, không cải tiến Standard |

---

## ĐỊNH NGHĨA 4 ORIGIN TYPE

| Origin Type | Định nghĩa | Chuỗi truy vết đặc trưng |
|---|---|---|
| **Bước 2** | Quy tắc sinh ra khi thao tác hóa Gap Map lần đầu (Blueprint Bước 2) | Data (3 bản kiểm kê) → Validation → Quyết định trong phiên 28/07 → v2 |
| **Baseline** | Quy tắc sinh ra trong Unit Audit #1 và được chấp nhận qua quyết định Baseline của Nguyễn Thăng | Data (file gốc) → Unit Audit #1 → Quyết định Baseline → v2 |
| **Evidence** | Quy tắc sinh ra ở Bước 5, neo vào ca cụ thể trong Evidence Log | Data → Phân tích → **Evidence** → Quyết định mở Bước 5 → v2 |
| **Hybrid** | Quy tắc có nhiều hơn một nguồn gốc | Kết hợp ≥2 chuỗi trên |

Ký hiệu chuỗi: **D** = Nguồn dữ liệu · **P** = Phân tích/Validation hoặc Unit Audit · **E** = Evidence · **Q** = Quyết định chấp nhận

---

## BẢNG TRUY VẾT

| # | Quy tắc | Vị trí | **Origin Type** | D | P | E | Q | Truy vết |
|---|---|---|---|---|---|---|---|---|
| R1 | Mô hình 3 mức Khởi tạo/Thử nghiệm/Đã chốt | 1.1 | **Bước 2** | 3 bản kiểm kê (30/53/62 file) | Validation 28/07 trên 64 file | — *(đúng thiết kế)* | Session Deliverable mục 4 điểm 6 | ⚠ Đủ, file không tự trỏ nguồn |
| R2 | Cờ "Không đồng bộ" | 1.2 | **Evidence** | README Đà Nẵng · `handoff.docx` · bản kiểm kê CGCT_v2 | Validation 28/07 + Unit Audit #1 | E004, E005, E012 | Mở Bước 5 → Draft | ✅ Đủ |
| R3 | Gán mức "Đã chốt" | 2.1 | **Baseline** | 30 file gốc CGCT_v2 | Unit Audit #1 | — | Chấp nhận Report #1 = Baseline | ✅ Đủ |
| R4 | Gán mức "Thử nghiệm" | 2.1 | **Baseline** | 30 file gốc CGCT_v2 | Unit Audit #1 | — | Chấp nhận Report #1 = Baseline | ✅ Đủ |
| R5 | Gán mức "Khởi tạo" | 2.1 | **Baseline** | 30 file gốc CGCT_v2 | Unit Audit #1 | — | Chấp nhận Report #1 = Baseline | ✅ Đủ |
| R6 | Gán mức "Không xác định được" | 2.1 | **Hybrid**<br>(Baseline + Evidence) | 30 file gốc CGCT_v2 | Unit Audit #1 | E003, E011 *(cho mệnh đề bị bỏ)* | Baseline, rồi sửa ở Bước 5 | ✅ Đủ |
| R7 | Gán ở cấp mục, lấy mức thấp nhất | 2.2 | **Evidence** | `Khung_chinh_sach_ATARA` · `01_Ma_Tran` | Validation 28/07 + Unit Audit #1 | E003, E011 | Mở Bước 5 → Draft | ✅ Đủ |
| R8 | Nhãn phiên bản không dùng đơn độc | 2.3 | **Evidence** | 3 bản `00_Luat_du_an` · handoff CGCT_v2 | Validation 28/07 + Unit Audit #1 | E001, E006, E007 | Mở Bước 5 → Draft | ✅ Đủ |
| R9 | Bảng phân biệt archive / file sống / không phân định | 2.3 | **Hybrid**<br>(Evidence + Bước 2) | E006, E007 · **+ con số ~23% từ bản kiểm kê Uy Tín** | Unit Audit #1 · **+ trích trực tiếp** | E006, E007 · **con số: không có** | Mở Bước 5 → Draft | ❌ **Thiếu chuỗi truy vết** |
| R10 | Nhãn tự khai chỉ tính ở cấp file | 3.1 | **Evidence** | `Ca_001` | Unit Audit #1 | E010 | Mở Bước 5 → Draft | ✅ Đủ |
| R11 | Ngày nội dung để gán, ngày tên file để xếp thứ tự | 3.2 | **Evidence** | 4 file handoff CGCT_v2 | Unit Audit #1 | E009 | Mở Bước 5 → Draft | ✅ Đủ |
| R12 | Report từ #2 phải ghi "Audit theo Standard v2" | 5.1 | **Baseline**<br>*(nhãn gần nhất)* | — | — | — | Quyết định bảo vệ ranh giới Baseline | ⚠ Đủ, xem ghi chú C |
| R13 | Cột Maturity phải ghi được cờ | 5.2 | **Evidence** | Dẫn xuất R2 | Dẫn xuất R2 | Thừa hưởng R2 | Draft | ✅ Đủ |
| R14 | File gán cấp mục phải ghi chi tiết từng mục | 5.3 | **Evidence** | Dẫn xuất R7 | Dẫn xuất R7 | Thừa hưởng R7 | Draft | ✅ Đủ |
| R15 | Ca nhãn trùng phải phân loại trước khi kết luận | 5.4 | **Hybrid**<br>(Evidence + Bước 2) | Dẫn xuất R9 | Dẫn xuất R9 | Thừa hưởng R9 | Draft | ❌ **Thiếu chuỗi truy vết** |

---

## PHÂN BỐ THEO ORIGIN TYPE

| Origin Type | Số quy tắc | Quy tắc |
|---|---|---|
| **Bước 2** | 1 | R1 |
| **Baseline** | 4 | R3, R4, R5, R12 |
| **Evidence** | 7 | R2, R7, R8, R10, R11, R13, R14 |
| **Hybrid** | 3 | R6, R9, R15 |
| **TỔNG** | **15** | |

**Đọc bảng này:** 7/15 quy tắc sinh từ Evidence Log — đó là phần Standard v2 thật sự tiến hóa. 5/15 (R1 + 4 Baseline) là phần thừa hưởng, không có mắt Evidence. 3/15 Hybrid là phần có nguồn trộn.

---

## GHI CHÚ

### Ghi chú A — R1: đủ truy vết, file không tự trỏ nguồn

Chuỗi lần ra được khi mở Session Deliverable: 3 bản kiểm kê → Validation 28/07 → chốt ở mục 4 điểm 6 → v2 Phần 1.1.

Mắt **E** trống là **đúng thiết kế**: Blueprint Bước 2 mục 4 định nghĩa việc của Bước 2 chính là thao tác hóa nhóm B thành 3 mức, và Evidence Log chưa tồn tại lúc đó. Evidence Log là căn cứ để *sửa* Standard (Bước 5), không phải để *tạo* nó lần đầu.

Standard v2 Phần 1.1 chỉ ghi *"(giữ nguyên từ v1)"* — không trỏ về Session Deliverable mục nào. Người đọc không có Session Deliverable trong tay thì không truy được nguồn của lõi mô hình.

**Không xếp vào phần thiếu** vì chuỗi tồn tại thật và đúng thiết kế.

### Ghi chú B — R9: thiếu hai mắt giữa

Quy tắc R9 có hai thành phần với hai chuỗi khác nhau:

| Thành phần | Chuỗi | Truy vết |
|---|---|---|
| Ba dòng phân loại (archive / file sống / không phân định) | D → P → **E** → Q → v2 | ✅ Neo E006, E007 |
| Lý lẽ định lượng *"~23% file trong Uy Tín Cá Nhân có chữ backup"* | D → *(trống)* → *(trống)* → Q → v2 | ❌ Hai mắt giữa trống |

Con số trích trực tiếp từ bản kiểm kê Uy Tín Cá Nhân, Bảng 2 dòng 7. Kiểm chứng: 12/53 = 22,6%, bản kiểm kê ghi ~23% — con số đúng, nhưng chưa qua Validation và chưa có ca Evidence nào.

Con số này không tạo ra quy tắc, nhưng nó là **căn cứ duy nhất trong file biện minh vì sao cần bảng phân biệt**. Đây là lý do R9 được xếp Hybrid thay vì Evidence thuần.

### Ghi chú C — R12: nhãn gần nhất, không khớp hoàn hảo

R12 có cả ba mắt D, P, E trống. Nó sinh từ quyết định của Nguyễn Thăng trong phiên: *"Nếu sau này Standard cần thêm trường 'Audit theo Standard vN', hãy bổ sung từ Report #2 trở đi. Report #1 giữ nguyên như Baseline đã được chấp nhận."*

Xếp **Baseline** vì nó là quy định về **ranh giới của Baseline**, không phải vì nó sinh từ nội dung Unit Audit #1. Ba nhãn còn lại không phù hợp hơn: không từ 3 bản kiểm kê (Bước 2), không neo ca nào (Evidence), không có nhiều nguồn (Hybrid).

**Không xếp vào phần thiếu** — chuỗi ngắn (Quyết định → quy tắc) là hợp lệ với một quy định hành chính, và nó truy được đầy đủ về đúng lượt anh phát biểu.

### Ghi chú D — Lệch chuỗi ở tầng Evidence Log

Blueprint Bước 4 mục 3 định nghĩa đầu vào Evidence Log là *"Ca lệch phát hiện được **từ Unit Audit** (Bước 3)"*. Thực tế:

| Ca | Nguồn thật |
|---|---|
| E001, E002, E003, E004 | **Validation phiên 28/07 trên 3 bản kiểm kê** — không phải Unit Audit |
| E005–E012 | Unit Audit #1 trên 30 file gốc |

Bốn ca đầu vào Evidence Log qua một cửa mà Blueprint không định nghĩa. Vì vậy mắt **P** của R2, R7, R8 ghi là "Validation 28/07 + Unit Audit #1" thay vì chỉ "Unit Audit".

Đây là vấn đề của **Blueprint Bước 4**, không phải của Standard v2. Ghi nhận, không sửa.

---

## KẾT LUẬN

**Standard v2 còn thiếu khả năng truy vết.**

Phần thiếu, đúng và chỉ:

| # | Quy tắc | Vị trí | Mắt thiếu |
|---|---|---|---|
| R9 | Lý lẽ định lượng "~23%" trong bảng phân biệt | Phần 2.3 | Phân tích + Evidence |
| R15 | Thừa hưởng lỗi R9 | Phần 5.4 | Phân tích + Evidence |

**13/15 quy tắc truy vết đủ.** R1 và R12 mang dấu ⚠ nhưng không thuộc phần thiếu — chuỗi của cả hai tồn tại thật và hợp lệ theo thiết kế.

---

*Hết Bảng truy vết Standard v2 — **tài liệu tham chiếu đã hoàn thành vai trò**. Standard v2 được Accepted ngày 30/07/2026; bảng này giữ lại làm căn cứ truy vết nguồn gốc 15 quy tắc, không mở lại.*
