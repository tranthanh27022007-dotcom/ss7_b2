# ================== PHÂN TÍCH LỖI ==================

# 1. Vì sao transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu?

# Vì string trong Python là immutable (không thể thay đổi trực tiếp)

# strip() chỉ tạo ra chuỗi mới sau khi xử lý
# chứ không sửa giá trị cũ

transaction = "   nguyen van an | khoa python | 1500000 | completed   "
transaction = transaction.strip()
data = transaction.split("|")
student_name = data[0].strip().title()
course = data[1].strip().title()
amount = int(data[2].strip())
status = data[3].strip().upper()
formatted_amount = f"{amount:,}"
print("===== THÔNG TIN GIAO DỊCH =====")
print(f"Học viên : {student_name}")
print(f"Khóa học : {course}")
print(f"Học phí  : {formatted_amount} VND")
print(f"Trạng thái: {status}")