import logging
logging.basicConfig(level=logging.WARNING, format='%(asctime)s - %(levelname)s - %(message)s')

def show_devices(devices):
    if not devices:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return
    
    print("--- DANH SÁCH THIẾT BỊ GIÁM SÁT ---")
    header = f"{'MÃ TB':<8} | {'VỊ TRÍ PHÂN XƯỞNG':<20} | {'CHỈ SỐ CŨ':<10} | {'CHỈ SỐ MỚI':<10} | {'TRẠNG THÁI'}"
    print(header)
    print("-" * len(header))
    for d in devices:
        print(f"{d['id']:<8} | {d['location']:<20} | {d['old_index']:<10} | {d['new_index']:<10} | {d['status']}")

def update_indices(devices):
    dev_id = input("Nhập mã thiết bị: ")
    device = next((d for d in devices if d['id'] == dev_id), None)
    
    if not device:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống")
        return

    while True:
        try:
            new_val = int(input("Nhập chỉ số mới: "))
            if new_val < device['old_index']:
                print("[Lỗi] (ERR-E02): Chỉ số mới không được nhỏ hơn chỉ số cũ!")
                continue
            device['new_index'] = new_val
            print(f"[Thành công]: Thiết bị {dev_id} đã được cập nhật số liệu mới")
            break
        except ValueError:
            print("Vui lòng nhập số hợp lệ.")

def activate_overload(devices):
    dev_id = input("Nhập mã thiết bị cần duyệt: ")
    device = next((d for d in devices if d['id'] == dev_id), None)
    
    if not device:
        print("[Lỗi] (ERR-E01): Không tìm thấy mã thiết bị.")
        return
    
    if device['status'] == 'Overload':
        print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước.")
        return
    
    consumption = device['new_index'] - device['old_index']
    if consumption > 5000:
        device['status'] = 'Overload'
        logging.warning(f"[Cảnh báo]: Thiết bị {dev_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!")
        print(f"Tìm thấy thiết bị tại: {device['location']} (Lượng tiêu thụ: {consumption} kWh)")
        print(f"[Thành công]: Thiết bị {dev_id} đã được kích hoạt trạng thái OVERLOAD!")

def calculate_energy_financials(devices):
    total_consumption = sum(d['new_index'] - d['old_index'] for d in devices)
    rate = 3000
    total_cost = total_consumption * rate
    discount = 0.03 if total_consumption >= 50000 else 0.0
    final_cost = total_cost * (1 - discount)
    return (total_consumption, discount * 100, final_cost)

def main():
    devices = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]
    
    while True:
        print("\n--- SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN ---")
        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")
        
        try:
            choice = int(input("Mời chọn chức năng (1-5): "))
            if choice == 1: show_devices(devices)
            elif choice == 2: update_indices(devices)
            elif choice == 3: activate_overload(devices)
            elif choice == 4:
                total, disc, cost = calculate_energy_financials(devices)
                print(f"+ Tổng lượng điện tiêu thụ thực tế: {total} kWh")
                print(f"+ Tỷ lệ chiết khấu áp dụng: {int(disc)}%")
                print(f"+ Tổng chi phí năng lượng phải trả sau chiết khấu: {cost:,.0f} VND")
            elif choice == 5:
                print("Cảm ơn bạn đã sử dụng phần mềm Smart Energy Monitor! [Chương trình kết thúc]")
                break
            else: print("Lựa chọn không hợp lệ.")
        except ValueError:
            print("Vui lòng nhập một số từ 1 đến 5.")

if __name__ == "__main__":
    main()