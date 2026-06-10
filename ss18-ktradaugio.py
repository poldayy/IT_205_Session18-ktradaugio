inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

# Chức năng 1
def show_inventory(inventory_list):
    if(len(inventory_list) == 0):
        print("Kho hàng hiện tại đang trống")
        return

    print("--- DANH SÁCH HÀNG TỒN KHO ---")
    header = f"{'ID':<6} | {'Tên hàng hóa':<20} | {'Số lượng tồn':<12}"

    print(header)
    print("-"*len(header))
    for item in inventory_list:
        print(f"{item['id']:<6} | {item['name']:<20} | {item['quantity']:<12}")
    print("-"*len(header))
    print()

# Chức năng 2
def add_item(inventory_list):
    while True:
        id = input("Nhập mã hàng hóa (ID): ")
        if len(id) == 0:
            print("Mã hàng hóa không được để trống. Vui lòng nhập lại")
            continue

        name = input("Nhập tên hàng hóa: ")
        if len(name) == 0:
            print("Tên hàng hóa không được để trống. Vui lòng nhập lại")
            continue

        quantity = int(input("Nhập số lượng tồn kho: "))
        if quantity <= 0:
            print("Số lượng phải lớn hơn 0. Vui lòng nhập lại")
            continue
        items = {
            "id": id,
            "name": name,
            "quantiry": quantity
        }

        inventory_list.append(items)
        print("Thêm hàng hóa vào kho thành công")

# Chức năng 3
def update_quantity(inventory_list):
    flag = 0
    id = input("Nhập mã hàng hóa cần sửa: ")
    for item in inventory_list:
        if item["id"] == id:
            flag = 1
            break 
        else:
            flag = 0
    if flag == 1:
        print(f"Tìm thấy hàng hóa: {item["name"]}, (Số lượng hiện tại: {item["quantity"]})")
        new_quantity = input("Nhập số lượng mới: ")
        item["quantity"] = new_quantity
        print("Cập nhật số lượng thành công")
    else:
        print(f"Không tìm thấy hàng hóa có mã [{id}]!")

while True:
    print()
    print("=" * 50)
    print("QUẢN LÍ KHO HÀNG - GROCERY STORE".center(50, " "))
    print("=" * 50)
    print("1. Xem danh sách tồn kho")
    print("2. Nhập thêm hàng mới")
    print("3. Cập nhật số lượng tồn kho theo ID")
    print("4. Thoát chương trình")
    print("=" * 50)

    user_choice = input("Mời bạn chọn chức năng (1-4): ")
    match user_choice:
        case "1":
            show_inventory(inventory)
        case "2":
            add_item(inventory)
        case "3":
            update_quantity(inventory)
        case "4":
            print("Cảm ơn bạn đã sử dụng phần mềm!")
            print("[CHương trình kết thúc]")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại!")
