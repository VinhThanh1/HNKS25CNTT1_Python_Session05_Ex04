# Input:
# - branch_count (int): số lượng chi nhánh
# - attendance_count (int): số học viên đi học của từng lớp

# Output:
# - Nếu attendance_count < 0:
#   "Số học viên không hợp lệ. Vui lòng nhập lại."

# - Nếu attendance_count == 0:
#   "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."

# - Nếu attendance_count >= 20:
#   "Lớp học ổn định"

# - Nếu attendance_count > 0 và < 20:
#   "Lớp cần được nhắc nhở theo dõi"

# Thuật toán:
# Bước 1: Nhập số lượng chi nhánh.
# Bước 2: Duyệt từng chi nhánh bằng vòng lặp for.
# Bước 3: Mỗi chi nhánh có 2 lớp học.
# Bước 4: Nhập số học viên đi học của từng lớp.
# Bước 5: Nếu số học viên âm, yêu cầu nhập lại.
# Bước 6: Nếu số học viên bằng 0, thông báo lớp vắng toàn bộ.
# Bước 7: Nếu số học viên >= 20, thông báo lớp học ổn định.
# Bước 8: Nếu số học viên từ 1 đến 19, thông báo lớp cần được nhắc nhở theo dõi.


branch_count = int(input("Nhập số lượng chi nhánh: "))
for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}:")
    for classroom in range(1, 3):
        while True:
            attendance_count = int(input(f"Nhập số học viên đi học của lớp {classroom}: "))

            if attendance_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue
            break

        if attendance_count == 0:
            print(f"Chi nhánh {branch} - Lớp {classroom}: " "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue

        # Đánh giá trạng thái lớp
        if attendance_count >= 20:
            print(f"Chi nhánh {branch} - Lớp {classroom}: " "Lớp học ổn định")
        else:
            print(f"Chi nhánh {branch} - Lớp {classroom}: " "Lớp cần được nhắc nhở theo dõi")