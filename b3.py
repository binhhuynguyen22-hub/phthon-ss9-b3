# phân tích
# input
# người dùng nhập lựa chọn từ menu
# mã đơn hàng dùng str

# output
# Chương trình hiển thị:
# Danh sách đơn hàng
# Thông báo thêm thành công
# Thông báo xóa thành công / không tìm thấy
# Thông báo lỗi khi nhập sai menu
# Thông báo thoát chương trình

# đề xuất giải pháp

# sử dụng list để lưu các mã đơn hàng order_list = []
# các phương thức như strip,upper,append,remove,in.

# luồng hoạt động của chương trình
# bắt đầu vào chương trình hiện menu 
# chọn chức năng 1 thì sẽ in ra danh sashc hiện tại đang có. nếu danh sách rỗng thì in ra danh sách hiện tại đang trống
# chọn chức năng 2 yeu cầu người dùng nhập vào mã đơn hàng mới. dùng strip để cắt khoảng trắng và upper để viết hoa. sau đó dùng append để thêm vào cuối danh sách
# chọn chức năng 3 yêu cầu người dùng nhập vào mã đơn hàng cần xóa. vẫn dùng strip và upper để mã đơn hàng chung các định dạng với nhau.
# dùng in để check xem mã đơn hàng người dùng nhập có trong danh sách đơn hàng không. nếu có thì xóa. không tìm thấy thì in ra thông báo k tìm thấy đơn hàng
# chọn chức năng 4 in thông báo và thoát chương trình

#sửa code

order_list = ["GE001", "GE002", "GE003"]
option = 0
while option !=4:
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    print("==================================================")

    option = int(input("Mời nhập vào lựa chọn: "))

    match option:
        case 1:
            if len(order_list) == 0:
                print("Danh sách hiện tại đang trống")
            else:
                print("Danh sách đơn hàng hiện tại: ")
                index = 1
                for order in order_list:
                    print(f"{index}.{order}")
                    index = index +1
        case 2:
            new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
            order_list.append(new_order)
            print("Thêm thành công")
        case 3:
            delete_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
            if delete_order in order_list:
                order_list.remove(delete_order)
                print("Đã xóa đơn hàng")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa.")
        case 4:
            print("Thoát chương trình!")
        case _:
            print("Lỗi! Vui lòng nhập lựa chọn hợp lệ")