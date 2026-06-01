cat > ~/NguyenTienDung_2300285/README.md << 'EOF'
# Nguyễn Tiến Dũng - 2300285

## Bài tập thực hành Hệ điều hành Ubuntu

Tổng hợp bài tập của **Đề 1** và **Đề 2** môn Hệ điều hành.

---

# ĐỀ 1 - Quản lý doanh thu sản phẩm

## Câu 1: Cây thư mục
NguyenTienDung_2300285/ └── Sanpham/ ├── Doanh thu/ └── Tong/


**Lệnh tạo:**
```bash
mkdir -p ~/NguyenTienDung_2300285/Sanpham/"Doanh thu"
mkdir -p ~/NguyenTienDung_2300285/Sanpham/Tong
⚠️ Thư mục Doanh thu có dấu cách, phải đặt trong ngoặc kép.

Câu 2: File doanhthu.csv
Tạo file doanhthu.csv trong thư mục Doanh thu/:

cd ~/NguyenTienDung_2300285/Sanpham/"Doanh thu"

cat > doanhthu.csv << 'EOF'
01/06/2024,Nguyen Van A,Macbook,25000000
02/06/2024,Tran Thi B,Iphone,22000000
03/06/2024,Le Van C,Tai nghe,2000000
04/06/2024,Pham Thi D,Chuot,500000
05/06/2024,Hoang Van E,Ban phim,1500000
EOF
Trích cột Ngày (cột 1) và Doanh thu (cột 4):

cut -d',' -f1,4 doanhthu.csv > doanhso.csv
Lấy 2 dòng đầu:

head -n 2 doanhthu.csv > top.csv
Câu 3: Ghép file
cat > doanhthu1.csv << 'EOF'
06/06/2024,Mai Thi F,Laptop,18000000
07/06/2024,Vo Van G,Man hinh,5000000
08/06/2024,Dang Thi H,Webcam,1200000
EOF

cat doanhthu.csv doanhthu1.csv > tongdoanhthu.csv
Câu 4: Script tinhtong.sh
cd ~/NguyenTienDung_2300285/Ngonngu/shell

cat > tinhtong.sh << 'EOF'
#!/bin/bash
tong=0
while IFS=',' read -r ngay ten sp doanhthu; do
    tong=$((tong + doanhthu))
done < ~/NguyenTienDung_2300285/Sanpham/"Doanh thu"/doanhso.csv
echo "Tong doanh thu: $tong"
EOF

chmod +x tinhtong.sh
Chạy:

./tinhtong.sh
→ Kết quả: Tong doanh thu: 27000000

Câu 5: Script demtu.py
cd ~/NguyenTienDung_2300285/Ngonngu/python

cat > demtu.py << 'EOF'
chuoi = input("Nhap chuoi: ")
cac_tu = chuoi.split()
print(f"So tu trong chuoi: {len(cac_tu)}")
tu_dai = [tu for tu in cac_tu if len(tu) > 5]
print(f"Cac tu dai hon 5 ky tu: {tu_dai if tu_dai else 'Khong co'}")
EOF
Chạy:

python3 demtu.py
ĐỀ 2 - Quản lý món ăn
Câu 1: Cây thư mục
NguyenTienDung_2300285/
├── Monan/
│   ├── Thucdon/
│   └── danhmuc/
└── Ngonngu/
    ├── shell/
    └── python/
Lệnh tạo:

mkdir -p ~/NguyenTienDung_2300285/{Monan/{Thucdon,danhmuc},Ngonngu/{shell,python}}
Câu 2: File monan.csv
cd ~/NguyenTienDung_2300285/Monan/Thucdon

cat > monan.csv << 'EOF'
Pho bo,Mon chinh,50000,Viet Nam
Banh mi,An sang,15000,Viet Nam
Sushi,Khai vi,80000,Nhat Ban
Bun cha,Mon chinh,40000,Viet Nam
Pasta,Mon chinh,60000,Y
EOF
Trích cột Tên món (cột 1) và Giá (cột 3):

cut -d',' -f1,3 monan.csv > giatien.csv
Lấy 3 dòng đầu:

head -n 3 monan.csv > topmon.csv
Câu 3: Ghép file
cat > monan1.csv << 'EOF'
Com tam,Mon chinh,45000,Viet Nam
Ramen,Mon chinh,70000,Nhat Ban
Banh xeo,Mon chinh,35000,Viet Nam
EOF

cat monan.csv monan1.csv > monan2.csv
Câu 4: Script thongke.sh
cd ~/NguyenTienDung_2300285/Ngonngu/shell

cat > thongke.sh << 'EOF'
#!/bin/bash
grep -c "Viet Nam" ~/NguyenTienDung_2300285/Monan/Thucdon/monan2.csv
EOF

chmod +x thongke.sh
Chạy: ./thongke.sh → Kết quả: 6

Câu 5: Script tong.py
cd ~/NguyenTienDung_2300285/Ngonngu/python

cat > tong.py << 'EOF'
N = int(input("Nhap N: "))
tong = 0
for chu_so in str(N):
    so = int(chu_so)
    if so % 2 == 0:
        tong += so
print(f"Tong cac chu so chan cua {N} la: {tong}")
EOF
Chạy: python3 tong.py → Nhập 1234 → Kết quả: 6

Cấu trúc tổng thể
~/NguyenTienDung_2300285/
│
├── Sanpham/                    # Đề 1
│   ├── Doanh thu/
│   │   ├── doanhthu.csv
│   │   ├── doanhthu1.csv
│   │   ├── tongdoanhthu.csv
│   │   ├── doanhso.csv
│   │   └── top.csv
│   └── Tong/
│
├── Monan/                      # Đề 2
│   ├── Thucdon/
│   │   ├── monan.csv
│   │   ├── monan1.csv
│   │   ├── monan2.csv
│   │   ├── giatien.csv
│   │   └── topmon.csv
│   └── danhmuc/
│
└── Ngonngu/
    ├── shell/
    │   ├── tinhtong.sh         # Đề 1
    │   └── thongke.sh          # Đề 2
    └── python/
        ├── demtu.py            # Đề 1
        └── tong.py             # Đề 2
