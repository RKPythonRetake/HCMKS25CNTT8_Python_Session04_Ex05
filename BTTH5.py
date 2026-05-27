idx = 0
total_revenue = 0
massive_bill = 0

while True:
    idx =+ 1
    bill = int(input(f"Khách hàng {idx} - Nhập giá trị hóa đơn: "))
    total_revenue += bill
    if bill >= 1000000: massive_bill += 1
    choice = input("Có muốn nhập tiếp không? (C/K): ")
    if choice == "C":   continue
    else: break

print("---- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ----")
print(f"Tổng số hóa đơn đã xử lý: {idx} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {total_revenue} VND.")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {massive_bill} hóa đơn.")
print(f"Tỷ lệ hóa đơn lớn đạt: {massive_bill / idx}% trên tổng số đơn hàng.")