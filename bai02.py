# (1): phân tích lỗi
# khi chạy dòng lệnh: express_orders.insert(0, "GE100-FAST")
# thì phần tử "GE100-FAST" được chèn vào đầu danh sách, các phần tử cũ bị dời sang phải một đơn vị
# kết quả: ["GE100-FAST", "GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"]

# express_orders[1] = "GE102-UPDATED"
# dòng phía trên sửa nhầm đơn hàng "GE101" thành "GE102-UPDATED"
# vì sau khi chèn "GE100-FAST" vào đầu thì "GE101" nằm ở vị trí index = 1
# còn "GE102-WRONG" thực tế đã bị đẩy xuống index = 2

# sau khi chèn "GE100-FAST" vào đầu thì "GE102-WRONG" nằm ở vị trí index = 2

# express_orders.pop(3)
# dòng phía trên không xóa đúng đơn hàng bị hủy
# vì pop() xóa theo vị trí index, ở index = 3 lúc đó là "GE103-CANCEL"
# nhưng nếu danh sách thay đổi thì dễ gây nhầm lẫn
# muốn xóa đúng đơn hàng bị hủy thì phải dùng remove("GE103-CANCEL")

# phương thức remove() là xóa phần tử theo giá trị, ví dụ:
# express_orders.remove("GE103-CANCEL")

# phương thức pop() nếu không truyền index thì mặc định sẽ xóa phần tử cuối cùng trong danh sách
# vì vậy dòng: current_order = express_orders.pop() đã lấy sai đơn hàng đang giao
# nó lấy "GE104" thay vì "GE100-FAST"

# muốn lấy đơn hàng đầu tiên trong danh sách ra để giao thì phải viết:
# current_order = express_orders.pop(0)

# để chương trình cho ra kết quả đúng thì cần sửa lại các dòng:
# - sửa mã đơn hàng phải dùng index = 2 thay vì 1
# - xóa đơn hàng hủy phải dùng remove("GE103-CANCEL") thay vì pop(3)
# - lấy đơn hàng đầu tiên phải dùng pop(0) thay vì pop()


# (2): sửa code

# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)
