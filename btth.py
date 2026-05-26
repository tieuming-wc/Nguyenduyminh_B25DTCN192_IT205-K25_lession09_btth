branch_names = ["Highlands Nha Tho", "Highlands Ba Trieu", "Highlands Nguyen Du", "Highlands Landmark 81", "Highl
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    choice = input(''' ===== HE THONG QUAN LÝ DOANH THU HIGHLANDS ======
1. Hien thị bao cao doanh thu tổng hợp
2. Thong ke chi nhanh Cao nhat / Thap nhat
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoat chuong trnh

Nhập lựa chọn của bạn (1-4): ''').strip()
    match choice:
        case '1':
            print(f'{'Tên cơ sở' :< 30}| {'Doanh thu' :< 15}| {'Trạng thái' :< 10}')
            print('-'*65)
            for i in range(len(branch_names)):
                print(f' {branch_names[i] :< 30}| {daily_revenues[i] :< 15}| {'Đạt' if target_achieved[i] else 'Không đạt' :< 10}')
        case '2':
            max_index = daily_revenues.index(max(daily_revenues))
            min_index = daily_revenues.index(min(daily_revenues))
            print(f'''- Cơ so co doanh thu CAO NHAT: {branch_names[max_index]} ({daily_revenues[max_index ]})
- Co so co doanh thu THAP NHAT: {branch_names[min_index]} ({daily_revenues[min_index]})''')
        case '3':
            print("Danh sách cơ sở kém (Không đạt chỉ tiêu):")
            for i in range(len(branch_names)):
                if not target_achieved[i]:
                    print(f"  - {branch_names[i]}")
        case '4':
            print('Hệ thong ghi nhận du lieu hoan tat. Tạm biệt!')
            break
        case _:
            print('[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!')
