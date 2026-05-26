# Khởi tạo biến tổng ở ngoài vòng lặp
total_budget = 0

# Giả sử cần tính cho 3 nhân viên
for i in range(3):
    luong = int(input(f"Nhập lương nhân viên {i + 1}: "))
    
    # Sử dụng toán tử += để cộng dồn giá trị vào tổng
    total_budget += luong

print(f"Tổng ngân sách cần chuẩn bị: {total_budget} VNĐ")