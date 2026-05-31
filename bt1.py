import re

def clean_data(raw_data):
    if '-' not in raw_data:
        return "", ""
    parts = raw_data.split('-', 1)
    
    name_part = parts[0].strip()
    name_words = [w.capitalize() for w in name_part.split()]
    cleaned_name = " ".join(name_words)
    
    dob_part = parts[1].strip()
    dob_digits = re.findall(r'\d+', dob_part)
    if len(dob_digits) == 3:
        day = dob_digits[0].zfill(2)
        month = dob_digits[1].zfill(2)
        year = dob_digits[2]
        cleaned_dob = f"{day}/{month}/{year}"
    else:
        cleaned_dob = dob_part
        
    return cleaned_name, cleaned_dob

def make_email(cleaned_name):
    words = cleaned_name.lower().split()
    if not words:
        return ""
    return f"{words[-1]}{''.join(w[0] for w in words[:-1])}@company.com"

def make_id(cleaned_name, cleaned_dob):
    words = cleaned_name.upper().split()
    if not words:
        name_code = "XX"
    elif len(words) == 1:
        name_code = words[0][:2].ljust(2, 'X')
    else:
        name_code = words[0][0] + words[-1][0]
        
    year_digits = re.findall(r'\d+', cleaned_dob)
    year_code = year_digits[-1][-2:] if year_digits else "00"
    
    return f"{name_code}{year_code}"

def show_menu():
    print("===================================")
    print("   HỆ THỐNG XỬ LÝ THÀNH VIÊN")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và Ngày sinh")
    print("3. Tạo Mã Số và Email tự động")
    print("4. Thoát chương trình")
    print("===================================")

def main():
    raw_str = "nguyen van an  -  2001"
    
    while True:
        show_menu()
        user_choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
        print()
        
        if user_choice == '1':
            print("Chuỗi dữ liệu gốc hiện tại:")
            print(f"'{raw_str}'\n")
        elif user_choice == '2':
            c_name, c_dob = clean_data(raw_str)
            print("KẾT QUẢ CHUẨN HÓA:")
            print(f"Họ tên   : {c_name}")
            print(f"Ngày sinh: {c_dob}\n")
        elif user_choice == '3':
            c_name, c_dob = clean_data(raw_str)
            email = make_email(c_name)
            uid = make_id(c_name, c_dob)
            print("THÔNG TIN THÀNH VIÊN:")
            print(f"Họ tên   : {c_name}")
            print(f"Ngày sinh: {c_dob}")
            print(f"Email    : {email}")
            print(f"Mã số    : {uid}\n")
        elif user_choice == '4':
            print("Chương trình kết thúc.\n")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại!\n")

if __name__ == "__main__":
    main()
