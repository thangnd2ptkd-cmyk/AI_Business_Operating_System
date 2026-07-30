# THIẾT KẾ HỆ ĐIỀU HÀNH AI — PROJECT AUDIT SYSTEM
## Bản thiết kế hoàn chỉnh v0.1

| | |
|---|---|
| **Trạng thái** | Draft — chờ Nguyễn Thăng phê duyệt từng phần |
| **Căn cứ** | `Tài Liệu Thiết Kế Tổng Thể v2.0` (Nguyễn Thăng cung cấp, phần khung kiến trúc — giữ nguyên không đổi) |
| **Kế thừa nghiệp vụ từ** | `Project_Blueprint_v1.0_Project_Audit_System.md`, `Standard_v2_2026-07-30.md`, `Evidence_Log_v1.0_2026-07-30.md` |
| **Quan hệ với 3 tài liệu trên** | 3 tài liệu đó mô tả quy trình audit đang chạy **thủ công qua hội thoại Claude**. Tài liệu này thiết kế **phần mềm hoá** quy trình đó — không đổi nghiệp vụ, chỉ đổi cách thực thi từ "AI đọc trong hội thoại" sang "Engine chạy có AI Adapter hỗ trợ". |
| **Ngày soạn** | 30/07/2026 |
| **Phạm vi** | Đủ 10 mục trong "Lộ trình tài liệu" của bản Thiết Kế Tổng Thể v2.0, gộp thành 1 bản, cộng thêm Kế hoạch Phase phát triển |

**Cách đọc bản này:** đây là thiết kế — chưa có dòng code nào chạy thật, chưa qua Validation. Mọi con số/schema/DDL dưới đây là **đề xuất kỹ thuật đầu tiên**, sẽ bị sửa khi va vào dữ liệu thật, giống cách Standard v1 → v2 đã bị sửa qua Evidence Log. Không đọc phần nào ở đây như đã "chốt".

---

## MỤC LỤC

0. Nguyên tắc ràng buộc thiết kế
1. Kiến trúc tổng thể
2. Mô hình dữ liệu
3. Thiết kế CSDL PostgreSQL
4. Thiết kế JSON Schema (hợp đồng Engine ↔ AI)
5. Đặc tả API FastAPI
6. Workflow từng Trạm
7. Thiết kế UI/UX
8. Rule Engine
9. AI Adapter
10. Kế hoạch MVP & các Phase phát triển

---

## PHẦN 0 — NGUYÊN TẮC RÀNG BUỘC THIẾT KẾ

Lấy nguyên văn từ mục 6 và mục 12 của bản Thiết Kế Tổng Thể v2.0, dùng làm **tiêu chí chấp nhận** cho mọi phần thiết kế phía dưới — bất kỳ phần nào vi phạm 1 trong 9 dòng dưới đây đều coi là thiết kế sai, phải sửa lại:

**Claude được phép:** Phân loại · Trích xuất · So sánh · Phân tích · Sinh báo cáo.

**Claude tuyệt đối không được:** Ghi Markdown · Ghi Database · Commit Git · Xóa dữ liệu · Quyết định cuối cùng.

**5 nguyên tắc nền:**
1. Markdown là SSOT (Single Source of Truth).
2. PostgreSQL có thể tái tạo hoàn toàn từ Markdown (DB là index, không phải kho gốc).
3. Engine độc lập AI (Engine tự chạy được các rule không cần gọi AI).
4. AI độc lập nhà cung cấp (đổi Claude sang model khác không đổi Engine).
5. Người dùng luôn là người phê duyệt cuối.

Hệ quả thiết kế trực tiếp từ 9 dòng trên:
- Mọi thao tác ghi (Markdown/DB/Git) chỉ được thực hiện bởi **Engine**, không bao giờ bởi **AI Adapter**.
- Mọi output của Claude phải đi qua **validate theo JSON Schema** trước khi Engine dùng — output không hợp lệ bị từ chối, không tự sửa.
- Phải có **điểm phê duyệt tường minh** (approval gate) trước mọi ghi có ảnh hưởng đến SSOT.
- Rule Engine phải chạy được **không cần AI** cho phần dữ liệu đo được thuần túy (hash, số đếm, đường dẫn, ngày) — chỉ gọi AI cho phần cần hiểu ngôn ngữ tự nhiên.

---

## PHẦN 1 — KIẾN TRÚC TỔNG THỂ

### 1.1 Sơ đồ chi tiết

