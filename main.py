# input: chuỗi raw_data chứa các thông tin nhân biên được nhân tách bằng dấu|
# output dữ liệu được định dạng

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

def normalize_data():
    """Tách và chuẩn hóa dữ liệu từ raw_data"""
    employees = []
    items = raw_data.split('|')
    for item in items:
        fields = [f.strip() for f in item.split(';')]
        if len(fields) == 4:
            emp_id, name, phone, dept = fields
            
            emp_id = emp_id.upper()
            name = name.title()
            dept = dept.upper()
            
            clean_phone = phone.replace("-", "")
            if clean_phone.isdigit():
                formatted_phone = f"******{clean_phone[6:]}"
            else:
                formatted_phone = "Invalid Format"
                
            employees.append({'id': emp_id, 'name': name, 'phone': formatted_phone, 'dept': dept})
    return employees

def show_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

while True:
    show_menu()
    choice = input("Chọn chức năng (1-4): ")
    
    if choice == '1':
        print(f"\nDữ liệu gốc: {raw_data}")
        
    elif choice == '2':
        data = normalize_data()
        print(f"\n{'ID':<10} | {'Họ tên':<20} | {'SĐT':<15} | {'Phòng ban'}")
        print("-" * 60)
        for e in data:
            print(f"{e['id']:<10} | {e['name']:<20} | {e['phone']:<15} | {e['dept']}")
            
    elif choice == '3':
        search_id = input("Nhập mã ID cần tìm: ").strip().upper()
        data = normalize_data()
        found = False
        for e in data:
            if e['id'] == search_id:
                print(f"Tìm thấy: {e}")
                found = True
                break
        if not found:
            print("Không tìm thấy nhân viên")
            
    elif choice == '4':
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")