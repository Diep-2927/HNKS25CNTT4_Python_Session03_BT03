print("--- HỆ THỐNG KIOSK NHẬP LIỆU NHÂN SỰ SỐ ---")

for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số", employee_number, "---")
    
    id = input("Nhập Mã nhân viên: ").strip()
    name = input("Nhập Họ và tên nhân viên: ").strip()
    department = input("Nhập Phòng ban công tác: ")
    
    if not id == "" and not name == "":
        print("\n==================================================")
        print("          PHIẾU HỒ SƠ NHÂN VIÊN ĐIỆN TỬ           ")
        print("--------------------------------------------------")
        print("Mã nhân viên :", id)
        print("Họ và tên    :", name)
        print("Phòng ban    :", department)
        print("==================================================")
    else:
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        
    print("--------------------------------------------------\n")

print("Đã hoàn tất quá trình nhập liệu cho 3 nhân viên!")