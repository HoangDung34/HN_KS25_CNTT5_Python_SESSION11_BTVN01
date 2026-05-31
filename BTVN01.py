'''
1. Phân tích lỗi
    1.1. Tuple product_info ban đầu có bao nhiêu phần tử?
        Tuple trên có 4 phần tử
    1.2. Phần tử "SP001" đang nằm ở index nào?
        Phần tử "SP001" đang nằm ở index = 0
    1.3. Vì sao dòng sau lấy sai mã sản phẩm? (product_code = product_info[1])
        vì mã sản phẩm nằm ở index = 0
    1.4. Phần tử "Áo polo nam" đang nằm ở index nào?
        Phần tử "Áo polo nam" đang nằm ở index = 1
    1.5. Vì sao dòng sau lấy sai tên sản phẩm? (product_name = product_info[2])
        vì dòng code trên lấy sai vị trí index
    1.6. Vì sao dòng sau gây lỗi? (product_length = product_info.length())
        vì sai hàm độ dài trong python không có .length()
    1.7. Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
        Muốn đếm cần dùng hàm len()
    1.8. Vì sao dòng sau không hợp lệ? (product_info[3] = 279000)
        Vì tuple là immutable, không thể sửa trực tiếp
    1.9. Tuple có cho phép sửa trực tiếp phần tử không?
        không thể sửa trực tiếp vì tuple là immutable
    1.10. Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?
        Muốn cập nhật giá bán từ 299000 thành 279000 trong tuple, cần tạo tuple mới 
'''

# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# tạo 1 tuple mới, cập nhật giá bán
product_info = (product_info[0], product_info[1], product_info[2], 279000)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)