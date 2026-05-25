"""  
input:
    Chuỗi dữ liệu thô raw_data
    Lựa chọn menu (1–4)
output: 
    Hiển thị dữ liệu gốc
    Báo cáo chuẩn hóa 
    Thông báo lỗi khi nhập sai lựa chọn hoặc dữ liệu không hợp lệ

Tách dữ liệu:
    Dùng split("|") để lấy danh sách nhân viên
    Với mỗi nhân viên, dùng split(";") để lấy các trường

Chuẩn hóa:
ID: .strip().upper()
Họ tên: .strip().title()
Phòng ban: .strip().upper()

SĐT:
Xóa dấu - bằng .replace("-", "")

Kiểm tra .isdigit().
    Nếu hợp lệ: che 6 số đầu bằng "******" + phone[6:]
    Nếu không hợp lệ: "Invalid Format"

Tìm kiếm:
    Người dùng nhập ID, chuẩn hóa bằng .strip().upper()
    So sánh với danh sách ID đã chuẩn hóa.

Menu:
    Vòng lặp while True.
    Nếu nhập sai (không phải 1–4), in thông báo lỗi
"""

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True :
    choice = int(input(""" 
    ===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====
    1. Hiển thị chuỗi dữ liệu gốc
    2. Chuẩn hóa dữ liệu và in báo cáo
    3. Tìm kiếm nhân viên theo mã ID
    4. Thoát chương trình 
    Mời nhập lựa chọn (1-4): """))

    match choice :
        case 1:
            print(raw_data)
        case 2:
            print(f"{'ID':<12}{'HỌ TÊN':<25}{'SỐ ĐIỆN THOẠI':<20}{'PHÒNG BAN':<15}")

            employees = raw_data.split("|")

            for employee in employees:

                # Tách từng trường dữ liệu
                fields = employee.split(";")

                # Chuẩn hóa dữ liệu
                employee_id = fields[0].strip().upper()
                full_name = fields[1].strip().title()
                phone = fields[2].strip().replace("-", "")
                department = fields[3].strip().upper()

                # Kiểm tra số điện thoại
                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"

                # In dữ liệu
                print(f"{employee_id:<12}{full_name:<25}{phone:<20}{department:<15}")

        case "3":

            search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()

            employees = raw_data.split("|")

            found = False

            for employee in employees:

                fields = employee.split(";")

                employee_id = fields[0].strip().upper()

                full_name = fields[1].strip().title()

                phone = fields[2].strip().replace("-", "")

                department = fields[3].strip().upper()

                # Kiểm tra số điện thoại
                if phone.isdigit():
                    phone = "******" + phone[-4:]
                else:
                    phone = "Invalid Format"

                # So sánh ID
                if employee_id == search_id:

                    print("\nTÌM THẤY NHÂN VIÊN")
                    print("ID:", employee_id)
                    print("Họ tên:", full_name)
                    print("SĐT:", phone)
                    print("Phòng ban:", department)

                    found = True
                    break

            if found == False:
                print("Không tìm thấy nhân viên")

        case "4":

            print("Thoát chương trình")
            break

