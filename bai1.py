branch_count = int(input('Nhập số lượng chi nhánh: '))
month_count = 3
revenues = []

for branch in range(1, branch_count + 1):
    branch_data = []
    for month in range(1, month_count + 1):
        revenue = int(
            input(f'Nhập doanh thu chi nhánh {branch}, tháng {month}: '))
        branch_data.append(revenue)
    revenues.append(branch_data)

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print( f'Chi nhánh {branch}, tháng {month}: 'f'{revenues[branch - 1][month - 1]} triệu đồng')