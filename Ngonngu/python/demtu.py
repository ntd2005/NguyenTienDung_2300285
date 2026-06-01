s = input("Nhap chuoi: ")
words = s.split()
print("So tu:", len(words))
long_words = [w for w in words if len(w) > 5]
print("Tu dai hon 5 ky tu:", long_words)
