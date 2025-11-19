n = int(input("Nhập một số: "))
if n < 0:
    print(n, "không phải là số chính phương")
else:
    can = int(n ** 0.5)
    if can * can == n:
        print(n, "là số chính phương")
    else:
        print(n, "không phải là số chính phương")