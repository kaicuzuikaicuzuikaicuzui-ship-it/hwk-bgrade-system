# Hướng Dẫn Sử Dụng Hệ Thống Quản Lý B-Grade HWK

**Phiên bản**: 2.0
**Cập nhật lần cuối**: Ngày 09 tháng 03 năm 2026
**Tác giả**: Đội Quản Lý Chất Lượng HWK Vietnam
**Địa chỉ truy cập**: [https://b-grade-27c8d.web.app](https://b-grade-27c8d.web.app)

---

## Mục Lục

1. [Giới Thiệu Hệ Thống](#1-giới-thiệu-hệ-thống)
2. [Đối Tượng Sử Dụng](#2-đối-tượng-sử-dụng)
3. [Quy Trình Làm Việc Liên Tục (Daily Workflow)](#3-quy-trình-làm-việc-liên-tục-daily-workflow)
4. [Hướng Dẫn Chi Tiết Từng Trang](#4-hướng-dẫn-chi-tiết-từng-trang)
   - [4.1 Đăng Nhập](#41-đăng-nhập)
   - [4.2 Dashboard (Bảng Điều Khiển)](#42-dashboard-bảng-điều-khiển)
   - [4.3 Nhập B-Grade](#43-nhập-b-grade)
   - [4.4 Nhập Scan Sản Xuất](#44-nhập-scan-sản-xuất)
   - [4.5 Báo Cáo Hàng Ngày](#45-báo-cáo-hàng-ngày)
   - [4.6 Báo Cáo Chi Phí FOB](#46-báo-cáo-chi-phí-fob)
   - [4.7 Theo Dõi Repacking](#47-theo-dõi-repacking)
   - [4.8 Tạo Báo Cáo](#48-tạo-báo-cáo)
   - [4.9 Phân Tích Pareto](#49-phân-tích-pareto)
   - [4.10 Hiệu Suất Model](#410-hiệu-suất-model)
   - [4.11 Line Heatmap](#411-line-heatmap)
   - [4.12 Quản Lý Model](#412-quản-lý-model)
5. [Hỗ Trợ Đa Ngôn Ngữ](#5-hỗ-trợ-đa-ngôn-ngữ)
6. [Thông Số Kỹ Thuật](#6-thông-số-kỹ-thuật)
7. [Xử Lý Sự Cố](#7-xử-lý-sự-cố)
8. [Phụ Lục](#8-phụ-lục)

---

## 1. Giới Thiệu Hệ Thống

### 1.1 Tổng Quan

**HWK B-Grade System** là hệ thống quản lý chất lượng trên nền web, được xây dựng dành riêng cho nhà máy **Hwaseung Rach Gia (HWK Vietnam)** — nhà máy sản xuất giày Adidas tại Rạch Giá, tỉnh Kiên Giang, Việt Nam.

Hệ thống giúp theo dõi, phân tích và quản lý toàn diện các sản phẩm **B-Grade** — tức là những đôi giày không đạt tiêu chuẩn chất lượng của Adidas và không thể xuất hàng theo đơn đặt hàng chính.

### 1.2 B-Grade Là Gì?

**B-Grade** là thuật ngữ dùng trong ngành sản xuất giày để chỉ những sản phẩm **không đạt tiêu chuẩn chất lượng** do các lỗi như:

- Lỗi bề ngoài (Appearance): Nhăn, bẩn, méo mũi, méo gót...
- Lỗi độ bền (Durability): Đứt chỉ, trầy xước vật liệu, tróc sơn...
- Lỗi màu sắc (COLOR): Khác màu giữa đôi trái/phải hoặc so với tiêu chuẩn

Sản phẩm B-Grade không thể bán với giá FOB đầy đủ, gây thiệt hại tài chính trực tiếp cho nhà máy.

### 1.3 Tại Sao Cần Hệ Thống Này?

| Vấn đề trước đây | Giải pháp của hệ thống |
|-------------------|------------------------|
| Ghi chép lỗi bằng tay, dễ sai sót | Nhập dữ liệu trực tiếp trên web, kiểm tra tự động |
| Khó tổng hợp báo cáo kịp thời | Dashboard KPI thời gian thực, tự động làm mới |
| Không xác định được lỗi chính | Phân tích Pareto chỉ ra Top lỗi chiếm 80% |
| Không biết chuyền nào có vấn đề | Line Heatmap hiển thị trực quan theo màu |
| Tính chi phí thiệt hại thủ công | Tự động tính 40% FOB Cost Impact |
| Báo cáo tuần/tháng mất nhiều thời gian | Tạo báo cáo tự động, xuất Excel/CSV |

### 1.4 Chỉ Số KPI Mục Tiêu

| Chỉ số | Giá trị | Ý nghĩa |
|--------|---------|---------|
| **Tỷ lệ B-Grade mục tiêu** | **≤ 0.10%** | Tỷ lệ B-Grade trên tổng sản lượng scan phải ≤ 0.10% |
| **Ảnh hưởng FOB** | **40%** | Mỗi đôi B-Grade bị mất 40% giá FOB |
| **Số Building** | **4** | RG A, RG B, RG C, RG D |
| **Số Line/Building** | **Tối đa 22** | ASC 01-1 đến ASC 11-2 |
| **Số loại lỗi** | **36** | 36 loại lỗi tiêu chuẩn (9 Durability, 26 Appearance, 1 COLOR) |

### 1.5 Công Thức Tính Ảnh Hưởng FOB

```
Chi phí thiệt hại = Số lượng B-Grade × Giá FOB × 40%
```

**Ví dụ**: 3 đôi giày B-Grade, giá FOB = $15.00/đôi
→ Chi phí thiệt hại = 3 × $15.00 × 0.40 = **$18.00**

### 1.6 Thông Tin Nhà Máy

- **Tên nhà máy**: Hwaseung Rach Gia (HWK Vietnam)
- **Địa điểm**: Rạch Giá, Kiên Giang, Việt Nam
- **Sản phẩm**: Giày thể thao Adidas
- **Quy mô**: 4 Building sản xuất (RG A, RG B, RG C, RG D)

---

## 2. Đối Tượng Sử Dụng

Hệ thống được thiết kế cho 4 nhóm người dùng chính tại nhà máy:

### 2.1 Nhân Viên QC (Quality Control Inspector)

| Mục | Chi tiết |
|-----|---------|
| **Vai trò** | Phát hiện lỗi B-Grade tại hiện trường sản xuất và nhập dữ liệu |
| **Trang sử dụng chính** | Nhập B-Grade, Theo dõi Repacking |
| **Quy trình hàng ngày** | Kiểm tra sản phẩm → Phát hiện lỗi → Nhập dữ liệu vào hệ thống → Cập nhật trạng thái repacking |
| **Ngôn ngữ khuyên dùng** | Tiếng Việt (VI) |

### 2.2 Quản Lý QC (Quality Manager)

| Mục | Chi tiết |
|-----|---------|
| **Vai trò** | Phân tích báo cáo, xác định xu hướng lỗi, ra quyết định cải tiến |
| **Trang sử dụng chính** | Dashboard, Báo cáo hàng ngày, Phân tích Pareto, Hiệu suất Model |
| **Quy trình hàng ngày** | Kiểm tra KPI → Xem báo cáo → Phân tích lỗi chính → Đề xuất hành động khắc phục |
| **Ngôn ngữ khuyên dùng** | Tiếng Anh (EN) hoặc Tiếng Hàn (KR) |

### 2.3 Giám Đốc Nhà Máy / Ban Lãnh Đạo

| Mục | Chi tiết |
|-----|---------|
| **Vai trò** | Giám sát KPI tổng thể, quyết định chiến lược cải tiến chất lượng |
| **Trang sử dụng chính** | Dashboard, Báo cáo chi phí, Tạo báo cáo tuần/tháng |
| **Quy trình** | Xem KPI tổng quan → Đánh giá chi phí thiệt hại → So sánh hiệu suất giữa các building → Quyết định chiến lược |
| **Ngôn ngữ khuyên dùng** | Tiếng Hàn (KR) |

### 2.4 Nhân Viên IE (Industrial Engineering)

| Mục | Chi tiết |
|-----|---------|
| **Vai trò** | Nhập dữ liệu scan sản xuất hàng ngày (số lượng đôi đã sản xuất) |
| **Trang sử dụng chính** | Nhập Scan Sản Xuất |
| **Quy trình hàng ngày** | Thu thập số liệu scan từ các chuyền → Nhập vào hệ thống theo building |
| **Ngôn ngữ khuyên dùng** | Tiếng Việt (VI) |

---

## 3. Quy Trình Làm Việc Liên Tục (Daily Workflow)

Dưới đây là quy trình 12 bước mà các bộ phận thực hiện mỗi ngày / tuần / tháng:

### Bước 1: Đăng Nhập

- Truy cập [https://b-grade-27c8d.web.app](https://b-grade-27c8d.web.app)
- Nhập email công ty và mật khẩu
- Chọn ngôn ngữ phù hợp (EN/VI/KR)
- Nhấn **Sign In**

### Bước 2: Kiểm Tra KPI Trên Dashboard

- Sau khi đăng nhập, trang Dashboard hiển thị ngay
- Kiểm tra 4 thẻ KPI: B-Grade hôm nay, tỷ lệ tuần, tỷ lệ tháng, chi phí FOB
- Nếu tỷ lệ > 0.10% → cảnh báo đỏ xuất hiện, cần chú ý ngay

### Bước 3: Nhập Dữ Liệu Lỗi B-Grade (QC tại Hiện Trường)

- Vào menu **Nhập B-Grade**
- Chọn ngày, building, chuyền
- Nhập thông tin lỗi: model, loại lỗi, số lượng, quyết định xử lý, giá FOB
- Nhấn **Save All Entries** để lưu

### Bước 4: Nhập Dữ Liệu Scan Sản Xuất (Nhân Viên IE)

- Vào menu **Scan Sản Xuất**
- Chọn ngày và building
- Nhập tổng số lượng scan (sản lượng)
- Nhấn **Save Scan** để lưu
- Hệ thống tự động tính tỷ lệ B-Grade %

### Bước 5: Xem Báo Cáo Hàng Ngày

- Vào menu **Báo Cáo Hàng Ngày**
- Lọc theo ngày, building, model
- Xem danh sách chi tiết từng lỗi B-Grade
- Xuất CSV hoặc Excel nếu cần

### Bước 6: Phân Tích Ảnh Hưởng FOB Qua Báo Cáo Chi Phí

- Vào menu **Báo Cáo Chi Phí**
- Chọn năm cần xem
- Xem tổng chi phí thiệt hại, số lượng B-Grade, chi phí trung bình/đôi
- Phân tích biểu đồ xu hướng chi phí lũy kế và chi phí theo building

### Bước 7: Theo Dõi Trạng Thái Repacking

- Vào menu **Theo Dõi Repacking**
- Kiểm tra danh sách các lỗi có quyết định REPACKING
- Cập nhật trạng thái: PENDING → IN PROGRESS → COMPLETED
- Đảm bảo tất cả repacking được hoàn tất kịp thời

### Bước 8: Tạo Báo Cáo Tuần/Tháng Để In

- Vào menu **Tạo Báo Cáo**
- Chọn loại báo cáo: Tuần (Weekly) hoặc Tháng (Monthly)
- Chọn năm, tuần/tháng, ngôn ngữ báo cáo, building
- Nhấn **Generate Report** để tạo
- Xem trước và tải xuống Excel

### Bước 9: Xác Định Lỗi Chính Qua Phân Tích Pareto

- Vào menu **Phân Tích Pareto**
- Chọn khoảng thời gian và building
- Xem biểu đồ Pareto: Top lỗi chiếm 80% tổng B-Grade
- Xem phân bổ CTQ (Durability / Appearance / COLOR)
- Xem phân tích nguyên nhân gốc (Root Cause)

### Bước 10: So Sánh Hiệu Suất Theo Model

- Vào menu **Hiệu Suất Model**
- Chọn tháng và building
- Xem bảng xếp hạng model theo tỷ lệ B-Grade
- Model có > 50 đôi B-Grade/tháng sẽ được cảnh báo đỏ
- Click vào model để xem chi tiết lỗi

### Bước 11: Xác Định Chuyền Có Vấn Đề Qua Line Heatmap

- Vào menu **Line Heatmap**
- Chọn năm và building
- Xem bản đồ nhiệt theo chuyền (hàng) và tuần (cột)
- Màu đỏ = chuyền có tỷ lệ B-Grade > 0.10% → cần kiểm tra ngay

### Bước 12: Quản Lý Dữ Liệu Master Model

- Vào menu **Quản Lý Model**
- Thêm model mới: nhập tên, season, giá FOB
- Sửa thông tin model hiện có
- Vô hiệu hóa model không còn sản xuất

---

## 4. Hướng Dẫn Chi Tiết Từng Trang

### 4.1 Đăng Nhập

![Màn hình đăng nhập](screenshots/01_login.png)

#### Mục đích

Trang đăng nhập là cổng vào hệ thống, đảm bảo chỉ những nhân viên được cấp quyền mới có thể truy cập và quản lý dữ liệu B-Grade.

#### Các tính năng chính

- **Đăng nhập bằng email**: Sử dụng email công ty (@hsvina.com) và mật khẩu
- **Hiển thị/Ẩn mật khẩu**: Nhấn biểu tượng con mắt bên phải ô mật khẩu
- **Chọn ngôn ngữ**: Chọn EN/VI/KR ngay từ màn hình đăng nhập
- **Ghi nhớ phiên đăng nhập**: Không cần đăng nhập lại khi mở trình duyệt (trong phiên)
- **Giao diện Dark Theme**: Nền tối, dễ nhìn trong môi trường nhà máy

#### Hướng dẫn sử dụng từng bước

1. Mở trình duyệt web (Chrome, Firefox, Edge, Safari)
2. Truy cập địa chỉ: **https://b-grade-27c8d.web.app**
3. Tại ô **Email**, nhập địa chỉ email công ty (ví dụ: `tên@hsvina.com`)
4. Tại ô **Password**, nhập mật khẩu được cấp
5. (Tùy chọn) Nhấn biểu tượng 👁 để kiểm tra mật khẩu đã nhập đúng chưa
6. Nhấn nút **Sign In**
7. Nếu thành công, hệ thống chuyển sang trang Dashboard

#### Mẹo / Lưu ý

> **Lưu ý quan trọng:**
> - Kiểm tra phím **Caps Lock** nếu đăng nhập thất bại
> - Nếu quên mật khẩu, liên hệ bộ phận IT để được đặt lại
> - Nên sử dụng trình duyệt **Google Chrome** để có trải nghiệm tốt nhất
> - Hệ thống sẽ tự động đăng xuất khi phiên hết hạn — chỉ cần đăng nhập lại

---

### 4.2 Dashboard (Bảng Điều Khiển)

![Bảng điều khiển Dashboard](screenshots/02_dashboard.png)

#### Mục đích

Dashboard là trang tổng quan, giúp người dùng nắm bắt nhanh tình hình B-Grade của toàn nhà máy trong ngày, tuần và tháng hiện tại.

#### Các tính năng chính

- **4 thẻ KPI** hiển thị chỉ số quan trọng nhất
- **Biểu đồ xu hướng tuần** (Line Chart): Theo dõi tỷ lệ B-Grade qua từng ngày trong tuần
- **Biểu đồ phân bổ theo Building** (Pie Chart): So sánh tỷ trọng B-Grade giữa RG A, B, C, D
- **Biểu đồ CTQ** (Bar Chart): Phân bổ lỗi theo nhóm Durability / Appearance / COLOR
- **Danh sách nhập gần đây**: Hiển thị các dòng dữ liệu B-Grade mới nhất
- **Tự động làm mới**: Dữ liệu cập nhật mỗi 5 phút
- **Cảnh báo KPI**: Thông báo khi tỷ lệ vượt mục tiêu 0.10%

#### Chi tiết 4 thẻ KPI

| Thẻ | Nội dung | Cách đọc |
|-----|---------|---------|
| **TODAY'S B-GRADE** | Tổng số đôi B-Grade nhập trong ngày hôm nay | Con số càng nhỏ càng tốt |
| **THIS WEEK %** | Tỷ lệ B-Grade tuần hiện tại | Xanh lá: ≤ 0.10% (Đạt), Vàng: 0.10% - 0.15% (Cảnh báo), Đỏ: > 0.15% (Nguy hiểm) |
| **THIS MONTH %** | Tỷ lệ B-Grade tháng hiện tại | Cùng thang màu như tuần |
| **MTD FOB COST** | Tổng chi phí thiệt hại FOB lũy kế trong tháng (USD) | Con số càng nhỏ càng tốt |

#### Hướng dẫn sử dụng từng bước

1. Sau khi đăng nhập, Dashboard tự động hiển thị
2. Kiểm tra **4 thẻ KPI** ở phần trên cùng:
   - Nếu thẻ có viền/nền **đỏ** → tỷ lệ B-Grade đang vượt mục tiêu, cần hành động ngay
   - Nếu thẻ có viền/nền **xanh lá** → tình hình ổn, tiếp tục duy trì
3. Xem **biểu đồ xu hướng tuần** để phát hiện ngày nào có tỷ lệ tăng đột biến
4. Xem **biểu đồ phân bổ Building** để biết building nào đóng góp nhiều B-Grade nhất
5. Xem **biểu đồ CTQ** để biết nhóm lỗi nào chiếm tỷ trọng cao nhất
6. Cuộn xuống xem **danh sách nhập gần đây** để nắm tình hình mới nhất
7. Nhấn nút **Refresh** (góc phải) nếu muốn cập nhật dữ liệu ngay lập tức

#### Mẹo / Lưu ý

> - Dashboard tự động làm mới mỗi **5 phút** — xem dòng "Last updated" để biết thời điểm cập nhật cuối
> - Khi tỷ lệ B-Grade vượt 0.10%, hệ thống sẽ hiện **cảnh báo Toast** ở góc màn hình
> - Sử dụng Dashboard vào đầu ca làm việc để nắm bắt tình hình nhanh nhất
> - Các biểu đồ có thể di chuột vào để xem số liệu chi tiết (tooltip)

---

### 4.3 Nhập B-Grade

![Màn hình nhập B-Grade](screenshots/03_bgrade_entry.png)

#### Mục đích

Đây là trang quan trọng nhất cho nhân viên QC — nơi nhập dữ liệu lỗi B-Grade phát hiện tại hiện trường sản xuất. Trang hỗ trợ nhập nhiều dòng cùng lúc theo dạng bảng.

#### Các tính năng chính

- **Nhập nhiều dòng đồng thời**: Thêm nhiều dòng lỗi trong cùng một lần nhập
- **Tự động tính 40% Cost**: Chi phí FOB được tính tự động khi nhập số lượng và giá FOB
- **Danh sách lỗi 36 loại**: Dropdown chọn lỗi có hỗ trợ tiếng Việt
- **Tiêu đề bảng cố định**: Khi cuộn xuống, tiêu đề cột vẫn hiển thị
- **Phản hồi ngay**: Toast thông báo thành công/thất bại sau khi lưu

#### Các trường dữ liệu

| Trường | Bắt buộc | Mô tả | Ví dụ |
|--------|----------|-------|-------|
| **Date** | Có | Ngày phát hiện lỗi (mặc định: hôm nay) | 2026-03-09 |
| **Building** | Có | Nhà xưởng phát hiện lỗi | RG A, RG B, RG C, RG D |
| **Line** | Có | Chuyền sản xuất | ASC 01-1 ~ ASC 11-2 |
| **Model** | Có | Mã/tên model giày | Ví dụ: ULTRABOOST 5 |
| **PO No** | Không | Số PO (Purchase Order) | 901xxxxxx |
| **PGSC** | Không | Mã PGSC | A-XX0000 |
| **Size** | Không | Kích cỡ giày | 38, 39, 40, 41... |
| **Quantity** | Có | Số đôi bị lỗi (mặc định: 1) | 1, 2, 3... |
| **Decision** | Không | Quyết định xử lý | CAN NOT REPAIR / CAN REPAIR / AQL / REPACKING |
| **Issue Part** | Không | Bộ phận bị lỗi | UPPER, BOTTOM, INSOLE, LACE, TONGUE, WHOLE SHOE |
| **Defect Name** | Có | Tên lỗi (chọn từ 36 loại) | BROKEN STITCHING (ĐỨT CHỈ) |
| **PIC** | Không | Bộ phận chịu trách nhiệm | Bộ phận liên quan |
| **Root Cause** | Không | Nguyên nhân gốc | OPERATOR ERROR, MATERIAL DEFECT, MACHINE ISSUE, DESIGN ISSUE, PROCESS GAP |
| **FOB Price** | Có | Giá FOB của model (USD) | 12.50 |
| **Remark** | Không | Ghi chú thêm | Tự do nhập |

#### Hướng dẫn sử dụng từng bước

1. Từ menu bên trái, chọn **Nhập B-Grade** (hoặc **B-Grade Entry**)
2. **Bước 1 — Chọn thông tin chung**:
   - Chọn **Ngày** (Date): Mặc định là hôm nay, có thể chọn ngày khác
   - Chọn **Building**: RG A, RG B, RG C, hoặc RG D
   - Chọn **Line**: Danh sách chuyền sẽ hiện ra sau khi chọn building
3. **Bước 2 — Nhập chi tiết lỗi trong bảng**:
   - Chọn **Model** từ danh sách dropdown
   - Chọn **Defect Name** (tên lỗi) — hiển thị bằng ngôn ngữ đang dùng
   - Nhập **Quantity** (số lượng đôi bị lỗi)
   - Nhập **FOB Price** (giá FOB bằng USD)
   - Hệ thống tự động tính **40% Cost** = Quantity × FOB Price × 0.40
   - Điền các trường khác nếu có (PO No, Decision, Root Cause...)
4. **Bước 3 — Thêm dòng mới (nếu cần)**:
   - Nhấn nút **+ Add Row** để thêm dòng lỗi mới
   - Có thể thêm nhiều dòng trước khi lưu
5. **Bước 4 — Lưu dữ liệu**:
   - Nhấn nút **Save All Entries** để lưu tất cả các dòng
   - Chờ thông báo Toast xác nhận thành công

#### Mẹo / Lưu ý

> - Sử dụng phím **Tab** để di chuyển nhanh giữa các ô trong bảng
> - Phím **Shift + Tab** để quay lại ô trước đó
> - Các trường có dấu ***** (sao) là bắt buộc — không thể lưu nếu bỏ trống
> - Nếu không thấy model trong danh sách, liên hệ quản lý để thêm model trong trang **Quản Lý Model**
> - Nên nhập dữ liệu ngay khi phát hiện lỗi để đảm bảo tính chính xác
> - Có thể xóa dòng không cần thiết trước khi lưu

---

### 4.4 Nhập Scan Sản Xuất

![Màn hình nhập scan sản xuất](screenshots/04_scan_entry.png)

#### Mục đích

Trang này dành cho nhân viên IE để nhập số lượng sản phẩm đã scan (sản lượng thực tế) theo từng building mỗi ngày. Dữ liệu này là mẫu số để tính tỷ lệ B-Grade %.

#### Các tính năng chính

- **Nhập sản lượng scan theo building**: Mỗi building nhập riêng
- **Tự động tính tỷ lệ B-Grade dự kiến**: Hiển thị ngay sau khi nhập
- **Giao diện đơn giản**: Ít trường, nhập nhanh

#### Công thức tính tỷ lệ B-Grade

```
Tỷ lệ B-Grade (%) = (Số lượng B-Grade ÷ Số lượng Scan sản xuất) × 100
```

**Ví dụ**: Building RG A có 5 đôi B-Grade, tổng scan 6,000 đôi
→ Tỷ lệ = (5 ÷ 6000) × 100 = **0.083%** → Đạt mục tiêu (< 0.10%)

#### Hướng dẫn sử dụng từng bước

1. Từ menu bên trái, chọn **Scan Sản Xuất** (hoặc **Scan Entry**)
2. Chọn **Date** (ngày sản xuất)
3. Chọn **Building** (RG A, RG B, RG C, hoặc RG D)
4. Nhập số lượng vào ô **Production Scan Qty** (tổng đôi giày đã scan trong ngày)
5. Hệ thống hiển thị **tỷ lệ B-Grade dự kiến** dựa trên dữ liệu B-Grade đã nhập
6. Nhấn nút **Save Scan** để lưu
7. Toast thông báo kết quả lưu

#### Mẹo / Lưu ý

> - **Nhập scan trước khi kết thúc ca** để đảm bảo Dashboard có dữ liệu chính xác
> - Nếu chưa nhập scan, tỷ lệ B-Grade % trên Dashboard sẽ không chính xác
> - Mỗi building cần nhập riêng — không gộp chung
> - Nếu cần sửa số liệu đã nhập, nhập lại cùng ngày và building sẽ ghi đè

---

### 4.5 Báo Cáo Hàng Ngày

![Màn hình báo cáo hàng ngày](screenshots/05_daily_report.png)

#### Mục đích

Trang báo cáo hàng ngày cho phép xem, lọc và xuất dữ liệu B-Grade theo các tiêu chí khác nhau. Đây là công cụ chính để quản lý QC theo dõi tình hình chi tiết.

#### Các tính năng chính

- **Bộ lọc linh hoạt**: Lọc theo ngày, building, model
- **Thông tin tóm tắt**: Tổng số bản ghi, tổng B-Grade, tổng chi phí FOB
- **Sắp xếp bảng**: Click vào tiêu đề cột để sắp xếp tăng/giảm
- **Mã màu Decision**: Hiển thị màu theo loại quyết định xử lý
- **Xuất dữ liệu**: Hỗ trợ CSV và Excel

#### Chi tiết bộ lọc

| Bộ lọc | Mô tả |
|--------|-------|
| **From Date** | Ngày bắt đầu |
| **To Date** | Ngày kết thúc |
| **Building** | Lọc theo building (All / RG A / RG B / RG C / RG D) |
| **Model** | Tìm kiếm theo tên model |

#### Thông tin tóm tắt (Summary)

- **Records**: Số dòng dữ liệu thỏa mãn bộ lọc
- **Total B-Grade**: Tổng số đôi B-Grade
- **FOB Cost Impact**: Tổng chi phí thiệt hại FOB (USD)

#### Mã màu Decision (Quyết định xử lý)

| Màu | Quyết định | Ý nghĩa |
|-----|-----------|---------|
| Đỏ | CAN NOT REPAIR | Không thể sửa chữa — thiệt hại hoàn toàn |
| Vàng | REPACKING | Cần đóng gói lại — theo dõi trong Repacking Tracker |
| Xám | CAN REPAIR / AQL / Khác | Có thể sửa hoặc xử lý khác |

#### Hướng dẫn sử dụng từng bước

1. Từ menu bên trái, chọn **Báo Cáo Hàng Ngày** (hoặc **Daily Report**)
2. Đặt **From Date** và **To Date** cho khoảng thời gian cần xem
3. (Tùy chọn) Chọn **Building** cụ thể hoặc để **All** để xem tất cả
4. (Tùy chọn) Nhập **tên model** để tìm kiếm
5. Xem **thông tin tóm tắt** ở phần trên bảng
6. Xem **bảng chi tiết** — click vào tiêu đề cột để sắp xếp
7. Để xuất dữ liệu:
   - Nhấn nút **CSV** để tải xuống file CSV (mở bằng Excel hoặc Google Sheets)
   - Nhấn nút **Excel** để tải xuống file .xlsx

#### Mẹo / Lưu ý

> - Sử dụng bộ lọc **ngày** để so sánh dữ liệu giữa các ngày
> - Xuất **Excel** để chia sẻ với các bộ phận khác hoặc lưu trữ
> - Bảng hỗ trợ **cuộn ngang** nếu có nhiều cột — kéo thanh cuộn phía dưới
> - Nếu không thấy dữ liệu, kiểm tra lại bộ lọc ngày và building

---

### 4.6 Báo Cáo Chi Phí FOB

![Màn hình báo cáo chi phí FOB](screenshots/06_cost_report.png)

#### Mục đích

Trang báo cáo chi phí giúp ban lãnh đạo và quản lý QC nắm bắt tác động tài chính của B-Grade — tổng chi phí thiệt hại theo tháng, theo building, và xu hướng lũy kế trong năm.

#### Các tính năng chính

- **3 thẻ tóm tắt**: Tổng chi phí, tổng số đôi, chi phí trung bình/đôi
- **Bảng chi phí hàng tháng**: Số lượng B-Grade, chi phí FOB, lũy kế theo từng tháng
- **Biểu đồ xu hướng lũy kế** (Cumulative Cost Trend): Đường cong chi phí tích lũy
- **Biểu đồ chi phí theo Building** (Cost by Building): So sánh giữa 4 building

#### Công thức FOB Cost Impact

```
Cost Impact = Số lượng B-Grade × Giá FOB × 40%
```

Sản phẩm B-Grade được bán với giá chỉ bằng 40% giá FOB gốc. Phần 40% này chính là khoản thiệt hại nhà máy phải chịu.

#### Chi tiết 3 thẻ tóm tắt

| Thẻ | Mô tả |
|-----|-------|
| **Total Cost Impact** | Tổng chi phí thiệt hại FOB trong năm (USD) |
| **Total B-Grade Pairs** | Tổng số đôi B-Grade trong năm |
| **Avg Cost per Pair** | Chi phí thiệt hại trung bình mỗi đôi B-Grade (USD) |

#### Bảng chi phí hàng tháng

| Cột | Mô tả |
|-----|-------|
| **Month** | Tháng |
| **B-Grade Qty** | Số đôi B-Grade trong tháng |
| **FOB Cost Impact** | Chi phí thiệt hại trong tháng (USD) |
| **Cumulative** | Chi phí lũy kế từ đầu năm (USD) |

#### Hướng dẫn sử dụng từng bước

1. Từ menu bên trái, chọn **Báo Cáo Chi Phí** (hoặc **Cost Report**)
2. Chọn **năm** từ dropdown ở phần trên
3. Xem **3 thẻ tóm tắt** để nắm tổng quan chi phí năm
4. Xem **bảng chi phí hàng tháng** để biết chi tiết từng tháng
5. Xem **biểu đồ Cumulative Cost Trend** để theo dõi xu hướng tăng
6. Xem **biểu đồ Cost by Building** để biết building nào gây thiệt hại nhiều nhất
7. Di chuột vào biểu đồ để xem số liệu chi tiết (tooltip)

#### Mẹo / Lưu ý

> - So sánh chi phí giữa các tháng để phát hiện xu hướng tăng/giảm
> - Nếu chi phí của một building tăng đột biến, kết hợp với **Pareto** và **Heatmap** để tìm nguyên nhân
> - Báo cáo chi phí là công cụ quan trọng cho **họp quản lý hàng tháng**
> - Giá trị lũy kế (Cumulative) giúp so sánh với ngân sách/mục tiêu năm

---

### 4.7 Theo Dõi Repacking

![Màn hình theo dõi repacking](screenshots/07_repacking.png)

#### Mục đích

Trang theo dõi Repacking giúp quản lý tiến độ đóng gói lại các sản phẩm B-Grade có quyết định xử lý là **REPACKING**. Đảm bảo không có lô hàng nào bị bỏ sót.

#### Các tính năng chính

- **Danh sách repacking**: Tự động lấy từ các lỗi có Decision = REPACKING
- **3 trạng thái quản lý**: PENDING → IN PROGRESS → COMPLETED
- **Cập nhật trạng thái nhanh**: Chọn trạng thái từ dropdown, tự động lưu
- **Mã màu trạng thái**: Dễ phân biệt bằng mắt

#### Chi tiết 3 trạng thái

| Trạng thái | Mã màu | Ý nghĩa |
|-----------|--------|---------|
| **PENDING** | Vàng/Cam | Đang chờ xử lý — chưa bắt đầu repacking |
| **IN PROGRESS** | Xanh dương | Đang trong quá trình đóng gói lại |
| **COMPLETED** | Xanh lá | Đã hoàn tất repacking |

#### Hướng dẫn sử dụng từng bước

1. Từ menu bên trái, chọn **Theo Dõi Repacking** (hoặc **Repacking Tracker**)
2. Xem danh sách tất cả các lỗi B-Grade có quyết định REPACKING
3. Kiểm tra cột **Status** (Trạng thái):
   - Nếu **PENDING**: Sản phẩm chưa được xử lý
   - Nếu **IN PROGRESS**: Đang đóng gói lại
   - Nếu **COMPLETED**: Đã hoàn tất
4. Để cập nhật trạng thái:
   - Click vào dropdown trạng thái của dòng cần cập nhật
   - Chọn trạng thái mới
   - Hệ thống tự động lưu và hiển thị Toast xác nhận
5. Theo dõi số lượng PENDING để đảm bảo xử lý kịp thời

#### Mẹo / Lưu ý

> - Kiểm tra trang này **mỗi ngày** để không bỏ sót repacking
> - Ưu tiên xử lý các lỗi **PENDING** lâu ngày
> - Trạng thái được lưu tự động — không cần nhấn nút Save riêng
> - Nếu repacking không thành công, có thể chuyển quyết định khác tại trang Báo Cáo

---

### 4.8 Tạo Báo Cáo

![Màn hình tạo báo cáo](screenshots/08_report_generator.png)

#### Mục đích

Trang tạo báo cáo cho phép tự động tạo báo cáo tuần hoặc tháng với đầy đủ số liệu, sẵn sàng để in hoặc gửi email. Hỗ trợ 3 ngôn ngữ cho báo cáo.

#### Các tính năng chính

- **2 loại báo cáo**: Tuần (Weekly) và Tháng (Monthly)
- **3 ngôn ngữ báo cáo**: Tiếng Anh, Tiếng Việt, Tiếng Hàn
- **Chọn building**: Có thể chọn nhiều building cùng lúc
- **Xem trước báo cáo**: Preview trước khi tải xuống
- **Xuất Excel**: Tải xuống file .xlsx

#### Cài đặt báo cáo

| Tùy chọn | Mô tả | Giá trị |
|----------|-------|---------|
| **Report Type** | Loại báo cáo | Weekly (Tuần) / Monthly (Tháng) |
| **Year** | Năm báo cáo | 2025, 2026... |
| **Week / Month** | Tuần hoặc tháng cụ thể | W1-W52 hoặc Tháng 1-12 |
| **Report Language** | Ngôn ngữ nội dung báo cáo | EN / VI / KR |
| **Buildings** | Building cần đưa vào báo cáo | RG A, RG B, RG C, RG D (nhiều lựa chọn) |

#### Hướng dẫn sử dụng từng bước

1. Từ menu bên trái, chọn **Tạo Báo Cáo** (hoặc **Report Generator**)
2. Chọn **Report Type**: Weekly hoặc Monthly
3. Chọn **Year**: Năm cần tạo báo cáo
4. Chọn **Week** (nếu Weekly) hoặc **Month** (nếu Monthly)
5. Chọn **Report Language**: Ngôn ngữ cho nội dung báo cáo
   - EN: Tiêu đề và nội dung bằng tiếng Anh
   - VI: Tiêu đề và nội dung bằng tiếng Việt
   - KR: Tiêu đề và nội dung bằng tiếng Hàn
6. Chọn **Buildings**: Tick chọn các building cần đưa vào (có thể chọn nhiều)
7. Nhấn nút **Generate Report**
8. Xem **bản xem trước** (Preview) trên màn hình
9. Nhấn nút **Download Excel** để tải file .xlsx về máy

#### Mẹo / Lưu ý

> - Tạo báo cáo **tuần** vào thứ Hai đầu tuần để tổng kết tuần trước
> - Tạo báo cáo **tháng** vào ngày 1 tháng sau để tổng kết tháng trước
> - Chọn ngôn ngữ **KR** khi gửi báo cáo cho ban lãnh đạo Hàn Quốc
> - File Excel có thể mở trực tiếp bằng Microsoft Excel hoặc Google Sheets
> - Kiểm tra popup blocker nếu tải xuống không hoạt động

---

### 4.9 Phân Tích Pareto

![Màn hình phân tích Pareto](screenshots/09_pareto_analysis.png)

#### Mục đích

Phân tích Pareto áp dụng nguyên tắc 80/20 để xác định những loại lỗi chiếm tỷ trọng lớn nhất. Giúp quản lý QC tập trung nguồn lực vào giải quyết các lỗi có tác động lớn nhất.

#### Nguyên tắc Pareto (80/20)

> **80% tổng lỗi B-Grade đến từ 20% loại lỗi.** Nếu giải quyết được Top 3-5 lỗi hàng đầu, tỷ lệ B-Grade sẽ giảm đáng kể.

#### Các tính năng chính

- **Biểu đồ Pareto**: Cột (số lượng lỗi) + Đường (tỷ lệ lũy kế %)
- **Key Insight**: Hiển thị "Top 3 defects account for XX.X% of all B-grade"
- **Biểu đồ CTQ Breakdown** (Pie Chart): Phân bổ theo Durability / Appearance / COLOR
- **Phân tích Root Cause**: Biểu đồ nguyên nhân gốc
- **Bộ lọc**: Theo ngày và building

#### Chi tiết biểu đồ Pareto

- **Trục X**: Tên loại lỗi (sắp xếp giảm dần theo số lượng)
- **Trục Y trái**: Số lượng lỗi (cột)
- **Trục Y phải**: Tỷ lệ lũy kế % (đường)
- **Đường 80%**: Đường ngang đánh dấu mốc 80% — các lỗi bên trái đường này cần ưu tiên

#### CTQ Breakdown (Phân loại chất lượng)

| Nhóm CTQ | Mô tả | Số loại lỗi |
|----------|-------|-------------|
| **Durability** (Độ bền) | Lỗi ảnh hưởng tuổi thọ sản phẩm | 9 loại |
| **Appearance** (Bề ngoài) | Lỗi ảnh hưởng thẩm mỹ | 26 loại |
| **COLOR** (Màu sắc) | Lỗi khác màu | 1 loại |

#### Hướng dẫn sử dụng từng bước

1. Từ menu bên trái, chọn **Phân Tích Pareto** (hoặc **Pareto Analysis**)
2. Đặt **From Date** và **To Date** cho khoảng thời gian phân tích
3. (Tùy chọn) Chọn **Building** cụ thể hoặc để All
4. Xem **Key Insight** ở phần trên: "Top 3 defects account for XX.X%"
5. Xem **biểu đồ Pareto**:
   - Các cột cao nhất (bên trái) là lỗi cần ưu tiên giải quyết
   - Đường lũy kế cho biết bao nhiêu % tổng lỗi được giải quyết nếu khắc phục các lỗi này
6. Xem **CTQ Breakdown** để biết nhóm lỗi nào (Durability/Appearance/COLOR) chiếm nhiều nhất
7. Xem **Root Cause Analysis** để hiểu nguyên nhân chính

#### Mẹo / Lưu ý

> - Tập trung giải quyết **Top 3-5 lỗi** sẽ mang lại hiệu quả lớn nhất
> - So sánh Pareto giữa các tháng để xem xu hướng thay đổi
> - Kết hợp Pareto với **Line Heatmap** để biết lỗi xảy ra ở chuyền nào
> - Sử dụng phân tích này trong **họp chất lượng hàng tuần**
> - Root Cause giúp xác định hành động khắc phục cụ thể (đào tạo công nhân, kiểm tra vật liệu, bảo trì máy...)

---

### 4.10 Hiệu Suất Model

![Màn hình hiệu suất model](screenshots/10_model_performance.png)

#### Mục đích

Phân tích B-Grade theo từng model giày, giúp xác định model nào có tỷ lệ lỗi cao nhất và cần chú ý đặc biệt.

#### Các tính năng chính

- **Bảng xếp hạng model**: Sắp xếp theo số lượng B-Grade giảm dần
- **Cảnh báo model nguy hiểm**: Model có > 50 đôi B-Grade/tháng được đánh dấu đỏ
- **Chi tiết lỗi theo model**: Click để xem phân bổ lỗi chi tiết
- **Lịch sử nhập gần đây**: Xem các dòng nhập gần nhất cho model đó

#### Bộ lọc

| Bộ lọc | Mô tả |
|--------|-------|
| **Month** | Tháng phân tích |
| **Building** | Building cần xem (All hoặc cụ thể) |

#### Quy tắc cảnh báo

| Điều kiện | Hiển thị |
|-----------|---------|
| B-Grade ≤ 50 đôi/tháng | Bình thường — nền trắng |
| B-Grade > 50 đôi/tháng | **Cảnh báo** — nền đỏ, biểu tượng ⚠️, thông báo ở đầu trang |

#### Hướng dẫn sử dụng từng bước

1. Từ menu bên trái, chọn **Hiệu Suất Model** (hoặc **Model Performance**)
2. Chọn **Month** (tháng) cần phân tích
3. (Tùy chọn) Chọn **Building** cụ thể
4. Xem **bảng xếp hạng model**:
   - Model ở đầu bảng là model có nhiều B-Grade nhất
   - Dòng nền **đỏ** với ⚠️ = model vượt ngưỡng 50 đôi/tháng
5. **Click vào dòng model** để mở rộng chi tiết:
   - **Defect Breakdown**: Phân bổ lỗi của model đó (lỗi nào nhiều nhất)
   - **Recent Entries**: Các dòng nhập B-Grade gần đây nhất
6. Dựa trên phân tích, đề xuất hành động cho model có vấn đề

#### Mẹo / Lưu ý

> - Model mới ra chuyền thường có tỷ lệ B-Grade cao hơn — theo dõi trong 2-4 tuần đầu
> - So sánh hiệu suất model giữa các building để phát hiện vấn đề cụ thể
> - Kết hợp với **Pareto** để biết model nào có lỗi gì nhiều nhất
> - Cảnh báo > 50 đôi/tháng là ngưỡng mặc định — cần báo cáo cho quản lý ngay

---

### 4.11 Line Heatmap

![Màn hình Line Heatmap](screenshots/11_line_heatmap.png)

#### Mục đích

Line Heatmap (Bản đồ nhiệt theo chuyền) là công cụ trực quan giúp xác định nhanh chuyền sản xuất nào, tuần nào có vấn đề B-Grade. Sử dụng mã màu để phân loại mức độ nghiêm trọng.

#### Các tính năng chính

- **Bản đồ nhiệt theo chuyền và tuần**: Hàng = Chuyền, Cột = Tuần
- **Mã màu 4 mức**: Xám / Xanh lá / Vàng / Đỏ
- **Bộ lọc**: Theo năm và building
- **Tooltip**: Di chuột vào ô để xem số liệu chi tiết

#### Bảng chú giải màu

| Màu | Tỷ lệ B-Grade | Trạng thái | Hành động |
|-----|---------------|-----------|-----------|
| **Xám** | Không có dữ liệu | N/A | Không có sản xuất hoặc chưa nhập dữ liệu |
| **Xanh lá** | < 0.05% | Tốt (Good) | Tiếp tục duy trì |
| **Vàng** | 0.05% - 0.10% | Cảnh báo (Warning) | Theo dõi sát, phòng ngừa |
| **Đỏ** | > 0.10% | Nguy hiểm (Critical) | Cần hành động ngay — kiểm tra chuyền |

#### Cấu trúc Heatmap

- **Hàng (Row)**: Chuyền sản xuất (ASC 01-1 ~ ASC 11-2), tùy theo building
- **Cột (Column)**: Tuần trong năm (W1 ~ W52)
- **Ô (Cell)**: Tỷ lệ B-Grade % của chuyền đó trong tuần đó

#### Hướng dẫn sử dụng từng bước

1. Từ menu bên trái, chọn **Line Heatmap**
2. Chọn **Year** (năm) cần xem
3. Chọn **Building** (RG A, RG B, RG C, hoặc RG D)
4. Xem bản đồ nhiệt:
   - **Ô đỏ** = chuyền + tuần có tỷ lệ B-Grade vượt mục tiêu → cần điều tra ngay
   - **Ô vàng** = cảnh báo, cần theo dõi sát
   - **Ô xanh lá** = tốt, tiếp tục duy trì
   - **Ô xám** = không có dữ liệu
5. Di chuột vào ô bất kỳ để xem **tooltip** với số liệu chi tiết (tỷ lệ %, số lượng...)
6. Tìm các **dải đỏ liên tục** (cùng chuyền, nhiều tuần liên tiếp) → chuyền có vấn đề mãn tính

#### Mẹo / Lưu ý

> - **Dải đỏ theo hàng** (cùng chuyền, nhiều tuần): Chuyền có vấn đề cố định → kiểm tra công nhân, máy móc, quy trình
> - **Dải đỏ theo cột** (cùng tuần, nhiều chuyền): Vấn đề chung toàn building → kiểm tra nguyên vật liệu, điều kiện môi trường
> - **Ô đỏ đơn lẻ**: Có thể là sự cố nhất thời → theo dõi tuần sau
> - Sử dụng Heatmap trong **họp sản xuất hàng tuần** để trình bày trực quan
> - Kết hợp với **Pareto** để biết ô đỏ xảy ra lỗi gì

---

### 4.12 Quản Lý Model

![Màn hình quản lý model](screenshots/12_model_management.png)

#### Mục đích

Trang quản lý model cho phép quản trị viên thêm, sửa và vô hiệu hóa thông tin model giày. Dữ liệu model được sử dụng trong toàn bộ hệ thống (nhập B-Grade, báo cáo, phân tích).

#### Các tính năng chính

- **Danh sách model**: Hiển thị tất cả model với thông tin chi tiết
- **Tìm kiếm model**: Tìm nhanh theo tên model
- **Thêm model mới**: Nút + Add Model
- **Sửa thông tin**: Chỉnh sửa tên, season, giá FOB
- **Vô hiệu hóa**: Ẩn model khỏi danh sách chọn (thay vì xóa)

#### Thông tin model

| Trường | Mô tả | Ví dụ |
|--------|-------|-------|
| **Model Name** | Tên model giày | ULTRABOOST 5 |
| **Season** | Mùa sản xuất | SS25, FW25, SS26, FW26 |
| **FOB Price** | Giá FOB (USD) | 15.00 |
| **Active** | Trạng thái hoạt động | Active (Đang sử dụng) / Inactive (Ngừng) |

#### Hướng dẫn sử dụng từng bước

**Thêm model mới:**

1. Từ menu bên trái, chọn **Quản Lý Model** (hoặc **Model Management**)
2. Nhấn nút **+ Add Model**
3. Điền thông tin:
   - **Model Name**: Nhập tên model (bắt buộc)
   - **Season**: Chọn mùa sản xuất (SS25, FW25, SS26, FW26)
   - **FOB Price**: Nhập giá FOB bằng USD (bắt buộc)
   - **Active**: Mặc định là Active
4. Nhấn **Save** để lưu

**Sửa model:**

1. Tìm model trong danh sách (sử dụng ô tìm kiếm nếu cần)
2. Nhấn nút **Edit** bên phải dòng model
3. Sửa thông tin cần thay đổi
4. Nhấn **Save** để lưu

**Vô hiệu hóa model:**

1. Tìm model cần vô hiệu hóa
2. Nhấn nút **Deactivate**
3. Model sẽ chuyển sang trạng thái **Inactive**
4. Model không còn xuất hiện trong dropdown chọn model khi nhập B-Grade
5. Dữ liệu B-Grade cũ liên quan đến model này vẫn được giữ nguyên

#### Mẹo / Lưu ý

> - **Không nên xóa model** — hãy vô hiệu hóa (Deactivate) để bảo toàn dữ liệu lịch sử
> - Cập nhật **giá FOB** kịp thời khi có thay đổi để đảm bảo tính chính xác chi phí
> - Khi có model mới ra chuyền, **thêm model trước** rồi mới bắt đầu nhập B-Grade
> - Season giúp phân loại và lọc model theo mùa sản xuất (Spring/Summer, Fall/Winter)
> - Chỉ quản lý QC hoặc admin mới nên thực hiện thao tác trên trang này

---

## 5. Hỗ Trợ Đa Ngôn Ngữ

Hệ thống hỗ trợ **3 ngôn ngữ** để phục vụ đa dạng người dùng tại nhà máy:

### 5.1 Các Ngôn Ngữ Hỗ Trợ

| Mã | Ngôn ngữ | Cờ | Đối tượng chính |
|----|---------|-----|----------------|
| **EN** | English (Tiếng Anh) | 🇺🇸 | Quản lý QC, Hệ thống quản trị |
| **VI** | Tiếng Việt | 🇻🇳 | Nhân viên QC, Nhân viên IE, Giám sát sản xuất |
| **KR** | 한국어 (Tiếng Hàn) | 🇰🇷 | Giám đốc nhà máy, Ban lãnh đạo Hàn Quốc |

### 5.2 Cách Chuyển Đổi Ngôn Ngữ

1. Nhìn lên **góc trên bên phải** của màn hình (phần Header)
2. Tìm các nút **EN** / **VI** / **KR**
3. Nhấn vào nút ngôn ngữ mong muốn
4. Toàn bộ giao diện sẽ chuyển sang ngôn ngữ đã chọn ngay lập tức

### 5.3 Phạm Vi Đa Ngôn Ngữ

Các thành phần được dịch sang cả 3 ngôn ngữ:

- **Menu điều hướng** (Sidebar): Tên các trang
- **Tiêu đề trang**: Header của mỗi trang
- **Nhãn biểu mẫu**: Tên các trường nhập liệu
- **Nút bấm**: Save, Cancel, Generate, Export...
- **Thông báo**: Toast messages, cảnh báo, xác nhận
- **Tên lỗi**: 36 loại lỗi đều có tên tiếng Anh, Việt và Hàn
- **Báo cáo**: Nội dung báo cáo xuất ra có thể chọn ngôn ngữ riêng

### 5.4 Ngôn Ngữ Khuyên Dùng Theo Vai Trò

| Vai trò | Ngôn ngữ khuyên dùng | Lý do |
|---------|----------------------|-------|
| Nhân viên QC tại chuyền | 🇻🇳 Tiếng Việt | Dễ hiểu, thao tác nhanh |
| Nhân viên IE | 🇻🇳 Tiếng Việt | Dễ hiểu |
| Giám sát sản xuất | 🇻🇳 Tiếng Việt / 🇺🇸 Tiếng Anh | Tùy theo sở thích |
| Quản lý QC | 🇺🇸 Tiếng Anh / 🇰🇷 Tiếng Hàn | Thuật ngữ chuyên ngành |
| Giám đốc nhà máy | 🇰🇷 Tiếng Hàn | Giao tiếp với lãnh đạo |
| Quản trị hệ thống | 🇺🇸 Tiếng Anh | Thuật ngữ kỹ thuật |

---

## 6. Thông Số Kỹ Thuật

### 6.1 Công Nghệ Sử Dụng

| Thành phần | Công nghệ | Phiên bản |
|-----------|-----------|-----------|
| **Giao diện (Frontend)** | React | 19.2.0 |
| **Công cụ Build** | Vite | 7.3.1 |
| **Cơ sở dữ liệu** | Firebase Firestore | 12.10.0 |
| **Xác thực** | Firebase Authentication | — |
| **Hosting** | Firebase Hosting | — |
| **Giao diện CSS** | Tailwind CSS | 3.4.19 |
| **Biểu đồ** | Recharts | 3.8.0 |
| **Biểu tượng** | Lucide React | 0.577.0 |
| **Xử lý biểu mẫu** | React Hook Form | 7.71.2 |
| **Điều hướng** | React Router DOM | 7.13.1 |
| **Xử lý ngày tháng** | date-fns | 4.1.0 |
| **UI Components** | Headless UI | 2.2.9 |

### 6.2 Giao Diện

- **Dark Theme**: Giao diện nền tối, giảm mỏi mắt khi sử dụng lâu
- **Responsive**: Hỗ trợ hiển thị trên máy tính, tablet (tối ưu cho màn hình máy tính)
- **Trình duyệt hỗ trợ**: Google Chrome (khuyên dùng), Firefox, Edge, Safari

### 6.3 Thông Tin Truy Cập

| Mục | Giá trị |
|-----|---------|
| **URL ứng dụng** | [https://b-grade-27c8d.web.app](https://b-grade-27c8d.web.app) |
| **Vùng máy chủ** | Asia Southeast 1 (Singapore) |
| **Múi giờ hiển thị** | ICT (Indochina Time, UTC+7) |
| **Yêu cầu mạng** | Cần kết nối Internet |

---

## 7. Xử Lý Sự Cố

### 7.1 Vấn Đề Đăng Nhập

| Triệu chứng | Nguyên nhân | Cách khắc phục |
|-------------|------------|---------------|
| Đăng nhập thất bại | Sai email hoặc mật khẩu | Kiểm tra lại email/mật khẩu, tắt Caps Lock |
| Trang trắng sau đăng nhập | Lỗi mạng | Làm mới trang (F5), kiểm tra kết nối Internet |
| Tự động đăng xuất | Phiên hết hạn | Đăng nhập lại bình thường |
| Quên mật khẩu | — | Liên hệ bộ phận IT để đặt lại mật khẩu |

### 7.2 Vấn Đề Nhập Dữ Liệu

| Triệu chứng | Nguyên nhân | Cách khắc phục |
|-------------|------------|---------------|
| Không lưu được | Thiếu trường bắt buộc | Kiểm tra các trường có dấu * (sao) |
| Không thấy model | Model chưa được thêm | Liên hệ quản lý để thêm model tại Quản Lý Model |
| Giá FOB = 0 | Chưa nhập giá | Nhập giá FOB dương cho model |
| Toast báo lỗi | Lỗi kết nối Firestore | Kiểm tra mạng, thử lại sau vài giây |

### 7.3 Vấn Đề Hiển Thị

| Triệu chứng | Nguyên nhân | Cách khắc phục |
|-------------|------------|---------------|
| Trang tải chậm | Quá nhiều dữ liệu hoặc mạng chậm | Làm mới trình duyệt (Ctrl+F5), thu hẹp bộ lọc ngày |
| Biểu đồ không hiện | Không có dữ liệu trong khoảng lọc | Kiểm tra bộ lọc ngày và building |
| Bảng hiển thị sai | Cache trình duyệt cũ | Xóa cache trình duyệt (Ctrl+Shift+Delete) |
| Không tải được Excel | Popup bị chặn | Cho phép popup từ trang b-grade-27c8d.web.app |

### 7.4 Liên Hệ Hỗ Trợ

- **Vấn đề kỹ thuật (IT)**: Liên hệ bộ phận IT nhà máy
- **Vấn đề nghiệp vụ**: Liên hệ Đội Quản Lý Chất Lượng (Quality Team)
- **Yêu cầu tính năng mới**: Gửi email cho người phụ trách hệ thống

---

## 8. Phụ Lục

### Phụ Lục A: Danh Sách 36 Loại Lỗi Tiêu Chuẩn

| STT | Mã lỗi (EN) | Tên lỗi (VI) | Nhóm CTQ |
|-----|-------------|--------------|----------|
| 1 | BROKEN STITCHING | ĐỨT CHỈ | Durability |
| 2 | BURNED MATERIAL | NGUYÊN VẬT LIỆU CHÁY | Durability |
| 3 | CROOKED HEEL | MÉO GÓT | Appearance |
| 4 | CROOKED TOE | MÉO MŨI | Appearance |
| 5 | CROOKED LOGO TONGUE | MÉO LƯỠI GÀ | Appearance |
| 6 | CROOKED HEEL TAB/CAP | MÉO HEEL TAB | Appearance |
| 7 | CROOKED EYESTAY/QUARTER | MÉO U MỐC / QUARTER | Appearance |
| 8 | MATERIAL DAMAGED | NGUYÊN VẬT LIỆU TRẦY/XƯỚC/RÁCH HƯ | Durability |
| 9 | MATERIAL SHINING | NGUYÊN VẬT LIỆU BÓNG | Appearance |
| 10 | BOTTOM/MS-OS DAMAGED | ĐẾ/MS-OS TRẦY/XƯỚC/RÁCH HƯ | Durability |
| 11 | DIFFERENT COLORS | KHÁC MÀU | COLOR |
| 12 | DIRTY | DƠ | Appearance |
| 13 | NEEDLE HOLE | LỖ KIM | Durability |
| 14 | WRINKLE | NHĂN | Appearance |
| 15 | YELLOWING | VÀNG | Appearance |
| 16 | POOR STITCHING | MAY XẤU | Appearance |
| 17 | WRONG STITCHING SPEC/SIZE | MAY SAI SPEC/MAY SAI SIZE | Appearance |
| 18 | MISSING/SKIPPED STITCHING | MAY THIẾU/MAY BỎ MŨI | Appearance |
| 19 | RUN OFF STITCHING | MAY SỤP MÍ | Appearance |
| 20 | LOOSE STITCHING | MAY LỎNG CHỈ | Durability |
| 21 | MISSING VISIBLE REINFORCEMENT | THIẾU TĂNG CƯỜNG | Appearance |
| 22 | MISSING PUNCHING HOLE | ĐỤT LỖ THIẾU | Appearance |
| 23 | POOR PUNCHING HOLE | ĐỤT LỖ XẤU | Appearance |
| 24 | LONG SHORT SOLE | DÀI NGẮN O/S | Appearance |
| 25 | POOR ATTACHING | DÁN XẤU | Appearance |
| 26 | PEEL OFF PAINTING | TRÓC SƠN | Durability |
| 27 | OVER CEMENT - PRIMER | CAO KEO/LEM NƯỚC XỬ LÝ | Appearance |
| 28 | TOE SPRING | XẸP - CAO THẤP MŨI | Appearance |
| 29 | PEEL OFF MATERIAL | BUNG TRÓC NGUYÊN VẬT LIỆU | Durability |
| 30 | DIRTY CEMENT | DƠ KEO | Appearance |
| 31 | CROOKED LOGO HEEL | MÉO LOGO GÓT | Appearance |
| 32 | SMALL/BIG LOGO | LO GO TO NHỎ | Appearance |
| 33 | SMALL/BIG COLLAR LINING | LÓT CỔ TO NHỎ | Appearance |
| 34 | OVER PAINTING | LEM SƠN | Appearance |
| 35 | POOR SHAPE | HÌNH DÁNG XẤU | Appearance |
| 36 | INCONSISTENT DISTANCE | KHOẢNG CÁCH KHÔNG ĐỒNG NHẤT | Appearance |

### Phụ Lục B: Cấu Trúc Building / Line

```
Nhà máy HWK Vietnam (Hwaseung Rach Gia)
├── RG A (Building A)
│   ├── ASC 01-1, ASC 01-2
│   ├── ASC 02-1, ASC 02-2
│   └── ASC 03-1, ASC 03-2
│   (6 chuyền)
│
├── RG B (Building B)
│   ├── ASC 04-1, ASC 04-2
│   ├── ASC 05-1, ASC 05-2
│   └── ASC 06-1, ASC 06-2
│   (6 chuyền)
│
├── RG C (Building C)
│   ├── ASC 07-1, ASC 07-2
│   ├── ASC 08-1, ASC 08-2
│   └── ASC 09-1, ASC 09-2
│   (6 chuyền)
│
└── RG D (Building D)
    ├── ASC 10-1, ASC 10-2
    └── ASC 11-1, ASC 11-2
    (4 chuyền)

Tổng cộng: 4 Building, 22 chuyền sản xuất
```

### Phụ Lục C: Giải Thích Thuật Ngữ

| Thuật ngữ | Tiếng Việt | Giải thích |
|-----------|-----------|-----------|
| **B-Grade** | Hàng loại B | Sản phẩm không đạt tiêu chuẩn chất lượng |
| **FOB** | Free On Board | Giá giao hàng tại cảng — giá bán cho khách hàng |
| **KPI** | Key Performance Indicator | Chỉ số đánh giá hiệu suất chính |
| **CTQ** | Critical To Quality | Yếu tố quan trọng đối với chất lượng |
| **QC** | Quality Control | Kiểm soát chất lượng |
| **IE** | Industrial Engineering | Kỹ thuật công nghiệp |
| **Pareto** | Phân tích Pareto | Nguyên tắc 80/20 — 80% vấn đề từ 20% nguyên nhân |
| **Heatmap** | Bản đồ nhiệt | Hiển thị dữ liệu bằng mã màu |
| **Repacking** | Đóng gói lại | Tháo ra và đóng gói lại sản phẩm |
| **Root Cause** | Nguyên nhân gốc | Nguyên nhân sâu xa của lỗi |
| **Dashboard** | Bảng điều khiển | Trang tổng quan hiển thị chỉ số chính |
| **AQL** | Acceptable Quality Level | Mức chất lượng chấp nhận được |
| **PO** | Purchase Order | Đơn đặt hàng |
| **PGSC** | — | Mã phân loại sản phẩm nội bộ |

### Phụ Lục D: Phím Tắt

| Phím tắt | Chức năng |
|----------|----------|
| **Tab** | Di chuyển đến trường tiếp theo |
| **Shift + Tab** | Quay lại trường trước đó |
| **Enter** | Xác nhận / Chọn |
| **F5** | Làm mới trang |
| **Ctrl + F5** | Làm mới trang (xóa cache) |
| **Ctrl + Shift + Delete** | Xóa cache trình duyệt |

### Phụ Lục E: Nguyên Nhân Gốc (Root Cause)

| Mã | Tiếng Anh | Tiếng Việt | Mô tả |
|----|-----------|-----------|-------|
| 1 | OPERATOR ERROR | Lỗi công nhân | Công nhân thao tác sai quy trình |
| 2 | MATERIAL DEFECT | Lỗi nguyên vật liệu | Vật liệu đầu vào không đạt chất lượng |
| 3 | MACHINE ISSUE | Lỗi máy móc | Máy móc hỏng hoặc không được bảo trì đúng |
| 4 | DESIGN ISSUE | Lỗi thiết kế | Thiết kế sản phẩm gây khó khăn trong sản xuất |
| 5 | PROCESS GAP | Lỗi quy trình | Quy trình sản xuất có kẽ hở |

### Phụ Lục F: Quyết Định Xử Lý (Decision)

| Quyết định | Tiếng Việt | Mô tả |
|-----------|-----------|-------|
| **CAN NOT REPAIR** | Không thể sửa | Sản phẩm hỏng hoàn toàn, bán B-Grade |
| **CAN REPAIR** | Có thể sửa | Sản phẩm có thể sửa chữa và bán bình thường |
| **AQL** | Chấp nhận được | Lỗi nằm trong mức chấp nhận |
| **REPACKING** | Đóng gói lại | Cần tháo và đóng gói lại sản phẩm |

---

**Phiên bản tài liệu**: 2.0
**Ngày cập nhật cuối**: 09 tháng 03 năm 2026
**Tác giả**: Đội Quản Lý Chất Lượng HWK Vietnam
**Bảo trì hệ thống**: Đội Quản Lý Chất Lượng HWK Vietnam
**Liên hệ**: Bộ phận IT hoặc Đội Chất Lượng nhà máy
