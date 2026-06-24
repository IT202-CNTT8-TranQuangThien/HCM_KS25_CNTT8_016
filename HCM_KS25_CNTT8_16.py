class DeliveryOrder:
    def __init__(self, id, cusrtomer_name, delivery_address, distance_km, cost_per_km, package_weight, extra_fee):
        self.id = id
        self.cusrtomer_name = cusrtomer_name
        self.delivery_address = delivery_address
        self.distance_km = distance_km
        self.cost_per_km = cost_per_km
        self.package_weight = package_weight
        self.extra_fee = extra_fee
        
        self.total_delivery_fee = 0
        self.delivery_type = ""
        # = khoang cach giao hang x don gia/km + phu phi
        def calculate_delivery_fee(self):
            self.total_delivery_fee = distance_km * cost_per_km + extra_fee
        
        def classify_delivery(self):
            if self.total_delivery_fee > 500000:
                self.delivery_type = "Rat Xa"
            elif self.total_delivery_fee > 150000:
                self.delivery_type = "Xa"
            elif self.total_delivery_fee > 50000:
                self.delivery_type = "Trung Binh"
            else:
                self.delivery_type = "Gan"
                
        self.calculate_delivery_fee()
        self.classify_delivery()
class DeliveryOrderManager:
    def __init__(self):
        self.orders = []
        
    # ham ho tro in
    # def _print_information(self,order_list):
    #     # if not order_list:
    #     #     print('Danh sach rong!')
    #     # else:
    #     print(f'{'Ma don'} | {'ten khach'} | {'Dia chi'} | {'Khoang cach'} | {'Don gia'} | {'Khoi luong'} | {'Phu phi'} | {'Tong phi'} | {'Phan loai'}')
    #     for value in self.order_list:
    #         print(f'{value.id} | {value.cusrtomer_name} | {value.delivery_address} | {value.distance_km} | {value.cost_per_km} | {value.package_weight} | {value.extra_fee} | {value.total_delivery_fee} | {value.delivery_type}')
                
    # show_all 
    def show_all(self, order_list):
        
        if len(order_list) == 0:
            print('Danh sach don hang dang rong')
            
        else:
            print(f'{'Ma don'} | {'ten khach'} | {'Dia chi'} | {'Khoang cach'} | {'Don gia'} | {'Khoi luong'} | {'Phu phi'} | {'Tong phi'} | {'Phan loai'}')
            for value in order_list:
                print(f'{value.id} | {value.cusrtomer_name} | {value.delivery_address} | {value.distance_km} | {value.cost_per_km} | {value.package_weight} | {value.extra_fee} | {value.total_delivery_fee} | {value.delivery_type}')
    # add_order()
    def add_order(self, order_list:list):
        id = input('Nhập mã đơn hàng: ')
        name = input('Nhập tên khách hàng: ')
        adddress = input('Địa chỉ giao hàng: ')
        distance = input("Nhập khoảng cách: ")
        price = input('Nhập vào đơn giá: ')
        mass = input('Khối lượng kiện hàng: ')
        surcharge = input("Nhập vào phụ phí: ")
        
        self.DeliveryOrder(id,name, adddress, distance, price, mass, surcharge)
        new_order = (id,name, adddress, distance, price, mass, surcharge)
        order_list.append(new_order)
    
    # update_order()
def update_order(self, order_list):
    print('-- Cập nhập đơn hàng --')
    id_update = input('Nhập vào id cần update: ')
    for value in self.order_list:
        if value.id == id_update:
            
            self.distance_km = input('Nhập khoảng cách giao hàng mới: ')
            self.cost_per_km = input('Nhập đơn giá mới: ')
            self.package_weight = input('Nhập khối lượng kiện hàng mới: ')
            self.extra_fee = input('Nhập phụ phí mới: ')
    
    # delete_order()
def delete_order(self, order_list):
    id_delete = input('Nhập vào id cần xóa: ')
    for value in self.order_list:
        if value.id == id_delete:
            print('Tìm thấy!')
    
    # search_order
    
manager = DeliveryOrderManager()

while True:
    choice = input('''
================== MENU ==================
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Cập nhật đơn giao hàng
4. Xóa đơn hàng
5. Tìm kiếm đơn giao hàng
6. Thoát
==========================================
Nhập lựa chọn của bạn (1-6): ''')
    match choice:
        case "1":
            manager.show_all()
        case "2":
            manager.add_order()
        case "3":
            pass
        case "4":
            pass
        case "5":
            pass
        case "6":
            print('Chương trình đã được thoát!')
            break
        case _:
            print('Lựa chọn không hợp lệ !')
                
            
            