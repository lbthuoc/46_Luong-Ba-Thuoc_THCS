tu = int(input("Nhập tử số: "))
mau = int(input("Nhập mẫu số: "))
if mau == 0:
    print("Phân số không hợp lệ (mẫu số phải khác 0).")
else:
    def ucln(a, b):
        while b != 0:
            a, b = b, a % b
        return a
    u = ucln(tu, mau)
    tu_moi = tu // u
    mau_moi = mau // u
    print("Phân số tối giản là:", tu_moi, "/", mau_moi)