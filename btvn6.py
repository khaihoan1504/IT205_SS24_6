class Drink:

    def __init__(self, code, name, price):
        self.code = code.strip().upper()
        self.name = name.strip()
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available


def find_drink(code, menu_list):
    for drink in menu_list:
        if drink.code == code.strip().upper():
            return drink
    return None


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

while True:
    print("=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
    print("1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")
    print("==============================================")
    
    choice = input("Chọn chức năng (1-4): ").strip()
    
    match choice:
        case "1":
            print("--- DANH SÁCH ĐỒ UỐNG ---")
            print(f"{'Mã món':<7} | {'Tên món':<18} | {'Giá bán':<7} | Trạng thái")
            print("-" * 50)
            for drink in menu:
                status = "Đang bán" if drink.is_available else "Ngừng bán"
                print(f"{drink.code:<7} | {drink.name:<18} | {drink.price:<7} | {status}")
                
        case "2":
            print("--- THÊM ĐỒ UỐNG MỚI ---")
            code = input("Nhập mã món: ").strip().upper()
            
            if find_drink(code, menu) is not None:
                print("Mã món đã tồn tại trong hệ thống!")
                continue
                
            name = input("Nhập tên món: ").strip()
            
            try:
                price = int(input("Nhập giá bán: ").strip())
                if price <= 0:
                    print("Giá bán không hợp lệ!")
                    continue
            except ValueError:
                print("Giá bán không hợp lệ!")
                continue
                
            new_drink = Drink(code, name, price)
            menu.append(new_drink)
            print(f"Thành công: Đã thêm món {new_drink.name} vào thực đơn!")
            
        case "3":
            print("--- CẬP NHẬT TRẠNG THÁI KINH DOANH ---")
            code = input("Nhập mã món cần cập nhật: ").strip()
            drink = find_drink(code, menu)
            
            if drink is None:
                print("Không tìm thấy món có mã này!")
                continue
                
            drink.toggle_available()
            status = "Đang bán" if drink.is_available else "Ngừng bán"
            print(f"Đã cập nhật trạng thái món {drink.code}.")
            print(f"Trạng thái hiện tại: {status}")
            
        case "4":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 4.")