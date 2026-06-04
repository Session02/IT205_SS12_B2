saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "closed"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print ("""
        ===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
    1. Xem danh sách sổ tiết kiệm
    2. Mở sổ tiết kiệm mới
    3. Cập nhật thông tin sổ tiết kiệm
    4. Tất toán hoặc xóa sổ tiết kiệm
    5. Tính lãi dự kiến khi đến hạn
    6. Kiểm tra điều kiện rút trước hạn
    7. Thoát chương trình""")

    choice = int(input("Nhập lựa chọn: "))
    match choice:
        case 1:
            if len(saving_accounts) == 0:
                print ("Danh sách sổ tiết kiệm hiện đang trống.")
            else:
                print ("Danh sách tiết kiệm:")
                for i, value in enumerate (saving_accounts, start=1):
                    print (f"{i}. Mã sổ: {value["account_id"]} | Khách hàng: {value["customer_name"]} | Số tiền gửi: {value["balance"]:,} | Kỳ hạn: {value["term_months"]} | Lãi suất: {value["interest_rate"]}%/năm | Trạng thái: {value["status"]}")
        
        case 2:
            # VALIDATE MÃ SỔ TIẾT KIỆM
            list_id = []
            for value in saving_accounts:
                take_id = value["account_id"]
                list_id.append(take_id)
            while True:
                new_acc_id = input("Nhập mã sổ tiết kiệm: ")
                if new_acc_id.strip().upper() in list_id:
                    print ("Mã sổ tiết kiệm đã tồn tại!")
                elif len(new_acc_id.strip()) == 0:
                    print ("Mã sổ tiết kiệm không được để trống!")
                else:
                    break
            # VALIDATE TÊN KHÁCH HÀNG
            while True:
                cus_name = input("Nhập tên khách hàng: ").strip()
                if len(cus_name) == 0:
                    print ("Tên khách không được để trống!")
                else:
                    break
            # VALIDATE SỐ TIỀN
            while True:
                new_balance = input("Nhập số tiền gửi: ")
                if new_balance.strip().isdigit() == True and len(new_balance) > 0:
                    new_balance = int(new_balance)
                    if new_balance > 0:
                        break
                    else:
                        print ("Không được nhập 0!")
                else:
                    print ("Số tiền gửi không hợp lệ")
            # VALIDATE KỲ HẠN
            while True:
                new_term_months = input("Nhập kỳ hạn: ")
                if new_term_months.strip().isdigit() == True and len(new_term_months) > 0:
                    new_term_months = int(new_term_months)
                    if new_term_months > 0:
                        break
                    else:
                        print ("Không được nhập 0!")
                else:
                    print ("Kỳ hạn không hợp lệ")
            # VALIDATE LÃI SUẤT
            while True:
                new_interest_rate = input("Nhập lãi suất: ")
                if new_interest_rate.strip().isdigit() == True and len(new_interest_rate) > 0:
                    new_interest_rate = int(new_interest_rate)
                    if new_interest_rate > 0:
                        break
                    else:
                        print ("Không được nhập 0")
                else:
                    print ("Lãi suất không hợp lệ")
            # BẮT ĐẦU THÊM 
            new_account = {
                "account_id": new_acc_id.strip().upper(),
                "customer_name": cus_name.strip().title(),
                "balance": new_balance,
                "term_months": new_term_months,
                "interest_rate": float(new_interest_rate),
                "status": "active"
            }
            saving_accounts.append(new_account)
            print ("Thêm tài khoản mới thành công!")
            
        case 3:
            id_update = input("Nhập mã sổ tiết kiệm cần cập nhật: ")
            while True:
                name_update = input ("Nhập tên khách hàng mới: ")
                if len(name_update) == 0:
                    print ("Tên khách hàng không được bỏ trống!")
                else:
                    break
            while True:
                balance_update = input("Nhập số tiền gửi mới: ")
                if balance_update.strip().isdigit() == True and len(balance_update) > 0:
                    balance_update = int(balance_update)
                    if balance_update > 0:
                        break
                    else:
                        print ("Không được nhập 0!")
                else:
                    print ("Số tiền gửi mới không hợp lệ!")
            while True:
                term_months_update = input("Nhập kỳ hạn mới theo tháng: ")
                if term_months_update.strip().isdigit() == True and len(term_months_update) > 0:
                    term_months_update = int(term_months_update)
                    if term_months_update > 0:
                        break
                    else:
                        print ("Không được nhập 0!")
                else:
                    print ("Kỳ hạn mới không hợp lệ!")
            while True:
                interest_rate_update = input("Nhập lãi suất năm mới: ")
                if interest_rate_update.strip().isdigit() == True and len(interest_rate_update) > 0:
                    interest_rate_update = int(interest_rate_update)
                    if interest_rate_update > 0:
                        break
                    else:
                        print ("Không được nhập 0!")
                else:
                    print ("Lãi suất mới không hợp lệ!")
            # KIỂM TRA
            flag = False
            for value in saving_accounts:
                if id_update.strip().upper() == value["account_id"] :
                    flag = True
                    if value["balance"] > 0:
                        if value["status"] == "active":
                            value["customer_name"] = name_update.strip().title()
                            value["balance"] = balance_update
                            value["term_months"] = term_months_update
                            value["interest_rate"] = float(interest_rate_update)
                        else:
                            print ("Không thể thao tác với số tiết kiệm không hoạt động!")
                            break
                    else:
                        print ("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                        break
                    print ("Cập nhật sổ tiết kiệm thành công!")
                    break
            if flag == False:
                print ("Không tìm thấy mã sổ tiết kiệm!")
        
        case 4:
            id_del_balance = input("Nhập mã số tiết kiệm để tất toán: ")
            for value in saving_accounts:
                if id_del_balance.strip().upper() == value["account_id"] :
                    flag = True
                    if value["balance"] > 0:
                        if value["status"] == "active":
                            value["balance"] -= value["balance"]
                            value["status"] = "closed"
                        else:
                            print ("Không thể thao tác với số tiết kiệm không hoạt động!")
                            break
                    else:
                        print ("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                        break
                    print ("Tất toán sổ tiết kiệm thành công!")
                    break
            if flag == False:
                print ("Không tìm thấy mã sổ tiết kiệm!")

        case 5:
            flag = False
            interest_money = 0
            receive_total = 0
            id_count = input ("Nhập mã sổ tiết kiệm cần tính lãi: ")
            for value in saving_accounts:
                if id_count.strip().upper() == value["account_id"]:
                    flag = True
                    if value["status"] == "active":
                        interest_money = value["balance"] * (value["interest_rate"]/100) * (value["term_months"]/12)
                        receive_total = value["balance"] + interest_money
                    else:
                        print ("Không thể thao tác với sổ tiết kiệm không hoạt động!")
                        break
                    print (f"Tiền lãi dự kiến: {int(interest_money)} VND")
                    print (f"Tổng tiền nhận khi đến hạn: {int(receive_total)} VND")
                    break
            if flag == False:
                print ("Không tìm thấy mã sổ tiết kiệm!")

        case 6:
            flag = False
            id_check = input ("Nhập mã sổ tiết kiệm cần kiểm tra: ")
            while True:
                actual_monthly_pay = input("Nhập số tháng thực gửi: ")
                if actual_monthly_pay.strip().isdigit() == True and len(actual_monthly_pay) > 0:
                    actual_monthly_pay = int(actual_monthly_pay)
                    if actual_monthly_pay > 0:
                        break
                    else:
                        print ("Không được nhập 0!")
                else:
                    print ("Kỳ hạn không hợp lệ")            
            for value in saving_accounts:
                flag = True
                if id_check.strip().upper() == value["account_id"]:
                    if value["status"] == "active":
                        interest = 0
                        total_receive = 0
                        if actual_monthly_pay < value["term_months"]:
                            interest_rate_apply = 0.5
                        else:
                            interest_rate_apply = value["interest_rate"]
                        interest = value["balance"] * (interest_rate_apply/100) * (actual_monthly_pay/12) 
                        total_receive = value["balance"] + interest
                    print (f"Tiền lãi thực nhận: {int(interest)} VND")
                    print (f"Tổng tiền thực nhận: {int(total_receive)} VND")
                    break
            if flag == False:
                print ("Không tìm thấy mã sổ tiết kiệm!")

        case 7:
            print ("Thoát chương trình!")
            break
        case _:
            print ("Lựa chọn không hợp lệ!")