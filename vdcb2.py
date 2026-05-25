transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "


#Vì chuỗi  trong Python có tính bất biến (không thể thay đổi trực tiếp).
# và Chuỗi giao dịch thực tế được phân tách bằng ký tự | chứ không phải - 
# Sửa 
# ghi đè lại transaction 
transaction = transaction.strip()
# thay - bằng |
parts = transaction.split("|")

student_name = parts[0].title()
course_code = parts[1]
amount = int(parts[2].strip())
status = parts[3].upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
# Python tự động chèn dấu phẩy , sau mỗi 3 chữ số. 
print("Số tiền:", f"{amount:,}", "VND")
print("Trạng thái:", status)