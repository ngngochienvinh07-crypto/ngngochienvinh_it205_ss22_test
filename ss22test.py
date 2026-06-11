inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

# CASE 1
def show_inventory(inventory_list):
    for item in inventory_list:
        if inventory_list == []:
            print("Kho hàng hiện đang trống!")
            break

    print('--- DANH SÁCH HÀNG TỒN KHO ---')
    print(f'{'ID':<5}| {'Tên hàng hóa':<15}| {'Số lượng tồn'}')
    print('-'*37)
    for item in inventory_list:
        print(f'{item['id']:<5}| {item['name']:<15}| {item['quantity']}')
    print('-'*37)

# CASE 2
def add_item(inventory_list):
    print("--- NHẬP HÀNG HÓA MỚI ---")

    while True:
        id = input("Nhập mã hàng hóa (ID): ").strip()
        if id:
            break
        print("Mã hàng hóa không được để trống!")
        
    while True:
        name = input("Nhập tên hàng hóa: ").strip()
        if name:
            break
        print("Tên hàng hóa không được để trống!")
        
    while True:
        quantity = int(input("Nhập số lượng tồn kho: "))
        if quantity > 0:
            print("Số lượng phải lớn hơn 0!")
            break
        else:
            print("Số lượng phải là một số nguyên hợp lệ!")

    new_item = {'id': id, 'name': name, 'quantity': quantity}
    inventory_list.append(new_item)
    print("Thêm hàng hóa vào kho thành công!")

# CASE 3
def update_quantity(inventory_list):
    print("--- CẬP NHẬT SỐ LƯỢNG TỒN KHO ---")
    id = input("Nhập mã hàng hóa cần sửa (ID): ")

    for item in inventory_list:
        if id == item['id']:
            print(f'Tìm thấy hàng hóa: {item['name']} (Số lượng hiện tại: {item['quantity']})')

            new_quantity = int(input("Nhập số lượng mới: "))
            item['quantity'] = new_quantity

            print("Cập nhật số lượng thành công!")
        elif id != item['id']:
            print(f'Không tìm thấy hàng hóa [{id}]!')

# MAIN
def main():
    while True:
        choice = input(""" 
=========================================
    QUẢN LÝ KHO HÀNG - GROCERY STORE
=========================================
1. Xem danh sách hàng tồn kho
2. Nhập thêm hàng hóa mới
3. Cập nhật số lượng tồn kho theo ID
4. Thoát chương trình          
=========================================
> Nhập lựa chọn : """)
        match choice:
            case '1':
                show_inventory(inventory)
            case '2':
                add_item(inventory)
            case '3':
                update_quantity(inventory)
            case '4':
                print("""Cảm ơn bạn đã sử dụng phân mêm!
[Chương trình kêt thúc]""")
                break
            case _:
                print("Lựa chọn không hợp lệ.")
main()