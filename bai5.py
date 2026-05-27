order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

while True :
    choice = input('''
===== HỆ THỐNG ĐIỀU PHỐI GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Gán tài xế cho đơn hàng
3. Cập nhật trạng thái giao hàng
4. Hủy đơn hàng
5. Thoát chương trình
Nhập lựa chọn của bạn : ''')

    if not choice.isdigit() :
        print('Lựa chọn không hợp lệ, vui lòng nhập lại!')
        continue

    choice = int(choice)

    if choice < 1 or choice > 5 :
        print('Lựa chọn không hợp lệ, vui lòng nhập lại!')
        continue

    elif choice == 1 :
        print('--- DANH SÁCH ĐƠN HÀNG HIỆN TẠI ---')
        if len(order_list) == 0 :
            print('Danh sách đơn hàng hiện đang trống.')
        else :
            for i in range(len(order_list)):
                print(f'{i + 1}. {order_list[i]}')

    elif choice == 2 :
        assign_order = input('Nhập mã đơn hàng cần gán tài xế : ').strip().upper()
        for index , order in enumerate(order_list):
            order_id , order_status = order.split(' - ')
            if order_id == assign_order :
                if order_status == 'PENDING' :
                    order_list[index] = f'{order_id} - ASSIGNED'
                    print('Gán tài xế thành công.')
                else :
                    print('Chỉ có thể gán tài xế cho đơn hàng đang chờ xử lý.')
                break
        else :
            print('Không tìm thấy mã đơn hàng !')

    elif choice == 3 :
        update_order = input('Nhập mã đơn hàng cần cập nhật : ').strip().upper()
        for index , order in enumerate(order_list):
            order_id , order_status = order.split(' - ')
            if order_id == update_order :
                if order_status == 'ASSIGNED' :
                    order_list[index] = f'{order_id} - DELIVERING'
                    print('Đơn hàng đã chuyển sang trạng thái DELIVERING.')
                elif order_status == 'DELIVERING' :
                    order_list[index] = f'{order_id} - COMPLETED'
                    print('Đơn hàng đã hoàn tất.')
                elif order_status == 'PENDING' :
                    print('Đơn hàng chưa được gán tài xế, không thể chuyển sang trạng thái giao hàng.')
                elif order_status == 'COMPLETED' :
                    print('Đơn hàng đã hoàn tất, không thể cập nhật tiếp.')
                elif order_status == 'CANCELLED' :
                    print('Đơn hàng đã bị hủy, không thể cập nhật.')
                break
        else :
            print('Không tìm thấy mã đơn hàng !')

    elif choice == 4 :
        cancel_order = input('Nhập mã đơn hàng cần hủy : ').strip().upper()
        for index , order in enumerate(order_list):
            order_id , order_status = order.split(' - ')
            if order_id == cancel_order :
                if order_status == 'PENDING' or order_status == 'ASSIGNED' :
                    order_list[index] = f'{order_id} - CANCELLED'
                    print('Hủy đơn hàng thành công.')
                elif order_status == 'DELIVERING' :
                    print('Đơn hàng đang được giao, không thể hủy.')
                elif order_status == 'COMPLETED' :
                    print('Đơn hàng đã hoàn tất, không thể hủy.')
                elif order_status == 'CANCELLED' :
                    print('Đơn hàng đã được hủy trước đó.')
                break
        else :
            print('Không tìm thấy mã đơn hàng !')

    elif choice == 5 :
        print('Thoát chương trình.')
        break