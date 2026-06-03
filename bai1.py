# (1) Phân tích lỗi
# Dưới đây là câu trả lời cho các câu hỏi phân tích nguyên nhân gây lỗi trong mã nguồn cũ:

# Tuple product_info ban đầu có bao nhiêu phần tử?

# Có 4 phần tử.

# Phần tử "SP001" đang nằm ở index nào?

# Nằm ở index 0. (Trong Python, chỉ mục bắt đầu từ 0).

# Vì sao dòng sau lấy sai mã sản phẩm? product_code = product_info[1]

# Vì index 1 trỏ đến phần tử thứ hai trong tuple, tức là lấy ra giá trị "Áo polo nam" thay vì mã sản phẩm.

# Phần tử "Áo polo nam" đang nằm ở index nào?

# Nằm ở index 1.

# Vì sao dòng sau lấy sai tên sản phẩm? product_name = product_info[2]

# Vì index 2 trỏ đến phần tử thứ ba, tức là "Size L" thay vì tên sản phẩm.

# Vì sao dòng sau gây lỗi? product_length = product_info.length()

# Vì đối tượng Tuple trong Python không có phương thức length().

# Muốn đếm số phần tử trong tuple, cần dùng hàm nào?

# Cần dùng hàm len(). Ví dụ: len(product_info).

# Vì sao dòng sau không hợp lệ? product_info[3] = 279000

# Vì Tuple là kiểu dữ liệu bất biến (immutable), bạn không thể gán hay thay đổi trực tiếp giá trị của một phần tử bên trong nó sau khi đã khởi tạo.

# Tuple có cho phép sửa trực tiếp phần tử không?

# Không.

# Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?

# Cần tạo một Tuple mới. Có thể làm bằng cách lấy các phần tử cũ kết hợp với giá trị mới 
# (ví dụ: gán lại product_info = (product_info[0], product_info[1], product_info[2], 279000)), hoặc ép kiểu Tuple sang List để sửa, sau đó ép kiểu ngược lại thành Tuple.


product_info = ("SP001", "Áo polo nam", "Size L", 299000)

product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)

product_info = (product_info[0], product_info[1], product_info[2], 279000)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)