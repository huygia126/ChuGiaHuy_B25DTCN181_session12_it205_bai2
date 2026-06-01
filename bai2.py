saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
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
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    try: 
        choice = int(input("Nhập lựa chọn:"))

    except ValueError: 
        print("Dữ liệu không hợp lệ!!!")
        continue

    match choice: 
        case 1:
            if(len(saving_accounts)==0): 
                print("Dữ liệu trống!!!")
                continue
            else: 
                for i in range(len(saving_accounts)): 
                    print(
                        f"{i+1}. "
                        f"Mã sổ: {saving_accounts[i]['account_id']} | "
                        f"Khách hàng: {saving_accounts[i]['customer_name']} | "
                        f"Số tiền gửi: {saving_accounts[i]['balance']} | "
                        f"Kỳ hạn: {saving_accounts[i]['term_months']} tháng | "
                        f"Lãi suất: {saving_accounts[i]['interest_rate']}%/năm | "
                        f"Trạng thái: {saving_accounts[i]['status']}"
                    )
        case 2: 
            

            
            check_blance = True 
            check_term_months = True 
            check_interest_rate = True
            
            
            while True:
                account_id = input("nhập mã số tiết kiệm:").strip().upper()
                found = False
                for item in saving_accounts: 
                    
                    if(account_id ==item["account_id"]): 
                        found = True
                        break
                        
                if found:
                    print("Mã sổ tiết kiệm đã tồn tại!")
                else:
                    break

            while True: 
                customer_name = input("Nhập tên khách hàng:").strip()
                if(len(customer_name)== 0): 
                    print("Tên người dùng không được để trống!!!")
                else:
                    break
            try:

                balance = int(input("Nhập số tiền gửi: "))

            except ValueError:

                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue
            if(balance <= 0): 
                print("Tiền gửi phải là số nguyên dương")
                check_blance = False
                continue
            term_months = int(input("kỳ hạn theo tháng:"))
            if(term_months <= 0): 
                print("Kỳ hạn theo tháng phải là số nguyên dương")
                check_term_months = False
                continue
            interest_rate = float(input("Lãi suất:"))
            if(interest_rate < 0): 
                print("Lãi suất phải lớn hơn 0")
                check_interest_rate = False
                continue
            if (check_blance == True and check_term_months == True and check_interest_rate == True): 
                new_nember = { 
                    "account_id": account_id,
                    "customer_name": customer_name,
                    "balance": balance,
                    "term_months": term_months,
                    "interest_rate": interest_rate,
                    "status": "active"
                }
                saving_accounts.append(new_nember)
                print("Cập nhật khách hàng thành công !!!")


        case 3:
            account_id = input( "Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            found = False
            for item in saving_accounts:

                if item["account_id"] == account_id:
                    found = True
                    if item["status"].lower() != "active":
                        print(
                            "Không thể cập nhật sổ tiết kiệm đã tất toán!"
                        )
                        break

                    while True:

                        customer_name = input("Nhập tên khách hàng mới: ").strip()
                        if len(customer_name) == 0:
                            print(
                                "Tên khách hàng không được để trống!")
                        else:
                            break
                    balance = int(input("Nhập số tiền gửi mới: "))
                    if balance <= 0:
                        print(
                            "Số tiền gửi phải là số nguyên dương!"
                        )
                        break
                    term_months = int(
                        input("Nhập kỳ hạn mới theo tháng: ")
                    )
                    if term_months <= 0:
                        print(
                            "Kỳ hạn phải là số nguyên dương!"
                        )
                        break
                    interest_rate = float(
                        input("Nhập lãi suất năm mới: ")
                    )
                    if interest_rate <= 0:
                        print(
                            "Lãi suất phải lớn hơn 0!"
                        )
                        break
                    item["customer_name"] = customer_name
                    item["balance"] = balance
                    item["term_months"] = term_months
                    item["interest_rate"] = interest_rate
                    print(
                        "Cập nhật sổ tiết kiệm thành công!"
                    )
                    break
            if not found:
                print( "Không tìm thấy mã sổ tiết kiệm!")

        case 4:

            account_id = input(
                "Nhập mã sổ tiết kiệm cần tất toán/xóa: "
            ).strip().upper()

            found = False

            for item in saving_accounts:

                if item["account_id"] == account_id:

                    found = True

                    if item["status"].lower() == "closed":

                        print(
                            "Sổ tiết kiệm đã tất toán trước đó!"
                        )

                    else:

                        item["status"] = "closed"

                        print(
                            "Tất toán sổ tiết kiệm thành công!"
                        )

                    break

            if not found:

                print(
                    "Không tìm thấy mã sổ tiết kiệm!"
                ) 
        case 5: 
            account_id = input("Nhập mã sổ cần tính lãi:").strip().upper()
            found = False
            for item in saving_accounts: 
                if(account_id == item["account_id"]): 
                    found = True
                    if item["status"] != "active":

                        print(
                            "Không thể thao tác với sổ tiết kiệm đã tất toán"
                        )

                        break
                    interest = item['balance']*(item['interest_rate']/100)*(item['term_months']/12)
                    total_money = interest + item['balance']
                    print("="*10)
                    print("Số tiền lãi nhận được là:",interest)
                    print("Tổng tiền nhận được là:",total_money)
                    break 
            if not found : 
                print("Không tìm thấy tài khoản!!!")
        case 6: 

            account_id = input(
                "Nhập mã sổ tiết kiệm cần kiểm tra: "
            ).strip().upper()

            found = False

            for item in saving_accounts:

                if item["account_id"] == account_id:

                    found = True

                    if item["status"].lower() != "active":

                        print(
                            "Không thể kiểm tra sổ đã tất toán!"
                        )

                        break

                    actual_months = int(
                        input("Nhập số tháng thực gửi: ")
                    )

                    if actual_months <= 0:

                        print(
                            "Số tháng thực gửi phải là số nguyên dương!"
                        )

                        break

                    if actual_months < item["term_months"]:

                        applied_rate = 0.5

                        print(
                            "Khách hàng rút trước hạn!"
                        )

                    else:

                        applied_rate = item["interest_rate"]

                        print(
                            "Khách hàng đủ điều kiện hưởng lãi đúng hạn!"
                        )

                    interest_money = (
                        item["balance"]
                        * applied_rate
                        / 100
                        * actual_months
                        / 12
                    )

                    total_money = (
                        item["balance"]
                        + interest_money
                    )

                    print(
                        f"Lãi suất áp dụng: {applied_rate}%/năm"
                    )

                    print(
                        f"Tiền lãi thực nhận: "
                        f"{interest_money:,.0f} VNĐ"
                    )

                    print(
                        f"Tổng tiền thực nhận: "
                        f"{total_money:,.0f} VNĐ"
                    )

                    break

            if not found:

                print(
                    "Không tìm thấy mã sổ tiết kiệm!"
                )
        case 7: 
            print("Thoát chương trình thành công!!!")
            break
        case _:
            print("Vui lòng nhập dữ liệu từ [1->7]")