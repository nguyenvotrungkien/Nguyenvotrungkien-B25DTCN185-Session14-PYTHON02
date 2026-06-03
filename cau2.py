total_points = 100
def add_reward_points(current_points, points_earned):
    print("Đã cộng thêm", points_earned, "điểm.")
    return current_points + points_earned
total_points = add_reward_points(total_points, 50)
print("Tổng điểm hiện tại của khách hàng:", total_points)
# giải thích 
# lỗi 1 total_points là biến toàn cục

# lỗi 2 bên trong hàm có phép gán cho total_points nên Python hiểu đây là biến cục bộ

# lỗi 3 biến cục bộ chưa có giá trị nhưng đã đem đi cộng nên phát sinh lỗi UnboundLocalError

# lỗi 4 có thể sửa bằng từ khóa global nhưng không nên lạm dụng

# lỗi 5 cách tốt hơn là truyền dữ liệu qua tham số sau đó dùng return để trả kết quả về bên ngoài hàm