# 🐧 Nguyễn Tiến Dũng - 2300285

## Bài tập thực hành Hệ điều hành Ubuntu

Dự án tổng hợp bài thực hành gồm **Đề 1** và **Đề 2** môn **Hệ điều hành**.
Nội dung bao gồm thao tác quản lý thư mục, xử lý tệp CSV, sử dụng lệnh Linux, lập trình Shell Script và Python trên môi trường Ubuntu.

---

## 📌 Thông tin sinh viên

* **Họ và tên:** Nguyễn Tiến Dũng
* **Mã sinh viên:** 2300285
* **Môn học:** Hệ điều hành
* **Hệ điều hành sử dụng:** Ubuntu Linux

---

# 📖 ĐỀ 1 - QUẢN LÝ DOANH THU SẢN PHẨM

## Yêu cầu thực hiện

### ✅ Câu 1: Tạo cấu trúc thư mục

```text
NguyenTienDung_2300285/
└── Sanpham/
    ├── Doanh thu/
    └── Tong/
```

### ✅ Câu 2: Xử lý dữ liệu doanh thu

Tạo file `doanhthu.csv` chứa thông tin bán hàng:

| Ngày       | Khách hàng   | Sản phẩm | Doanh thu |
| ---------- | ------------ | -------- | --------- |
| 01/06/2024 | Nguyen Van A | Macbook  | 25000000  |
| 02/06/2024 | Tran Thi B   | Iphone   | 22000000  |
| 03/06/2024 | Le Van C     | Tai nghe | 2000000   |
| 04/06/2024 | Pham Thi D   | Chuot    | 500000    |
| 05/06/2024 | Hoang Van E  | Ban phim | 1500000   |

Các thao tác:

* Trích cột Ngày và Doanh thu → `doanhso.csv`
* Lấy 2 dòng đầu → `top.csv`

---

### ✅ Câu 3: Ghép dữ liệu

Tạo thêm file:

```text
doanhthu1.csv
```

Sau đó ghép:

```bash
cat doanhthu.csv doanhthu1.csv > tongdoanhthu.csv
```

---

### ✅ Câu 4: Shell Script tính tổng doanh thu

File:

```text
tinhtong.sh
```

Chức năng:

* Đọc dữ liệu từ file CSV
* Tính tổng doanh thu
* Hiển thị kết quả ra màn hình

Ví dụ:

```text
Tong doanh thu: 27000000
```

---

### ✅ Câu 5: Python Script đếm từ

File:

```text
demtu.py
```

Chức năng:

* Nhập chuỗi từ bàn phím
* Đếm số lượng từ
* Liệt kê các từ dài hơn 5 ký tự

---

# 🍜 ĐỀ 2 - QUẢN LÝ MÓN ĂN

## Yêu cầu thực hiện

### ✅ Câu 1: Tạo cấu trúc thư mục

```text
NguyenTienDung_2300285/
├── Monan/
│   ├── Thucdon/
│   └── danhmuc/
└── Ngonngu/
    ├── shell/
    └── python/
```

---

### ✅ Câu 2: Xử lý dữ liệu món ăn

Tạo file:

```text
monan.csv
```

Dữ liệu mẫu:

| Tên món | Loại món  | Giá   | Quốc gia |
| ------- | --------- | ----- | -------- |
| Pho bo  | Mon chinh | 50000 | Viet Nam |
| Banh mi | An sang   | 15000 | Viet Nam |
| Sushi   | Khai vi   | 80000 | Nhat Ban |
| Bun cha | Mon chinh | 40000 | Viet Nam |
| Pasta   | Mon chinh | 60000 | Y        |

Các thao tác:

* Trích cột Tên món và Giá → `giatien.csv`
* Lấy 3 dòng đầu → `topmon.csv`

---

### ✅ Câu 3: Ghép dữ liệu món ăn

Tạo thêm:

```text
monan1.csv
```

Sau đó ghép:

```bash
cat monan.csv monan1.csv > monan2.csv
```

---

### ✅ Câu 4: Shell Script thống kê

File:

```text
thongke.sh
```

Chức năng:

* Đếm số món ăn thuộc Việt Nam trong file dữ liệu

Ví dụ:

```text
6
```

---

### ✅ Câu 5: Python Script tính tổng chữ số chẵn

File:

```text
tong.py
```

Chức năng:

* Nhập số nguyên N
* Tính tổng các chữ số chẵn

Ví dụ:

```text
Nhap N: 1234
Tong cac chu so chan cua 1234 la: 6
```

---

# 📂 Cấu trúc thư mục hoàn chỉnh

```text
NguyenTienDung_2300285/
│
├── Sanpham/
│   ├── Doanh thu/
│   │   ├── doanhthu.csv
│   │   ├── doanhthu1.csv
│   │   ├── tongdoanhthu.csv
│   │   ├── doanhso.csv
│   │   └── top.csv
│   │
│   └── Tong/
│
├── Monan/
│   ├── Thucdon/
│   │   ├── monan.csv
│   │   ├── monan1.csv
│   │   ├── monan2.csv
│   │   ├── giatien.csv
│   │   └── topmon.csv
│   │
│   └── danhmuc/
│
└── Ngonngu/
    ├── shell/
    │   ├── tinhtong.sh
    │   └── thongke.sh
    │
    └── python/
        ├── demtu.py
        └── tong.py
```

---

# 🚀 Kỹ năng đã sử dụng

* Linux Command Line
* File & Directory Management
* CSV Processing
* Shell Script (Bash)
* Python Programming
* Data Extraction (`cut`, `head`, `cat`, `grep`)
* File Permission Management (`chmod`)
* Ubuntu Terminal Environment

---

# 📋 Kết luận

Bài thực hành giúp làm quen với các thao tác cơ bản trên Ubuntu Linux như quản lý thư mục, xử lý dữ liệu dạng CSV, lập trình Shell Script và Python. Đây là những kỹ năng nền tảng quan trọng trong quản trị hệ thống và phát triển phần mềm trên môi trường Linux.
