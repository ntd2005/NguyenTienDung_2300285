N = int(input("Nhập N: "))
tong = 0
for chu_so in str(N):
    so = int(chu_so)
    if so % 2 == 0:
        tong += so
print(f"Tổng các chữ số chẵn của {N} là: {tong}")
