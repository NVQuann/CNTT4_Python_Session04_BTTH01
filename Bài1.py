total_bill = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

# điều kiện giảm giá
if total_bill >= 500000:
    discount = total_bill * 10 / 100
else:
    discount = 0

# số tiền khách phải trả
final_amount = total_bill - discount

# In kết quả
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print("Số tiền được giảm giá:", int(discount), "VND")
print("Tổng tiền khách phải trả:", int(final_amount), "VND")