```mermaid
flowchart TB
    U["Người dùng<br/>(Nguyễn Thăng)"] --> FE["Giao diện<br/>React / Next.js"]
    FE <--> API["FastAPI — Bộ điều phối<br/>(Orchestrator)"]

    subgraph ENGINE["Engine — 8 Trạm (station pipeline nội bộ)"]
        direction TB
        S1["Trạm Tiếp nhận"] --> S2["Trạm Đọc tài liệu"]
        S2 --> S3["Trạm Phân loại"]
        S3 --> S4["Trạm Tiêu chuẩn<br/>(Rule Engine)"]
        S4 --> S5["Trạm Kiểm toán"]
        S5 --> S6["Trạm Bằng chứng"]
        S6 --> S7["Trạm Báo cáo"]
        S3 -.gọi khi cần.-> S8["Trạm AI"]
        S4 -.gọi khi cần.-> S8
        S5 -.gọi khi cần.-> S8
        S7 -.gọi khi cần.-> S8
    end

    API --> ENGINE
    S8 <--> ADAPTER["AI Adapter<br/>(hàm thuần túy, có thể thay provider)"]
    ADAPTER <--> CLAUDE["Claude API"]

    ENGINE --> GATE{"Cổng phê duyệt<br/>(Người dùng)"}
    GATE -->|approve| MD["Kho Markdown (SSOT)<br/>+ Git commit"]
    GATE -->|reject| ENGINE
    MD --> DB[("PostgreSQL<br/>metadata / chỉ mục / quan hệ")]
    DB -.rebuild được từ.-> MD
```

### 1.2 Nguyên tắc phân lớp

| Lớp | Vai trò | Được ghi SSOT? | Được gọi AI? |
|---|---|---|---|
| Giao diện (React/Next.js) | Hiển thị, thu thập phê duyệt | Không | Không |
| FastAPI Orchestrator | Điều phối request giữa Trạm, xác thực, transaction | Không (chỉ gọi Trạm) | Không |
| 8 Trạm (Engine) | Toàn bộ logic nghiệp vụ, rule, quyết định luồng | **Có — duy nhất lớp này** | Chỉ Trạm AI, và chỉ qua AI Adapter |
| AI Adapter | Chuẩn hoá gọi Claude, validate JSON Schema | Không | Có — là lớp duy nhất chạm Claude API |
| Kho Markdown (Git) | SSOT | — | — |
| PostgreSQL | Index/metadata, tăng tốc truy vấn, phục vụ UI | Không (là bản sao dẫn xuất) | Không |

**Vì sao Trạm AI tách khỏi 4 Trạm nghiệp vụ (Phân loại/Tiêu chuẩn/Kiểm toán/Báo cáo) thay vì nhúng thẳng lời gọi Claude vào từng Trạm:** để giữ đúng nguyên tắc "AI độc lập nhà cung cấp" — 4 Trạm nghiệp vụ chỉ biết gọi `Trạm AI` với 1 loại yêu cầu, không biết bên trong là Claude hay model khác.

### 1.3 MVP không phải microservice

8 Trạm là **module trong cùng 1 tiến trình FastAPI** ở giai đoạn MVP (gọi hàm nội bộ, không phải HTTP giữa các service). Tách microservice chỉ đặt ra khi có bằng chứng về tải/độ trễ thật — đúng nguyên tắc "không thiết kế cho tương lai giả định" đã áp dụng xuyên suốt các tài liệu trước.

---

## PHẦN 2 — MÔ HÌNH DỮ LIỆU

### 2.1 Thực thể chính

| Thực thể | Ý nghĩa | Ánh xạ nghiệp vụ đã có |
|---|---|---|
| `Project` | 1 đơn vị kiểm toán (= 1 Claude Project) | Blueprint Bước 1 — đơn vị kiểm toán |
| `SourceItem` | 1 file gốc đưa vào (docx/pdf/xlsx/...) | Trạm Tiếp nhận |
| `Document` | Bản Markdown chuẩn hoá của 1 SourceItem | Trạm Đọc tài liệu |
| `DocumentVersion` | 1 phiên bản của Document (hash, timestamp) | Cột "mã băm" trong Evidence Log |
| `Classification` | Nhãn Luật/Dữ liệu/Tri thức/Lịch sử/Không rõ cho 1 Document | Trạm Phân loại (Luật 4 nội dung) |
| `StandardVersion` | 1 phiên bản Standard đã ban hành | `Standard_v2...md` |
| `Rule` | 1 quy tắc cụ thể trong 1 StandardVersion | Phần 2 của Standard v2 |
| `MaturityAssignment` | Kết quả gán mức Maturity + cờ cho 1 DocumentVersion | Phần 1 của Standard v2 |
| `AuditRun` | 1 lần chạy Unit Audit cho 1 Project | Blueprint Bước 3 |
| `AuditResult` | Kết quả audit cho 1 Document trong 1 AuditRun | 1 dòng trong Project Audit Report |
| `Evidence` | 1 ca lệch/mâu thuẫn phát hiện được | `Evidence_Log...md`, mã E00x |
| `ConflictCase` | Nhóm các Evidence cùng loại hiện tượng (để đếm lặp ≥2) | Phần 2 của Evidence Log |
| `Report` | 1 bản Project Audit Report / Cross-Project Report | Trạm Báo cáo |
| `ApprovalDecision` | 1 quyết định phê duyệt/từ chối của người dùng | Cổng phê duyệt |
| `AICallLog` | Log mọi lời gọi AI Adapter (truy vết) | Không có tương đương thủ công — mới, cần cho kiểm toán chính hệ thống |

### 2.2 Sơ đồ quan hệ (ERD rút gọn)

