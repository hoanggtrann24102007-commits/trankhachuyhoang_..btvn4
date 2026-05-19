# =========================
# NHẬP DỮ LIỆU
# =========================

age = int(input("Nhập tuổi bệnh nhân: "))
systolic_bp = int(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập đường huyết: "))

# =========================
# KIỂM TRA DỮ LIỆU ÂM
# =========================

if age < 0 or systolic_bp < 0 or blood_sugar < 0:

    print("Dữ liệu nhập vào không hợp lệ")

else:

    # =========================
    # KIỂM TRA ĐIỀU KIỆN PHẪU THUẬT
    # =========================

    if age < 75:

        if 90 <= systolic_bp <= 140:

            if blood_sugar < 150:

                print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")

            else:

                print("TỪ CHỐI PHẪU THUẬT")
                print("Lý do: Đường huyết quá cao")

        else:

            print("TỪ CHỐI PHẪU THUẬT")
            print("Lý do: Huyết áp ngoài ngưỡng an toàn")

    else:

        print("TỪ CHỐI PHẪU THUẬT")
        print("Lý do: Tuổi vượt ngưỡng cho phép")