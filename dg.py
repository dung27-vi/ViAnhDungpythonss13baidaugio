""" 
Quản lý bãi xe - SMART PARKING

 """

def hien_thi_menu():
    print("\n" + "="*45)
    print("      QUẢN LÝ BÃI XE - SMART PARKING      ")
    print("="*45)
    print("1. Thêm xe mới vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Tìm kiếm xe theo mã (id)")
    print("4. Xóa xe khỏi bãi (khi xe ra)")
    print("5. Thoát chương trình")
    print("="*45)

def main():

    bai_xe = [] 
    
    while True:
        hien_thi_menu()
        lua_chon = input("Nhập lựa chọn của bạn (1-5): ").strip()

        if lua_chon == '1':
            ma_xe = input("Nhập mã xe (id): ").strip()
            loai_xe = input("Nhập loại xe (xe máy, ô tô, xe đạp): ").strip()
            bien_so = input("Nhập biển số xe: ").strip()
            thoi_gian_vao = input("Nhập thời gian vào bãi (dd/mm/yyyy HH:MM): ").strip()

            xe_moi = {
                'id': ma_xe,
                'loai': loai_xe,
                'bien_so': bien_so,
                'thoi_gian_vao': thoi_gian_vao
            }
            bai_xe.append(xe_moi)
            print(f"Đã thêm xe {ma_xe} vào bãi.")
        elif lua_chon == '2':
            if not bai_xe:
                print("Bãi xe hiện đang trống.")
            else:
                print("\nDanh sách xe trong bãi:")
                for xe in bai_xe:
                    print(f"ID: {xe['id']}, Loại: {xe['loai']}, Biển số: {xe['bien_so']}, Thời gian vào: {xe['thoi_gian_vao']}")
        elif lua_chon == '3':
            ma_xe = input("Nhập mã xe (id) cần tìm: ").strip()
            xe_tim_thay = next((xe for xe in bai_xe if xe['id'] == ma_xe), None)
            if xe_tim_thay:
                print(f"Đã tìm thấy xe: ID: {xe_tim_thay['id']}, Loại: {xe_tim_thay['loai']}, Biển số: {xe_tim_thay['bien_so']}, Thời gian vào: {xe_tim_thay['thoi_gian_vao']}")
            else:
                print(f"Không tìm thấy xe với mã {ma_xe}.")
        elif lua_chon == '4':
            ma_xe = input("Nhập mã xe (id) cần xóa: ").strip()
            xe_can_xoa = next((xe for xe in bai_xe if xe['id'] == ma_xe), None)
            if xe_can_xoa:
                bai_xe.remove(xe_can_xoa)
                print(f"Đã xóa xe {ma_xe} khỏi bãi.")
            else:
                print(f"Không tìm thấy xe với mã {ma_xe}.")
        elif lua_chon == '5':
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