```mermaid
erDiagram
    PROJECT ||--o{ SOURCE_ITEM : chứa
    SOURCE_ITEM ||--o{ DOCUMENT : "chuẩn hoá thành"
    DOCUMENT ||--o{ DOCUMENT_VERSION : có
    DOCUMENT ||--o| CLASSIFICATION : gán
    DOCUMENT_VERSION ||--o| MATURITY_ASSIGNMENT : gán
    STANDARD_VERSION ||--o{ RULE : gồm
    RULE ||--o{ MATURITY_ASSIGNMENT : "căn cứ theo"
    PROJECT ||--o{ AUDIT_RUN : có
    AUDIT_RUN ||--o{ AUDIT_RESULT : sinh
    AUDIT_RESULT }o--|| DOCUMENT_VERSION : "về"
    AUDIT_RUN ||--o{ EVIDENCE : "phát hiện"
    EVIDENCE }o--o| CONFLICT_CASE : "thuộc nhóm"
    AUDIT_RUN ||--o| REPORT : "kết xuất"
    REPORT ||--o{ APPROVAL_DECISION : chờ
    AI_CALL_LOG }o--|| AUDIT_RUN : "thuộc về"
```

### 2.3 Nguyên tắc "PostgreSQL tái tạo được từ Markdown"

Mọi bảng ở Phần 3 đều có cột `source_path` (đường dẫn file .md trong Git) và `source_hash` (MD5 tại thời điểm index). Có 1 lệnh duy nhất `rebuild-index` quét toàn bộ kho Markdown, parse front-matter + nội dung, ghi lại toàn bộ PostgreSQL từ đầu. Đây là bài kiểm tra bắt buộc trước khi coi Phase nào đó "xong": **xoá DB, chạy `rebuild-index`, so sánh kết quả — phải giống hệt**.

---

## PHẦN 3 — THIẾT KẾ CSDL POSTGRESQL

### 3.1 DDL đề xuất (rút gọn, chưa gồm index phụ)

```sql
CREATE TABLE projects (
    id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name          TEXT NOT NULL,
    root_path     TEXT NOT NULL,          -- thư mục gốc trong kho Markdown
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE source_items (
    id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    project_id    UUID NOT NULL REFERENCES projects(id),
    original_path TEXT NOT NULL,
    original_type TEXT NOT NULL,          -- docx/pdf/xlsx/csv/txt/md
    ingested_at   TIMESTAMPTZ NOT NULL DEFAULT now(),
    ingest_source TEXT NOT NULL           -- folder/zip/git/drive/file
);

CREATE TABLE documents (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source_item_id  UUID NOT NULL REFERENCES source_items(id),
    project_id      UUID NOT NULL REFERENCES projects(id),
    source_path     TEXT NOT NULL UNIQUE, -- đường dẫn .md chuẩn hoá trong kho SSOT
    title           TEXT
);

CREATE TABLE document_versions (
    id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    document_id   UUID NOT NULL REFERENCES documents(id),
    content_hash  TEXT NOT NULL,          -- MD5/SHA nội dung Markdown
    word_count    INT NOT NULL,
    paragraph_count INT NOT NULL,
    git_commit    TEXT,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
    is_archive    BOOLEAN NOT NULL DEFAULT false -- nằm trong _archive/ hoặc tên có "backup"
);

CREATE TABLE classifications (
    document_id   UUID PRIMARY KEY REFERENCES documents(id),
    category      TEXT NOT NULL CHECK (category IN
                    ('LUAT','DU_LIEU','TRI_THUC','LICH_SU','KHONG_RO')),
    classified_by TEXT NOT NULL CHECK (classified_by IN ('RULE','AI','USER')),
    confidence    NUMERIC,
    ai_call_id    UUID REFERENCES ai_call_logs(id)
);

CREATE TABLE standard_versions (
    id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    version_label TEXT NOT NULL UNIQUE,   -- 'v2'
    status        TEXT NOT NULL CHECK (status IN ('DRAFT','ACCEPTED','SUPERSEDED')),
    source_path   TEXT NOT NULL,          -- Standard_v2_....md
    issued_at     TIMESTAMPTZ
);

CREATE TABLE rules (
    id                 UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    standard_version_id UUID NOT NULL REFERENCES standard_versions(id),
    gap_group          TEXT NOT NULL,     -- 'B_MATURITY' (theo Gap Map A–G)
    rule_code          TEXT NOT NULL,     -- '2.1','2.2','2.3'
    description        TEXT NOT NULL
);

CREATE TABLE maturity_assignments (
    id                    UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    document_version_id   UUID NOT NULL REFERENCES document_versions(id),
    level                 TEXT NOT NULL CHECK (level IN
                            ('KHOI_TAO','THU_NGHIEM','DA_CHOT','KHONG_XAC_DINH')),
    flag                  TEXT CHECK (flag IN ('KHONG_DONG_BO', NULL)),
    item_level_detail     JSONB,          -- {"muc_3":"DA_CHOT","muc_5":"THU_NGHIEM"}
    rule_id               UUID NOT NULL REFERENCES rules(id),
    assigned_by           TEXT NOT NULL CHECK (assigned_by IN ('RULE','AI','USER')),
    ai_call_id            UUID REFERENCES ai_call_logs(id)
);

CREATE TABLE audit_runs (
    id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    project_id    UUID NOT NULL REFERENCES projects(id),
    standard_version_id UUID NOT NULL REFERENCES standard_versions(id),
    started_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
    finished_at   TIMESTAMPTZ,
    status        TEXT NOT NULL CHECK (status IN ('RUNNING','AWAITING_APPROVAL','APPROVED','REJECTED'))
);

CREATE TABLE audit_results (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    audit_run_id    UUID NOT NULL REFERENCES audit_runs(id),
    document_version_id UUID NOT NULL REFERENCES document_versions(id),
    maturity_assignment_id UUID REFERENCES maturity_assignments(id),
    notes           TEXT
);

CREATE TABLE conflict_cases (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    phenomenon_type TEXT NOT NULL         -- 'Nhãn phiên bản/ngày trùng nhưng nội dung lệch'
);

CREATE TABLE evidence (
    id              TEXT PRIMARY KEY,     -- 'E013' — tiếp nối Evidence Log hiện có
    audit_run_id    UUID NOT NULL REFERENCES audit_runs(id),
    document_version_id UUID REFERENCES document_versions(id),
    conflict_case_id UUID REFERENCES conflict_cases(id),
    phenomenon      TEXT NOT NULL,
    hypothesis      TEXT,                 -- "giả thuyết liên quan — chưa kết luận"
    recorded_by     TEXT NOT NULL CHECK (recorded_by IN ('RULE','AI','USER')),
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE reports (
    id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    audit_run_id  UUID REFERENCES audit_runs(id),
    report_type   TEXT NOT NULL CHECK (report_type IN ('PROJECT_AUDIT','CROSS_PROJECT')),
    source_path   TEXT NOT NULL,
    generated_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE approval_decisions (
    id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    target_type   TEXT NOT NULL CHECK (target_type IN
                    ('MATURITY_ASSIGNMENT','AUDIT_RESULT','REPORT','STANDARD_VERSION')),
    target_id     UUID NOT NULL,
    decision      TEXT NOT NULL CHECK (decision IN ('APPROVE','REJECT','EDIT')),
    decided_by    TEXT NOT NULL DEFAULT 'Nguyen_Thang',
    decided_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
    note          TEXT
);

CREATE TABLE ai_call_logs (
    id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    station       TEXT NOT NULL,          -- 'CLASSIFY','EXTRACT','COMPARE','ANALYZE','REPORT'
    request_json  JSONB NOT NULL,
    response_json JSONB,
    schema_valid  BOOLEAN,
    model_id      TEXT NOT NULL,          -- 'claude-sonnet-5' v.v.
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);
```

