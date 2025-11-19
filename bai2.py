a = int(input("Nhập số thứ nhất: "))
b = int(input("Nhập số thứ hai: "))
def ucln(a, b):
    while b != 0:
        a, b = b, a % b
    return a
ket_qua = ucln(a, b)
print("Ước chung lớn nhất của", a, "và", b, "là:", ket_qua)