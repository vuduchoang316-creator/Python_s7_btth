raw_input = '    nGuyen vaN aN ; 2004  '

while True:
    print('=' * 5 , 'HỆ THỐNG XỬ LÝ THÀNH VIÊN' , '=' * 5 )
    print('1.Hiển thị chuỗi dữ liệu gốc')
    print('2.Chuẩn hóa dữ liệu và tính tuổi')
    print('3.Tạo mã ID và Email tự động')
    print('4.Thoát chương trình')
    print('=' * 22)
    while True:
        choice = input('Nhập lựa chọn:')
        if choice.isdigit() == False:
            print('Bạn phải nhập chữ số nguyên')
        else:
            choice = int(choice)
            break
    match choice:
        case 1:
            print(raw_input)
        case 2:
            print('[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:')
            raw_input = raw_input.strip()
            parts = raw_input.split(';')
            raw_name = parts[0].strip().title()
            raw_age = parts[1].strip()
            raw_age = int(raw_age)
            print('Họ và tên:' , raw_name)
            print(f'Tuổi hiện tại: {2026 - raw_age} tuổi')
        case 3:
            print('=' * 30)
            print(' ' * 15 , 'THẺ THÀNH VIÊN MỚI' , ' ' * 15)
            print('=' * 30)
            parts = raw_input.split(';')
            raw_name = parts[0].strip().title()
            raw_age = parts[1].strip()

            name_parts = raw_name.split()
            ho = name_parts[0]
            ten_dem = name_parts[1]
            ten_chinh = name_parts[2]

            email = f'{ho[0]}{ten_dem[0]}{ten_chinh}'.lower() + '@company.com'

            ma_id = f'{ten_chinh.upper()}{raw_age[-2:]}'

            print(f"| Họ và tên: {raw_name:<22} |")
            print(f"| Email:     {email:<22} |")
            print(f"| Mã ID:     {ma_id:<22} |")

            print('=' * 30)
        case 4:
            print('Thoát chương trình')
            break
        case _:
            print('Lỗi - Vui lòng nhập lại')