**Ghi chú:** `ai_call_logs` được tham chiếu trước khi định nghĩa ở trên vì thứ tự trình bày — khi triển khai thật, đặt `CREATE TABLE ai_call_logs` lên đầu.

---

## PHẦN 4 — THIẾT KẾ JSON SCHEMA (HỢP ĐỒNG ENGINE ↔ AI)

Nguyên tắc mục 11 outline gốc: JSON Schema là hợp đồng dữ liệu — thay AI không đổi Engine, kiểm thử tự động, giảm lỗi tích hợp.

### 4.1 Schema chung cho mọi response từ Trạm AI

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "AIStationResponse",
  "type": "object",
  "required": ["station", "result", "confidence", "unresolved"],
  "properties": {
    "station": { "enum": ["CLASSIFY", "EXTRACT", "COMPARE", "ANALYZE", "REPORT"] },
    "result": { "type": "object" },
    "confidence": { "type": "number", "minimum": 0, "maximum": 1 },
    "unresolved": {
      "type": "array",
      "description": "Những phần AI không đủ căn cứ để trả lời — bắt buộc khai báo, không được bỏ trống bằng cách đoán",
      "items": { "type": "string" }
    }
  }
}
```

### 4.2 Schema riêng cho Trạm Tiêu chuẩn — gán Maturity (theo Standard v2)

```json
{
  "title": "MaturityAnalysisResult",
  "type": "object",
  "required": ["level", "flag", "basis"],
  "properties": {
    "level": { "enum": ["KHOI_TAO", "THU_NGHIEM", "DA_CHOT", "KHONG_XAC_DINH"] },
    "flag": { "enum": ["KHONG_DONG_BO", null] },
    "item_level": {
      "type": "object",
      "description": "Chỉ điền khi 1 file có nhiều mục ở mức khác nhau (Standard v2, 2.2)",
      "additionalProperties": { "enum": ["KHOI_TAO", "THU_NGHIEM", "DA_CHOT"] }
    },
    "basis": {
      "type": "string",
      "description": "Trích nguyên văn câu tự khai trong tài liệu làm căn cứ gán — bắt buộc, không được suy diễn không trích dẫn"
    }
  }
}
```

**Ràng buộc quan trọng:** trường `flag` **không** được AI tự quyết — AI chỉ trả `basis` (câu tự khai + con số tự khai). Việc đối chiếu con số tự khai với con số đo thật (để kết luận có `KHONG_DONG_BO` hay không) là phép so sánh **thuần túy dữ liệu**, do Rule Engine làm ở Phần 8, không giao cho AI — vì đây là phép so sánh 2 con số, không cần hiểu ngôn ngữ.

### 4.3 Nguyên tắc validate

- Engine dùng **Pydantic** (khớp FastAPI) để parse response từ AI Adapter.
- Parse lỗi hoặc field ngoài enum → từ chối toàn bộ response, ghi `schema_valid = false` vào `ai_call_logs`, Trạm gọi lại tối đa N lần (N cấu hình, mặc định 1 lần retry), quá số lần → đẩy sang `KHONG_XAC_DINH` + báo người dùng, **không tự chế giá trị để lấp**.

---

## PHẦN 5 — ĐẶC TẢ API FASTAPI

MVP: single-user (chỉ Nguyễn Thăng), xác thực bằng API key tĩnh trong header — không cần OAuth/multi-tenant.

| Method | Endpoint | Trạm tương ứng | Mô tả |
|---|---|---|---|
| POST | `/projects` | Tiếp nhận | Tạo Project mới |
| POST | `/projects/{id}/ingest` | Tiếp nhận | Nạp folder/ZIP/Git/Drive/file |
| GET | `/projects/{id}/documents` | Đọc tài liệu | Danh sách Document đã chuẩn hoá |
| POST | `/documents/{id}/classify` | Phân loại | Chạy phân loại (rule trước, AI khi rule không đủ) |
| POST | `/documents/{id}/maturity` | Tiêu chuẩn | Chạy Rule Engine gán Maturity |
| POST | `/audit-runs` | Kiểm toán | Khởi tạo 1 Unit Audit cho 1 Project theo 1 StandardVersion |
| GET | `/audit-runs/{id}/results` | Kiểm toán | Xem kết quả (trạng thái `RUNNING`/`AWAITING_APPROVAL`) |
| GET | `/audit-runs/{id}/evidence` | Bằng chứng | Danh sách Evidence phát sinh trong run |
| POST | `/audit-runs/{id}/report` | Báo cáo | Sinh Report từ audit run đã approve |
| POST | `/approvals` | (Cổng phê duyệt) | Ghi 1 `ApprovalDecision` — APPROVE/REJECT/EDIT |
| GET | `/standards` | Tiêu chuẩn | Danh sách StandardVersion |
| POST | `/standards/{id}/rules` | Tiêu chuẩn | Thêm Rule mới vào 1 StandardVersion (chỉ khi DRAFT) |
| POST | `/admin/rebuild-index` | (Hạ tầng) | Xoá và tái tạo PostgreSQL từ kho Markdown |
| GET | `/ai-calls` | (Truy vết) | Xem log mọi lời gọi Claude — phục vụ tự-kiểm-toán hệ thống |

**Nguyên tắc thiết kế API:** không có endpoint nào cho phép AI Adapter gọi trực tiếp — mọi endpoint đều đi qua 1 Trạm trong Engine trước.

---

## PHẦN 6 — WORKFLOW TỪNG TRẠM

| Trạm | Input | Output | AI tham gia? | Điểm phê duyệt? |
|---|---|---|---|---|
| **Tiếp nhận** | Folder/ZIP/Git/Drive/File | `SourceItem` mới, đánh dấu file mới/đã đổi (so hash) | Không | Không |
| **Đọc tài liệu** | `SourceItem` | `Document` + `DocumentVersion` (Markdown chuẩn hoá + hash + word/paragraph count) | Không (parser thuần: docx/pdf/xlsx/csv → md) | Không |
| **Phân loại** | `Document` | `Classification` (Luật/Dữ liệu/Tri thức/Lịch sử/Không rõ) | **Có** — khi nhãn tự khai không rõ ràng bằng rule đường dẫn/từ khoá | Không (nhưng hiển thị cho người dùng sửa nếu sai) |
| **Tiêu chuẩn (Rule Engine)** | `Document` + `DocumentVersion` + `Rule` hiện hành | `MaturityAssignment` (đề xuất) | Có — trích câu tự khai (Phần 4.2); đối chiếu số liệu do Rule Engine tự làm | **Có** — trước khi `MaturityAssignment` được coi là chính thức |
| **Kiểm toán** | Toàn bộ `MaturityAssignment` đã duyệt trong 1 `AuditRun` | `AuditResult` | Có — tổng hợp diễn giải, không quyết định mức | **Có** |
| **Bằng chứng** | Ca lệch phát hiện được trong lúc Kiểm toán (đối chiếu tự khai vs đo thật) | `Evidence` (mã E0xx tiếp nối Evidence Log hiện có) | Có — nêu giả thuyết liên quan (không kết luận, đúng Luật mục 6 outline gốc) | Không (Continuous, ghi ngay — chỉ *kết luận sửa Standard* mới cần phê duyệt, ở Trạm Tiêu chuẩn của vòng sau) |
| **Báo cáo** | `AuditRun` đã `APPROVED` | `Report` (Markdown) | Có — soạn văn bản báo cáo từ dữ liệu đã duyệt | **Có** — trước khi publish/ghi SSOT |
| **AI** | Yêu cầu từ 4 Trạm trên | `AIStationResponse` đã validate | — (bản thân là AI) | — |

**Luồng 12 bước (mục 5 outline gốc) ánh xạ vào bảng trên:**
Bước 1–2 = Trạm Tiếp nhận + Đọc tài liệu · Bước 3 = Đọc tài liệu (chuẩn hoá) · Bước 4–5 = Trạm AI (qua Phân loại/Tiêu chuẩn) · Bước 6 = Engine (không phải AI) kiểm tra schema · Bước 7 = Trạm Kiểm toán so với `MaturityAssignment` cũ · Bước 8 = Engine đề xuất Tạo/Cập nhật/Gộp/Bỏ qua · Bước 9 = Cổng phê duyệt · Bước 10–12 = ghi Markdown → Git commit → cập nhật PostgreSQL (theo đúng thứ tự, không đảo ngược — PostgreSQL luôn ghi *sau* Markdown để giữ đúng nguyên tắc "DB là bản dẫn xuất").

---

## PHẦN 7 — THIẾT KẾ UI/UX

### 7.1 Nguyên tắc UX bắt buộc

Mọi đề xuất do AI sinh ra phải hiển thị ở dạng **diff / so sánh trước-sau**, kèm 3 nút **Duyệt / Từ chối / Sửa tay** — không có hành động "auto-apply". Đây là thể hiện trực tiếp của nguyên tắc "Người dùng luôn là người phê duyệt cuối".

### 7.2 Các màn hình chính

| Màn hình | Nội dung | Nguồn dữ liệu |
|---|---|---|
| Dashboard tổng | Số Project, số Document, tiến độ Unit Audit, số Evidence tích luỹ theo loại hiện tượng | Tổng hợp từ nhiều bảng |
| Project List | Danh sách Project, trạng thái Audit gần nhất | `projects`, `audit_runs` |
| Project Detail | Cây thư mục Document, cột Maturity + cờ, cột Classification | `documents`, `maturity_assignments` |
| Audit Run Review | Bảng đề xuất `MaturityAssignment` mới/thay đổi, mỗi dòng có diff (mức cũ → mức mới, câu `basis` trích dẫn) | `audit_runs`, `maturity_assignments` |
| Evidence Log Viewer | Bảng Evidence, lọc theo loại hiện tượng, đếm số lần lặp — giống hệt định dạng `Evidence_Log...md` hiện có | `evidence`, `conflict_cases` |
| Report Viewer | Markdown render trực tiếp từ `reports.source_path` | Đọc thẳng file trong Git |
| AI Call Trace | Danh sách lời gọi Claude, request/response, `schema_valid` — phục vụ tự-kiểm-toán hệ thống (đúng tinh thần E012 — audit cả artifact của chính hệ kiểm toán) | `ai_call_logs` |

### 7.3 Vì sao không thiết kế mobile-first cho MVP

Người dùng duy nhất hiện tại thao tác trên desktop khi làm việc với tài liệu dài — không có bằng chứng cần mobile. Bỏ qua, không thiết kế trước khi có nhu cầu thật (đúng nguyên tắc đã áp dụng ở Blueprint Bước 1 mục 10 — không mở rộng phạm vi khi chưa có bằng chứng).

---

## PHẦN 8 — RULE ENGINE

### 8.1 Rule Engine = Standard v2 được mã hoá

Rule Engine hiện tại **chỉ thao tác hoá được Nhóm B (Maturity) của Gap Map** — đúng hiện trạng đã ghi trong Standard v2. 6 nhóm còn lại (A Ownership, C Dependency, D Input/Output Boundary, E Duplication, F Internal Governance, G Maintenance Load) **chưa có Rule** — Engine phải trả `KHONG_XAC_DINH` một cách tường minh cho các nhóm này, không được suy đoán để lấp khoảng trống.

### 8.2 Các rule cụ thể cần cài đặt (bám sát từng phần của Standard v2)

| # | Rule | Loại xử lý | Nguồn |
|---|---|---|---|
| R1 | Gán mức theo 4 quy tắc cấp file (tự khai chuẩn/thử nghiệm/khởi tạo/không nhãn) | Cần AI đọc câu tự khai | Standard v2 §2.1 |
| R2 | Gán cấp mục khi 1 file có nhiều mức; mức file = mức thấp nhất trong các mục | Cần AI tách mục + Rule Engine lấy MIN | Standard v2 §2.2 |
| R3 | Đối chiếu nhãn phiên bản/ngày với ≥1 dấu vết đo được (hash, số đoạn, số từ) trước khi kết luận lệch | **Thuần dữ liệu — không cần AI** | Standard v2 §2.3 |
| R4 | Phân biệt archive/backup (không tính lệch) vs file đang sống (tính lệch) theo bảng 2.3 | **Thuần dữ liệu** — kiểm tra path chứa `_archive/`/`_handoff_archive/` hoặc filename chứa "backup" | Standard v2 §2.3 |
| R5 | Cờ `KHONG_DONG_BO`: so khớp con số/danh sách tự khai với số đo thật | **Thuần dữ liệu** sau khi AI trích được con số tự khai (R hybrid) | Standard v2 §1.2 |
| R6 | Nhãn tự khai chỉ tính ở cấp file, không kế thừa từ mô tả thư mục | Cần AI phân biệt vị trí đoạn văn (mô tả folder vs nhãn file) | Standard v2 §3.1 |
| R7 | Ngày nội dung dùng để gán Maturity; ngày tên file chỉ dùng xếp thứ tự lưu trữ | **Thuần dữ liệu** (parse filename vs parse nội dung) | Standard v2 §3.2 |

**Quan sát thiết kế quan trọng:** phần lớn rule "cốt lõi" (R3, R4, R5 phần so khớp, R7) là **thuần dữ liệu**, không cần AI. AI chỉ cần cho phần **đọc hiểu văn bản tự do** (R1, R2, R6, và phần trích con số tự khai của R5). Điều này xác nhận đúng nguyên tắc "Engine độc lập AI" — hệ thống vẫn chạy được, chỉ giảm độ phủ, nếu AI Adapter tạm thời không khả dụng.

### 8.3 Rule Engine không tự nâng version Standard

Khi Rule Engine phát hiện dữ liệu không khớp bất kỳ rule hiện hành nào (ví dụ ca kiểu E002 hoặc E008 — thuộc nhóm chưa thao tác hoá), nó **ghi vào `evidence`**, không tự sinh rule mới. Việc ban hành `StandardVersion` mới chỉ xảy ra qua endpoint `/standards/{id}/rules` sau khi người dùng duyệt — đúng Blueprint Bước 5 (ngưỡng ≥2 ca cùng loại mới xét sửa).

---

## PHẦN 9 — AI ADAPTER

### 9.1 Interface

```python
class AIAdapter(Protocol):
    def call(
        self,
        station: Literal["CLASSIFY", "EXTRACT", "COMPARE", "ANALYZE", "REPORT"],
        payload: dict,
        schema: type[BaseModel],
    ) -> BaseModel:
        """
        Gọi model, validate response theo `schema` (Pydantic).
        Raise SchemaValidationError nếu response không khớp — không tự sửa/lấp.
        Luôn ghi 1 dòng vào ai_call_logs, kể cả khi lỗi.
        """
