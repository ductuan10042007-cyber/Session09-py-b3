order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n----- HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS -----")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for order in order_list:
                print(order)

    elif choice == "2":
        new_order = input("Nhập mã đơn hàng mới: ")
        new_order = new_order.strip().upper()

        order_list.append(new_order)

        print("Đã thêm đơn hàng:", new_order)

    elif choice == "3":
        remove_order = input("Nhập mã đơn hàng cần xóa: ")
        remove_order = remove_order.strip().upper()

        if remove_order in order_list:
            order_list.remove(remove_order)
            print("Đã xóa đơn hàng:", remove_order)
        else:
            print("Không tìm thấy đơn hàng cần xóa!")

    elif choice == "4":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")