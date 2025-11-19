n = int(input("Nhập n: "))

# ---- S1 = 1 + 2 + 3 + ... + n ----
S1 = 0
for i in range(1, n + 1):
    S1 += i

# ---- S2 = 1 * 2 * 3 * ... * (n - 1) ----
S2 = 1
if n > 1:
    for i in range(1, n):
        S2 *= i
else:
    S2 = 0    # nếu n <= 1 thì S2 không có ý nghĩa

# ---- S3 = 1 - 1/2 + 1/3 - 1/4 + ... + ((-1)**n)/n ----
S3 = 0
for i in range(1, n + 1):
    S3 += ((-1) ** (i + 1)) * (1 / i)

# ---- S4 = tổng từ k = 0 đến n của (k / (k + 2)) ----
S4 = 0
for k in range(0, n + 1):
    S4 += k / (k + 2)

# ---- In kết quả ----
print("S1 =", S1)
print("S2 =", S2)
print("S3 =", S3)
print("S4 =", S4)