```

- Toàn bộ code Engine chỉ import `AIAdapter`, không bao giờ import SDK Claude trực tiếp.
- `ClaudeAdapter` là **1 cách hiện thực** của `AIAdapter` — nếu sau này đổi provider, chỉ viết thêm 1 class mới hiện thực cùng Protocol, không sửa Trạm nào khác.

### 9.2 Ràng buộc theo Phần 0

| Được phép | Không được phép |
|---|---|
| Nhận payload, trả JSON theo schema | Gọi hàm ghi file/DB/Git |
| Trích dẫn nguyên văn làm căn cứ (`basis`) | Tự suy luận kết luận cuối (`flag`, quyết định sửa Standard) |
| Khai báo `unresolved` khi không đủ căn cứ | Đoán giá trị để tránh trả `unresolved` |
| Bị gọi lại (retry) khi response sai schema | Tự động retry vô hạn hoặc nới lỏng schema để "cho qua" |

### 9.3 Prompt cho mỗi Trạm AI phải kèm

1. Đúng 1 đoạn Schema output (Phần 4) — không mô tả bằng lời, dán thẳng JSON Schema vào system prompt.
2. Câu lệnh tường minh: *"Nếu không đủ căn cứ trong văn bản để kết luận, trả vào mảng `unresolved`, không suy đoán."* — đúng tinh thần Luật 16 (khai báo độ đầy đủ) đã dùng xuyên suốt các báo cáo thủ công trước đây.

---

## PHẦN 10 — KẾ HOẠCH MVP & CÁC PHASE PHÁT TRIỂN

### 10.1 Nguyên tắc chọn thứ tự Phase

Theo đúng bài học đã tự rút ra trong Blueprint (Bước 2 mục 10): **không chờ thiết kế "hoàn thiện" mới bắt đầu build** — build từng Trạm theo đúng thứ tự dữ liệu chảy qua, chạy thật trên 3 Project đã có (CGCT_v2, Uy Tín Cá Nhân, Quản Trị Thị Trường) làm dữ liệu thử nghiệm, và **đối chiếu kết quả phần mềm với kết quả thủ công đã có** (`Project_Audit_Report_CGCT_v2_2026-07-30.md`, `Standard_v2...md`) làm tiêu chí đúng/sai khách quan — tránh việc build xong mà không biết có đúng hay không.

### 10.2 Bảng Phase

| Phase | Tên | Mục tiêu | Trạm/thành phần | Đầu ra kiểm chứng được | Điều kiện chuyển Phase tiếp |
|---|---|---|---|---|---|
| **0** | Nền tảng kỹ thuật | Dựng khung chạy được, chưa có nghiệp vụ | Repo skeleton, FastAPI "hello world", Alembic migration cho DDL Phần 3, kết nối Git repo làm kho SSOT, CI chạy test rỗng | `GET /health` trả 200; DDL áp được lên Postgres trống | Không |
| **1** | Tiếp nhận + Đọc tài liệu | Tái tạo bằng phần mềm bước "kiểm kê" đang làm thủ công | Trạm Tiếp nhận (folder/file trước, ZIP/Git/Drive sau), Trạm Đọc tài liệu (parser docx/md trước — 2 định dạng đang dùng nhiều nhất) | Nạp lại đúng 1 trong 3 Project thật, số file đếm được khớp với bản kiểm kê thủ công đã có (đối chiếu `KIEM_KE_PROJECT_2026-07-28.md`) | Số liệu khớp bản kiểm kê thủ công |
| **2** | Rule Engine Nhóm B (thuần dữ liệu) | Cài đặt các rule **không cần AI**: R3, R4, R7 (Phần 8.2) | Trạm Tiêu chuẩn — phần thuần dữ liệu | Chạy trên CGCT_v2, phát hiện lại được ca E006/E007/E009 (đã biết trước kết quả đúng) mà không cần gọi AI | Tái tạo đúng ≥3 ca Evidence đã biết |
| **3** | AI Adapter + Trạm AI | Tích hợp Claude thật, chỉ cho phần cần đọc hiểu văn bản (R1, R2, R6, R5-phần trích số) | AI Adapter (Phần 9), Trạm Phân loại, Trạm Tiêu chuẩn — phần AI | Gán Maturity tự động cho CGCT_v2, đối chiếu với `Project_Audit_Report_CGCT_v2` — đo % khớp | % khớp ≥ ngưỡng do Nguyễn Thăng đặt sau khi xem số liệu thật (cố ý chưa đặt trước) |
| **4** | Kiểm toán + Bằng chứng + Cổng phê duyệt | Khép vòng: đề xuất → người dùng duyệt → ghi SSOT | Trạm Kiểm toán, Trạm Bằng chứng, UI Audit Run Review (Phần 7.2) | 1 `AuditRun` chạy end-to-end trên 1 Project thật, có ít nhất 1 lần Từ chối + 1 lần Sửa tay được ghi nhận đúng | Chạy được ≥1 vòng đầy đủ có cả 3 loại quyết định (Duyệt/Từ chối/Sửa) |
| **5** | Báo cáo + Dashboard | Tự động sinh Report đúng định dạng đang dùng thủ công | Trạm Báo cáo, UI Dashboard + Report Viewer | Report sinh ra so khớp cấu trúc với `Project_Audit_Report_CGCT_v2_2026-07-30.md` | Nguyễn Thăng xác nhận Report phần mềm dùng thay được bản thủ công |
| **6** | Mở rộng Rule Engine 6 nhóm còn lại + Cross-Project Audit | Chỉ bắt đầu sau khi có bằng chứng phần mềm chạy đúng trên **≥2 Project** | Rule mới cho nhóm A/C/D/E/F/G; Trạm Kiểm toán chạy liên Project | Cross-Project Report đầu tiên | Theo đúng Blueprint Bước 6 — ngưỡng "đủ Unit Audit Report" vẫn để Nguyễn Thăng đặt |

### 10.3 Rủi ro chính theo Phase

| Phase | Rủi ro dễ mắc | Cách phòng (kế thừa Working Protocol Draft v0.1) |
|---|---|---|
| 1 | Cố làm luôn cả 5 định dạng (docx/pdf/md/xlsx/csv) trước khi có định dạng nào chạy đúng | Chỉ 2 định dạng đang dùng nhiều nhất trước; định dạng khác chỉ thêm khi có Project thật cần |
| 2–3 | Coi rule thuần dữ liệu "dễ" nên bỏ qua bước đối chiếu với Evidence đã biết, ngỡ chạy được là đúng | Bắt buộc test bằng chính 12 ca trong `Evidence_Log_v1.0` làm bộ test case, không tự tạo dữ liệu giả |
| 3 | Đặt ngưỡng "% khớp đạt yêu cầu" trước khi có số liệu thật | Chạy trước, xem % thật, rồi mới đặt ngưỡng — không đảo ngược thứ tự |
| 4 | Bỏ qua nút "Sửa tay", chỉ làm Duyệt/Từ chối vì tưởng đủ | Phải có đủ 3 nhánh trước khi coi Phase 4 xong — nếu chỉ có 2 nhánh, UX sẽ ép người dùng phải Từ chối rồi làm lại thay vì sửa trực tiếp |
| 6 | Mở Cross-Project khi Rule Engine giữa các Project chưa chạy nhất quán | Đúng cảnh báo đã có ở Blueprint Bước 6 mục 10 — giữ nguyên, không audit gộp khi chưa ổn định |

### 10.4 Việc KHÔNG làm ở giai đoạn này (cố ý)

- Không dựng multi-tenant/multi-user — chỉ 1 người dùng thật.
- Không tách microservice.
- Không xây UI mobile.
- Không tự động hoá Trạm Bằng chứng tới mức tự kết luận sửa Standard — việc đó vẫn luôn cần cổng phê duyệt (Phần 0).
- Không bắt đầu Phase 6 trước khi Phase 1–5 chạy đúng trên **ít nhất 1** Project thật (không chỉ chạy trên dữ liệu giả lập).

---

*Hết bản thiết kế v0.1. Đây là thiết kế đầu tiên, chưa qua Validation — sẽ được sửa qua chính quá trình build từng Phase, đúng nguyên tắc "để Standard/thiết kế trưởng thành qua thực thi" đã dùng xuyên suốt các tài liệu trước. Nguyễn Thăng chốt việc dùng bản này làm điểm bắt đầu Phase 0.*
